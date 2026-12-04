import json
from contextlib import asynccontextmanager
from uuid import UUID, uuid4

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, Response
from sqlalchemy.exc import InterfaceError, OperationalError, TimeoutError
from starlette.concurrency import run_in_threadpool
from starlette.middleware.trustedhost import TrustedHostMiddleware

from kora_api.config import Settings
from kora_api.database import Database, DatabaseConfigurationError
from kora_api.driver_applications import MESSAGES as DRIVER_MESSAGES
from kora_api.driver_applications import (
    DriverApplicationError,
    DriverApplicationService,
)
from kora_api.incidents import IncidentReporter
from kora_api.registration import RegistrationService
from kora_api.registration_errors import MESSAGES, RegistrationError
from kora_api.sessions import MESSAGES as SESSION_MESSAGES
from kora_api.sessions import SessionError, SessionService

REGISTRATION_ERROR = "Hubo un error para registrate, intentalo nuevamente más tarde"
DATABASE_ERRORS = (
    OperationalError,
    InterfaceError,
    TimeoutError,
    DatabaseConfigurationError,
)


class BodyError(Exception):
    """Malformed request body. The code is one both error catalogues define."""

    def __init__(self, code: str):
        super().__init__(code)
        self.code = code


async def read_json_object(request: Request):
    """Bounded strict JSON reader shared by registration and sign-in."""
    media = request.headers.get("content-type", "").lower().replace(" ", "")
    if (
        media not in {"application/json", "application/json;charset=utf-8"}
        or request.headers.get("content-encoding", "identity").lower() != "identity"
    ):
        raise BodyError("UNSUPPORTED_MEDIA_TYPE")
    length = request.headers.get("content-length")
    if length is not None:
        if not length.isascii() or not length.isdigit():
            raise BodyError("REQUEST_INVALID")
        if len(length) > 5 or int(length) > 16384:
            raise BodyError("BODY_TOO_LARGE")
    chunks, size = [], 0
    async for chunk in request.stream():
        size += len(chunk)
        if size > 16384:
            raise BodyError("BODY_TOO_LARGE")
        chunks.append(chunk)

    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError

    try:
        body = json.loads(
            b"".join(chunks).decode("utf-8"),
            object_pairs_hook=unique_object,
            parse_constant=invalid_constant,
        )
        # Reject lone surrogate escapes without ever logging their input.
        json.dumps(body, ensure_ascii=False).encode("utf-8")
    except (ValueError, UnicodeError, RecursionError):
        raise BodyError("REQUEST_INVALID") from None
    return body


def create_app(settings: Settings | None = None) -> FastAPI:
    settings = settings or Settings()
    database = Database(settings)
    registration = RegistrationService(settings, database)
    sessions = SessionService(settings, database)
    drivers = DriverApplicationService(settings, database, sessions)
    incidents = IncidentReporter(settings.incident_directory)

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        yield
        database.dispose()

    app = FastAPI(
        title="Köra API",
        version="0.2.0",
        description="Alta transaccional por invitación o en pruebas sintéticas aisladas, e inicio de sesión de las cuentas creadas.",
        docs_url="/docs" if settings.app_env in {"local", "test"} else None,
        redoc_url=None,
        openapi_url="/openapi.json" if settings.app_env in {"local", "test"} else None,
        lifespan=lifespan,
    )
    app.state.database = database
    app.state.registration = registration
    app.state.sessions = sessions
    app.state.drivers = drivers
    app.add_middleware(TrustedHostMiddleware, allowed_hosts=settings.hosts)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "PUT", "DELETE"],
        allow_headers=["Content-Type", "Idempotency-Key", "Authorization"],
    )

    @app.middleware("http")
    async def safe_boundary(request: Request, call_next):
        request.state.request_id = str(uuid4())
        try:
            response = await call_next(request)
        except Exception as error:
            incident_id = incidents.record(
                "INTERNAL_ERROR", request.state.request_id, error
            )
            response = JSONResponse(
                status_code=500,
                content={
                    "code": "INTERNAL_ERROR",
                    "message": REGISTRATION_ERROR,
                    "request_id": request.state.request_id,
                    "retryable": True,
                    "field_errors": [],
                    "incident_id": incident_id,
                },
            )
        response.headers["X-Request-ID"] = request.state.request_id
        response.headers["Cache-Control"] = "no-store"
        return response

    @app.get("/health/live")
    def live():
        return {"status": "alive"}

    @app.get("/health/ready")
    def ready():
        success = database.is_ready()
        return JSONResponse(
            status_code=200 if success else 503,
            content={"status": "ready" if success else "not_ready"},
        )

    @app.get("/api/v2/registration-policy", operation_id="getRegistrationPolicyV2")
    def registration_policy(request: Request):
        try:
            return registration.policy()
        except DATABASE_ERRORS as error:
            return incident_response(request, "DATABASE_UNAVAILABLE", error)

    def error_response(request: Request, error: RegistrationError, incident_id=None):
        headers = (
            {"Retry-After": "60"}
            if error.code == "RATE_LIMITED"
            else (
                {"Retry-After": "2"}
                if error.code in {"DATABASE_UNAVAILABLE", "REGISTRATION_IN_PROGRESS"}
                else {}
            )
        )
        return JSONResponse(
            status_code=MESSAGES[error.code][0],
            content=error.body(request.state.request_id, incident_id),
            headers=headers,
        )

    def incident_response(request: Request, code: str, error: Exception):
        incident_id = incidents.record(code, request.state.request_id, error)
        return error_response(request, RegistrationError(code), incident_id)

    @app.post("/api/v2/accounts", operation_id="registerAccountV2", status_code=201)
    async def register_account(request: Request):
        try:
            if not registration.enabled:
                raise RegistrationError("REGISTRATION_DISABLED")
            peer = request.client.host if request.client else "unknown"
            if not registration.limiter.allow(registration.peer_key(peer)):
                raise RegistrationError("RATE_LIMITED")
            try:
                body = await read_json_object(request)
                key = UUID(request.headers.get("Idempotency-Key", ""))
            except BodyError as error:
                raise RegistrationError(error.code) from None
            except ValueError:
                raise RegistrationError("REQUEST_INVALID") from None
            response, replayed = await run_in_threadpool(
                registration.register, body, key
            )
            return JSONResponse(
                status_code=201,
                content=response,
                headers={"Idempotency-Replayed": str(replayed).lower()},
            )
        except RegistrationError as error:
            return error_response(request, error)
        except DATABASE_ERRORS as error:
            return incident_response(request, "DATABASE_UNAVAILABLE", error)

    def session_error(request: Request, error: SessionError, incident_id=None):
        headers = (
            {"Retry-After": "60"}
            if error.code == "RATE_LIMITED"
            else ({"Retry-After": "2"} if error.code == "DATABASE_UNAVAILABLE" else {})
        )
        if error.code == "SESSION_INVALID":
            headers["WWW-Authenticate"] = "Bearer"
        return JSONResponse(
            status_code=SESSION_MESSAGES[error.code][0],
            content=error.body(request.state.request_id, incident_id),
            headers=headers,
        )

    def session_unavailable(request: Request, error: Exception):
        incident_id = incidents.record(
            "DATABASE_UNAVAILABLE", request.state.request_id, error
        )
        return session_error(request, SessionError("DATABASE_UNAVAILABLE"), incident_id)

    def bearer(request: Request) -> str | None:
        scheme, _, token = request.headers.get("authorization", "").partition(" ")
        return token.strip() if scheme.lower() == "bearer" else None

    @app.post("/api/v2/sessions", operation_id="signInV2", status_code=201)
    async def sign_in(request: Request):
        try:
            try:
                body = await read_json_object(request)
            except BodyError as error:
                raise SessionError(error.code) from None
            peer = request.client.host if request.client else "unknown"
            return JSONResponse(
                status_code=201,
                content=await run_in_threadpool(sessions.sign_in, body, peer),
            )
        except SessionError as error:
            return session_error(request, error)
        except DATABASE_ERRORS as error:
            return session_unavailable(request, error)

    @app.get("/api/v2/sessions/current", operation_id="getCurrentSessionV2")
    def current_session(request: Request):
        try:
            return sessions.current(bearer(request))
        except SessionError as error:
            return session_error(request, error)
        except DATABASE_ERRORS as error:
            return session_unavailable(request, error)

    @app.delete("/api/v2/sessions/current", operation_id="signOutV2", status_code=204)
    def sign_out(request: Request):
        try:
            sessions.sign_out(bearer(request))
            return Response(status_code=204)
        except SessionError as error:
            return session_error(request, error)
        except DATABASE_ERRORS as error:
            return session_unavailable(request, error)

    def driver_error(request: Request, error: DriverApplicationError, incident=None):
        headers = (
            {"Retry-After": "60"}
            if error.code == "RATE_LIMITED"
            else ({"Retry-After": "2"} if error.code == "DATABASE_UNAVAILABLE" else {})
        )
        return JSONResponse(
            status_code=DRIVER_MESSAGES[error.code][0],
            content=error.body(request.state.request_id, incident),
            headers=headers,
        )

    async def driver_call(request: Request, action, *, with_body: bool):
        try:
            arguments = [bearer(request)]
            if with_body:
                try:
                    arguments.append(await read_json_object(request))
                except BodyError as error:
                    raise DriverApplicationError(error.code) from None
            return await run_in_threadpool(action, *arguments)
        except SessionError as error:
            return session_error(request, error)
        except DriverApplicationError as error:
            return driver_error(request, error)
        except DATABASE_ERRORS as error:
            incident = incidents.record(
                "DATABASE_UNAVAILABLE", request.state.request_id, error
            )
            return driver_error(
                request, DriverApplicationError("DATABASE_UNAVAILABLE"), incident
            )

    @app.get("/api/v2/driver-application", operation_id="getDriverApplicationV2")
    async def driver_application(request: Request):
        return await driver_call(request, drivers.current, with_body=False)

    @app.put("/api/v2/driver-application", operation_id="submitDriverApplicationV2")
    async def submit_driver_application(request: Request):
        return await driver_call(request, drivers.submit, with_body=True)

    @app.post(
        "/api/v2/driver-application/appeal", operation_id="appealDriverApplicationV2"
    )
    async def appeal_driver_application(request: Request):
        return await driver_call(request, drivers.appeal, with_body=True)

    return app
