"""Sign-in for accounts created by the v2 registration.

A session is an opaque random bearer token. The database keeps only its SHA-256,
so a copy of the table cannot be replayed. Sign-in answers the same way for an
unknown e-mail and for a wrong password, and spends the same hashing work.
"""

import hashlib
import hmac
import secrets
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import sqlalchemy as sa
from argon2.exceptions import InvalidHashError, VerificationError
from sqlalchemy.orm import Session

from kora_api.config import Settings
from kora_api.database import Database
from kora_api.models import Account, AccountCredential, AccountRole, AccountSession
from kora_api.registration import HASH_SLOTS, HASHER, AttemptLimiter

SESSION_LIFETIME = timedelta(days=30)
# Verified when the e-mail is unknown, so both failures cost one Argon2 run.
DECOY_HASH = HASHER.hash(secrets.token_urlsafe(24))

MESSAGES = {
    "REQUIRED_FIELDS_MISSING": (422, "!OJO! faltan datos obligatorios"),
    "INVALID_CREDENTIALS": (401, "Correo o contraseña incorrectos"),
    "SESSION_INVALID": (401, "Tu sesión terminó. Ingresa de nuevo."),
    "REQUEST_INVALID": (400, "Revisa los datos de la solicitud"),
    "BODY_TOO_LARGE": (413, "Revisa los datos de la solicitud"),
    "UNSUPPORTED_MEDIA_TYPE": (415, "Revisa los datos de la solicitud"),
    "RATE_LIMITED": (429, "Demasiados intentos. Inténtalo nuevamente más tarde."),
    "SESSIONS_UNAVAILABLE": (
        503,
        "No pudimos completar la solicitud. Inténtalo nuevamente más tarde.",
    ),
    "DATABASE_UNAVAILABLE": (
        503,
        "No pudimos completar la solicitud. Inténtalo nuevamente más tarde.",
    ),
}
RETRYABLE = {"RATE_LIMITED", "DATABASE_UNAVAILABLE"}


class SessionError(Exception):
    """Stable public failure. Never carries user input or driver messages."""

    def __init__(self, code: str, fields: list[str] | None = None):
        super().__init__(code)
        self.code = code
        self.fields = fields or []

    def body(self, request_id: str, incident_id: str | None = None):
        result = {
            "code": self.code,
            "message": MESSAGES[self.code][1],
            "request_id": request_id,
            "retryable": self.code in RETRYABLE,
            "field_errors": [
                {
                    "field": field,
                    "code": "REQUIRED_FIELDS_MISSING",
                    "message": MESSAGES["REQUIRED_FIELDS_MISSING"][1],
                }
                for field in self.fields
            ],
        }
        if incident_id is not None:
            result["incident_id"] = incident_id
        return result


def token_digest(token: str) -> bytes:
    return hashlib.sha256(token.encode("utf-8")).digest()


class SessionService:
    def __init__(self, settings: Settings, database: Database):
        self.settings, self.database = settings, database
        self.clock = lambda: datetime.now(timezone.utc)
        self.peer_limiter = AttemptLimiter()
        self.email_limiter = AttemptLimiter()

    @property
    def available(self) -> bool:
        key = self.settings.registration_hmac_key
        return bool(key) and len(key.get_secret_value().encode("utf-8")) >= 32

    def limiter_key(self, kind: str, value: str) -> str:
        return hmac.digest(
            self.settings.registration_hmac_key.get_secret_value().encode(),
            f"session-{kind}:".encode() + value.encode("utf-8"),
            "sha256",
        ).hex()

    @staticmethod
    def account_view(account: Account, roles: list[str]):
        return {
            "id": str(account.id),
            "display_name": account.display_name,
            "roles": sorted(roles),
            "onboarding_intent": account.onboarding_intent,
            "driver_approved": False,
            "driver_review_status": "not_submitted",
            "created_at": account.created_at.isoformat(),
        }

    @staticmethod
    def roles(session: Session, account_id) -> list[str]:
        return list(
            session.scalars(
                sa.select(AccountRole.role).where(AccountRole.account_id == account_id)
            )
        )

    def sign_in(self, body: object, peer: str):
        if not self.available:
            raise SessionError("SESSIONS_UNAVAILABLE")
        if not self.peer_limiter.allow(self.limiter_key("peer", peer)):
            raise SessionError("RATE_LIMITED")
        if not isinstance(body, dict):
            raise SessionError("REQUEST_INVALID")
        if set(body) - {"email", "password"}:
            raise SessionError("REQUEST_INVALID")
        email, password = body.get("email"), body.get("password")
        missing = [
            name
            for name, value in (("email", email), ("password", password))
            if not isinstance(value, str) or not value.strip()
        ]
        if missing:
            raise SessionError("REQUIRED_FIELDS_MISSING", missing)
        email = email.strip().lower()
        # Longer values cannot belong to an account; refuse before hashing.
        if len(email) > 254 or len(password) > 256:
            raise SessionError("INVALID_CREDENTIALS")
        if not self.email_limiter.allow(self.limiter_key("email", email)):
            raise SessionError("RATE_LIMITED")
        now = self.clock()
        with Session(self.database.engine) as session, session.begin():
            session.execute(sa.text("SET LOCAL statement_timeout = '5s'"))
            row = session.execute(
                sa.select(Account, AccountCredential.password_hash)
                .join(AccountCredential, AccountCredential.account_id == Account.id)
                .where(Account.email_canonical == email)
            ).first()
            if not HASH_SLOTS.acquire(timeout=5):
                raise SessionError("RATE_LIMITED")
            try:
                try:
                    HASHER.verify(row.password_hash if row else DECOY_HASH, password)
                    valid = row is not None
                except (VerificationError, InvalidHashError):
                    valid = False
            finally:
                HASH_SLOTS.release()
            if not valid:
                raise SessionError("INVALID_CREDENTIALS")
            account = row.Account
            token = secrets.token_urlsafe(32)
            expires = now + SESSION_LIFETIME
            session.add(
                AccountSession(
                    id=uuid4(),
                    account_id=account.id,
                    token_sha256=token_digest(token),
                    created_at=now,
                    expires_at=expires,
                )
            )
            return {
                "token": token,
                "expires_at": expires.isoformat(),
                "account": self.account_view(account, self.roles(session, account.id)),
            }

    @staticmethod
    def _well_formed(token: str | None) -> str:
        # A real token is 43 URL-safe characters; refuse the rest without a query.
        if not token or len(token) > 128 or not token.isascii():
            raise SessionError("SESSION_INVALID")
        return token

    def _active(self, session: Session, token: str, *, lock: bool = False):
        query = sa.select(AccountSession).where(
            AccountSession.token_sha256 == token_digest(token)
        )
        found = session.scalar(query.with_for_update() if lock else query)
        if (
            found is None
            or found.revoked_at is not None
            or found.expires_at <= self.clock()
        ):
            raise SessionError("SESSION_INVALID")
        return found

    def authenticate(self, session: Session, token: str | None):
        """Account id of a live session, inside the caller's transaction."""
        return self._active(session, self._well_formed(token)).account_id

    def current(self, token: str | None):
        token = self._well_formed(token)
        with Session(self.database.engine) as session, session.begin():
            session.execute(sa.text("SET LOCAL statement_timeout = '5s'"))
            found = self._active(session, token)
            account = session.get(Account, found.account_id)
            return {
                "expires_at": found.expires_at.isoformat(),
                "account": self.account_view(account, self.roles(session, account.id)),
            }

    def sign_out(self, token: str | None) -> None:
        token = self._well_formed(token)
        with Session(self.database.engine) as session, session.begin():
            session.execute(sa.text("SET LOCAL statement_timeout = '5s'"))
            self._active(session, token, lock=True).revoked_at = self.clock()
