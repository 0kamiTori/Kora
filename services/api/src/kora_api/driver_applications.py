"""Driver applications sent from the app by a signed-in account.

Text only: no document pictures, biometrics or location. The data needs its own
authorization text, separate from the account consent; until one is approved
and configured, applications stay closed. Decisions are taken in the admin
portal, never here: this service cannot approve, reject or reset appeals.
"""

import re
import unicodedata
from datetime import date, datetime, timedelta, timezone
from uuid import uuid4
from zoneinfo import ZoneInfo

import sqlalchemy as sa
from sqlalchemy.orm import Session

from kora_api.config import Settings
from kora_api.database import Database
from kora_api.models import (
    DriverApplication,
    DriverApplicationEvent,
    DriverAuthorizationVersion,
)
from kora_api.registration import AttemptLimiter
from kora_api.sessions import SessionService

MAX_APPEALS = 2
REAPPLY_WAIT = timedelta(days=30)
DOCUMENT_TYPES = ("CC", "CE", "PPT")
LICENSE_CATEGORIES = ("B1", "B2", "B3", "C1", "C2", "C3")
OLDEST_VEHICLE_YEAR = 1990
UNAVAILABLE = "No pudimos completar la solicitud. Inténtalo nuevamente más tarde."

MESSAGES = {
    "REQUIRED_FIELDS_MISSING": (422, "!OJO! faltan datos obligatorios"),
    "VALIDATION_ERROR": (422, "Revisa los datos de la solicitud"),
    "AUTHORIZATION_REQUIRED": (
        422,
        "!OJO! Confirma tu autorización para enviar la solicitud",
    ),
    "AUTHORIZATION_VERSION_CHANGED": (
        409,
        "El texto de autorización cambió. Léelo de nuevo antes de enviar.",
    ),
    "APPLICATION_NOT_ALLOWED": (
        409,
        "Tu solicitud no admite esta acción en su estado actual.",
    ),
    "APPLICATIONS_UNAVAILABLE": (
        503,
        "Las solicitudes de conductora aún no están habilitadas.",
    ),
    "SESSION_INVALID": (401, "Tu sesión terminó. Ingresa de nuevo."),
    "REQUEST_INVALID": (400, "Revisa los datos de la solicitud"),
    "BODY_TOO_LARGE": (413, "Revisa los datos de la solicitud"),
    "UNSUPPORTED_MEDIA_TYPE": (415, "Revisa los datos de la solicitud"),
    "RATE_LIMITED": (429, "Demasiados intentos. Inténtalo nuevamente más tarde."),
    "DATABASE_UNAVAILABLE": (503, UNAVAILABLE),
}
RETRYABLE = {"RATE_LIMITED", "DATABASE_UNAVAILABLE"}
FIELD_MESSAGES = {
    "legal_name": "Escribe tu nombre completo como aparece en tu documento",
    "document_type": "Elige el tipo de documento",
    "document_number": "Escribe el número de documento sin puntos ni espacios",
    "license_number": "Escribe el número de tu licencia",
    "license_category": "Elige una categoría de licencia para automóvil",
    "license_expires_on": "La licencia debe estar vigente",
    "vehicle_plate": "Escribe la placa del automóvil, por ejemplo ABC123",
    "vehicle_brand": "Escribe la marca del automóvil",
    "vehicle_model": "Escribe la línea o modelo del automóvil",
    "vehicle_year": "Escribe un año válido",
    "vehicle_color": "Escribe el color del automóvil",
    "reason": "Explica el motivo con al menos 20 caracteres",
}
FIELDS = tuple(name for name in FIELD_MESSAGES if name != "reason")
REQUIRED = "Este dato es obligatorio"


class DriverApplicationError(Exception):
    """Stable public failure. Never carries user input or driver messages."""

    def __init__(self, code: str, fields: dict[str, str] | None = None):
        super().__init__(code)
        self.code = code
        # field -> "REQUIRED" | "INVALID"
        self.fields = fields or {}

    def body(self, request_id: str, incident_id: str | None = None):
        result = {
            "code": self.code,
            "message": MESSAGES[self.code][1],
            "request_id": request_id,
            "retryable": self.code in RETRYABLE,
            "field_errors": [
                {
                    "field": field,
                    "code": f"FIELD_{kind}",
                    "message": REQUIRED
                    if kind == "REQUIRED"
                    else FIELD_MESSAGES[field],
                }
                for field, kind in self.fields.items()
            ],
        }
        if incident_id is not None:
            result["incident_id"] = incident_id
        return result


def _text(value: object) -> str | None:
    """Trimmed NFC text with single spaces, or None when it is not usable text."""
    if not isinstance(value, str):
        return None
    cleaned = " ".join(unicodedata.normalize("NFC", value).split())
    if any(unicodedata.category(char).startswith("C") for char in cleaned):
        return None
    return cleaned


def validate_application(body: dict, today: date) -> dict:
    values, errors = {}, {}

    def take(field, check, *, upper=False, compact=False):
        raw = body.get(field)
        text = _text(raw)
        if raw is None or (isinstance(raw, str) and not raw.strip()):
            errors[field] = "REQUIRED"
            return
        if text is None:
            errors[field] = "INVALID"
            return
        if compact:
            text = text.replace(" ", "").replace("-", "").replace(".", "")
        if upper:
            text = text.upper()
        if check(text):
            values[field] = text
        else:
            errors[field] = "INVALID"

    take(
        "legal_name",
        lambda v: (
            5 <= len(v) <= 100
            and " " in v
            and all(c.isalpha() or c in " '-." for c in v)
        ),
    )
    take("document_type", lambda v: v in DOCUMENT_TYPES, upper=True)
    take(
        "document_number",
        lambda v: re.fullmatch(r"[A-Z0-9]{5,15}", v) is not None,
        upper=True,
        compact=True,
    )
    take(
        "license_number",
        lambda v: re.fullmatch(r"[A-Z0-9]{5,20}", v) is not None,
        upper=True,
        compact=True,
    )
    take("license_category", lambda v: v in LICENSE_CATEGORIES, upper=True)
    take(
        "vehicle_plate",
        lambda v: re.fullmatch(r"[A-Z]{3}[0-9]{3}", v) is not None,
        upper=True,
        compact=True,
    )
    take("vehicle_brand", lambda v: 2 <= len(v) <= 40)
    take("vehicle_model", lambda v: 1 <= len(v) <= 40)
    take("vehicle_color", lambda v: 3 <= len(v) <= 30)

    expires = body.get("license_expires_on")
    if expires is None or (isinstance(expires, str) and not expires.strip()):
        errors["license_expires_on"] = "REQUIRED"
    else:
        try:
            if not isinstance(expires, str) or len(expires) != 10:
                raise ValueError
            parsed = date.fromisoformat(expires)
            if parsed <= today:
                raise ValueError
            values["license_expires_on"] = parsed
        except ValueError:
            errors["license_expires_on"] = "INVALID"

    year = body.get("vehicle_year")
    if year is None:
        errors["vehicle_year"] = "REQUIRED"
    elif (
        isinstance(year, bool)
        or not isinstance(year, int)
        or not OLDEST_VEHICLE_YEAR <= year <= today.year + 1
    ):
        errors["vehicle_year"] = "INVALID"
    else:
        values["vehicle_year"] = year

    if errors:
        ordered = {name: errors[name] for name in FIELDS if name in errors}
        raise DriverApplicationError(
            "REQUIRED_FIELDS_MISSING"
            if "REQUIRED" in ordered.values()
            else "VALIDATION_ERROR",
            ordered,
        )
    return values


class DriverApplicationService:
    def __init__(
        self, settings: Settings, database: Database, sessions: SessionService
    ):
        self.settings, self.database, self.sessions = settings, database, sessions
        self.clock = lambda: datetime.now(timezone.utc)
        self.limiter = AttemptLimiter()

    def authorization(self, session: Session) -> DriverAuthorizationVersion | None:
        version = self.settings.driver_authorization_version
        if not version:
            return None
        return session.scalar(
            sa.select(DriverAuthorizationVersion).where(
                DriverAuthorizationVersion.version == version,
                DriverAuthorizationVersion.approved_at <= self.clock(),
            )
        )

    @staticmethod
    def latest(session: Session, account_id, *, lock: bool = False):
        query = (
            sa.select(DriverApplication)
            .where(DriverApplication.account_id == account_id)
            .order_by(DriverApplication.submitted_at.desc())
            .limit(1)
        )
        return session.scalar(query.with_for_update() if lock else query)

    @staticmethod
    def _reapply_at(application: DriverApplication | None) -> datetime | None:
        # Older portal versions set a date on every rejection. Never use one
        # before both appeals have been decided or before the full wait.
        if (
            application is None
            or application.status != "rejected"
            or application.appeals_used != MAX_APPEALS
            or application.decided_at is None
            or application.next_application_at is None
            or application.next_application_at < application.decided_at + REAPPLY_WAIT
        ):
            return None
        return application.next_application_at

    def _can_submit(self, application, authorization) -> bool:
        if authorization is None:
            return False
        if application is None or application.status == "corrections":
            return True
        reapply_at = self._reapply_at(application)
        return reapply_at is not None and reapply_at <= self.clock()

    def view(self, application, authorization):
        reapply_at = self._reapply_at(application)
        return {
            "available": authorization is not None,
            "authorization": (
                {"version": authorization.version, "text": authorization.body}
                if authorization
                else None
            ),
            "limits": {
                "document_types": list(DOCUMENT_TYPES),
                "license_categories": list(LICENSE_CATEGORIES),
                "oldest_vehicle_year": OLDEST_VEHICLE_YEAR,
                "max_appeals": MAX_APPEALS,
            },
            "review": {
                "stage": application.status if application else "draft",
                "appeals_used": application.appeals_used if application else 0,
                "reason": application.decision_reason
                if application and application.status in ("corrections", "rejected")
                else None,
                "next_application_at": reapply_at.isoformat() if reapply_at else None,
                "can_submit": self._can_submit(application, authorization),
                "can_appeal": application is not None
                and application.status == "rejected"
                and application.appeals_used < MAX_APPEALS,
            },
            "application": (
                {
                    "id": str(application.id),
                    **{
                        name: (
                            getattr(application, name).isoformat()
                            if name == "license_expires_on"
                            else getattr(application, name)
                        )
                        for name in FIELDS
                    },
                    "submitted_at": application.submitted_at.isoformat(),
                    "updated_at": application.updated_at.isoformat(),
                }
                if application
                else None
            ),
        }

    def _begin(self, session: Session, token: str | None):
        session.execute(sa.text("SET LOCAL statement_timeout = '5s'"))
        return self.sessions.authenticate(session, token)

    def current(self, token: str | None):
        # Refuse a missing or malformed token before any other work.
        SessionService._well_formed(token)
        with Session(self.database.engine) as session, session.begin():
            account_id = self._begin(session, token)
            return self.view(
                self.latest(session, account_id), self.authorization(session)
            )

    def _limit(self, account_id) -> None:
        if not self.limiter.allow(str(account_id)):
            raise DriverApplicationError("RATE_LIMITED")

    def submit(self, token: str | None, body: object):
        # Refuse a missing or malformed token before any other work.
        SessionService._well_formed(token)
        if not isinstance(body, dict):
            raise DriverApplicationError("REQUEST_INVALID")
        if set(body) - set(FIELDS) - {"authorization"}:
            raise DriverApplicationError("REQUEST_INVALID")
        now = self.clock()
        with Session(self.database.engine) as session, session.begin():
            account_id = self._begin(session, token)
            self._limit(account_id)
            authorization = self.authorization(session)
            if authorization is None:
                raise DriverApplicationError("APPLICATIONS_UNAVAILABLE")
            values = validate_application(
                body, now.astimezone(ZoneInfo("America/Bogota")).date()
            )
            accepted = body.get("authorization")
            if not isinstance(accepted, dict) or accepted.get("accepted") is not True:
                raise DriverApplicationError("AUTHORIZATION_REQUIRED")
            if accepted.get("version") != authorization.version:
                raise DriverApplicationError("AUTHORIZATION_VERSION_CHANGED")
            # Serialises two submissions of the same account.
            session.execute(
                sa.text("SELECT pg_advisory_xact_lock(hashtextextended(:key, 0))"),
                {"key": f"driver-application:{account_id}"},
            )
            application = self.latest(session, account_id, lock=True)
            if not self._can_submit(application, authorization):
                raise DriverApplicationError("APPLICATION_NOT_ALLOWED")
            if application is not None and application.status == "corrections":
                kind = "resubmitted"
                for name, value in values.items():
                    setattr(application, name, value)
                application.status = "pending"
                application.authorization_version = authorization.version
                application.authorized_at = now
                application.updated_at = now
            else:
                kind = "submitted"
                application = DriverApplication(
                    id=uuid4(),
                    account_id=account_id,
                    status="pending",
                    authorization_version=authorization.version,
                    authorized_at=now,
                    submitted_at=now,
                    updated_at=now,
                    appeals_used=0,
                    **values,
                )
                session.add(application)
            session.flush()
            session.add(
                DriverApplicationEvent(
                    id=uuid4(),
                    application_id=application.id,
                    kind=kind,
                    actor="applicant",
                    created_at=now,
                )
            )
            return self.view(application, authorization)

    def appeal(self, token: str | None, body: object):
        # Refuse a missing or malformed token before any other work.
        SessionService._well_formed(token)
        if not isinstance(body, dict) or set(body) - {"reason"}:
            raise DriverApplicationError("REQUEST_INVALID")
        raw = body.get("reason")
        if raw is None or (isinstance(raw, str) and not raw.strip()):
            raise DriverApplicationError(
                "REQUIRED_FIELDS_MISSING", {"reason": "REQUIRED"}
            )
        reason = _text(raw)
        if reason is None or not 20 <= len(reason) <= 500:
            raise DriverApplicationError("VALIDATION_ERROR", {"reason": "INVALID"})
        now = self.clock()
        with Session(self.database.engine) as session, session.begin():
            account_id = self._begin(session, token)
            self._limit(account_id)
            application = self.latest(session, account_id, lock=True)
            if (
                application is None
                or application.status != "rejected"
                or application.appeals_used >= MAX_APPEALS
            ):
                raise DriverApplicationError("APPLICATION_NOT_ALLOWED")
            application.status = "appeal_pending"
            application.appeals_used += 1
            application.next_application_at = None
            application.updated_at = now
            session.add(
                DriverApplicationEvent(
                    id=uuid4(),
                    application_id=application.id,
                    kind="appealed",
                    actor="applicant",
                    note=reason,
                    created_at=now,
                )
            )
            session.flush()
            return self.view(application, self.authorization(session))
