import hashlib
import hmac
import json
from datetime import datetime, timedelta, timezone
from threading import BoundedSemaphore, Lock
from time import monotonic
from uuid import UUID, uuid4
from zoneinfo import ZoneInfo

import sqlalchemy as sa
from argon2 import PasswordHasher
from argon2.profiles import RFC_9106_LOW_MEMORY
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from kora_api.config import Settings
from kora_api.database import Database, postgres_url
from kora_api.models import (
    Account,
    AccountConsent,
    AccountCredential,
    AccountRole,
    ConsentVersion,
    RegistrationInvitation,
    RegistrationReceipt,
)
from kora_api.registration_errors import RegistrationError
from kora_api.registration_validation import validate_registration

HASHER = PasswordHasher.from_parameters(RFC_9106_LOW_MEMORY)
HASH_SLOTS = BoundedSemaphore(2)
LOCAL_HOSTS = {"localhost", "127.0.0.1", "::1", "db"}


class AttemptLimiter:
    """Bounded per-process test protection. Not a distributed production limiter."""

    def __init__(self):
        self._lock = Lock()
        self._attempts: dict[str, tuple[float, int]] = {}

    def allow(self, peer: str) -> bool:
        now = monotonic()
        with self._lock:
            self._attempts = {
                key: value for key, value in self._attempts.items() if value[0] > now
            }
            expires, count = self._attempts.get(peer, (now + 60, 0))
            if count >= 10 or (
                peer not in self._attempts and len(self._attempts) >= 4096
            ):
                return False
            self._attempts[peer] = (expires, count + 1)
            return True


class RegistrationService:
    def __init__(self, settings: Settings, database: Database):
        self.settings, self.database = settings, database
        self.clock = lambda: datetime.now(timezone.utc)
        self.limiter = AttemptLimiter()

    @property
    def mode(self) -> str | None:
        """Active registration mode, or None unless every gate of one mode holds.

        synthetic_test: APP_ENV=test, local kora_test_* database, test-* consent.
        pilot: APP_ENV=pilot, remote TLS database that is not a test database and
        a consent version that is not a test one. Pilot accounts additionally
        need an unexpired, unused invitation (see register).
        """
        try:
            settings = self.settings
            key = settings.registration_hmac_key
            version = settings.registration_consent_version or ""
            if not key or len(key.get_secret_value().encode("utf-8")) < 32:
                return None
            if (
                settings.app_env == "test"
                and settings.registration_mode == "synthetic_test"
            ):
                url = postgres_url(settings.database_url)
                if (
                    url.host in {"localhost", "127.0.0.1"}
                    and url.database.startswith("kora_test_")
                    and version.startswith("test-")
                ):
                    return "synthetic_test"
            if settings.app_env == "pilot" and settings.registration_mode == "pilot":
                url = postgres_url(settings.database_url, require_tls=True)
                if (
                    url.host not in LOCAL_HOSTS
                    and not url.database.startswith("kora_test_")
                    and version
                    and not version.startswith("test-")
                ):
                    return "pilot"
        except Exception:
            pass
        return None

    @property
    def enabled(self) -> bool:
        return self.mode is not None

    @property
    def enabled_for_tests(self) -> bool:
        return self.mode == "synthetic_test"

    def invitation_key(self, email: str) -> bytes:
        return hmac.digest(
            self.settings.registration_hmac_key.get_secret_value().encode(),
            b"invitation:" + email.encode("utf-8"),
            "sha256",
        )

    def peer_key(self, peer: str):
        return hmac.digest(
            self.settings.registration_hmac_key.get_secret_value().encode(),
            b"peer:" + peer.encode(),
            "sha256",
        ).hex()

    def approved_consent(self, session: Session):
        now = self.clock()
        # Policy reads need only SELECT. The insertion trigger rechecks and
        # locks approval using the narrowly scoped definer from migration 0002.
        return session.scalar(
            sa.select(ConsentVersion).where(
                ConsentVersion.version == self.settings.registration_consent_version,
                ConsentVersion.scope == "account_creation",
                ConsentVersion.state == "approved",
                ConsentVersion.approved_at <= now,
            )
        )

    def policy(self):
        consent = None
        mode = self.mode
        if mode:
            with Session(self.database.engine) as session, session.begin():
                approved = self.approved_consent(session)
                if approved:
                    consent = {"version": approved.version, "text": approved.body}
        return {
            "policy_version": "registration-v2-pilot"
            if mode == "pilot"
            else "registration-v2-test-only",
            "registration_enabled": consent is not None,
            "server_date": self.clock()
            .astimezone(ZoneInfo("America/Bogota"))
            .date()
            .isoformat(),
            "minimum_age": 18,
            "display_name_max_length": 100,
            "password_rules": {
                "minimum_length": 12,
                "uppercase": True,
                "lowercase": True,
                "digit": True,
                "special_character": True,
            },
            "consent": consent,
        }

    def register(self, body: object, key: UUID):
        mode = self.mode
        if mode is None:
            raise RegistrationError("REGISTRATION_DISABLED")
        now = self.clock()
        data = validate_registration(
            body,
            now.astimezone(ZoneInfo("America/Bogota")).date(),
            synthetic=mode == "synthetic_test",
        )
        fingerprint = hmac.digest(
            self.settings.registration_hmac_key.get_secret_value().encode(),
            json.dumps(
                data.canonical(),
                sort_keys=True,
                ensure_ascii=False,
                separators=(",", ":"),
            ).encode("utf-8"),
            "sha256",
        )
        lock_id = int.from_bytes(
            hashlib.sha256(b"kora:registration:" + key.bytes).digest()[:8],
            "big",
            signed=True,
        )
        try:
            with Session(self.database.engine) as session, session.begin():
                session.execute(sa.text("SET LOCAL statement_timeout = '5s'"))
                if not session.scalar(
                    sa.text("SELECT pg_try_advisory_xact_lock(:key)"), {"key": lock_id}
                ):
                    raise RegistrationError("REGISTRATION_IN_PROGRESS")
                receipt = session.get(RegistrationReceipt, key)
                if receipt:
                    if receipt.expires_at <= now or not hmac.compare_digest(
                        receipt.request_fingerprint, fingerprint
                    ):
                        raise RegistrationError("IDEMPOTENCY_CONFLICT")
                    return receipt.response_body, True
                consent = self.approved_consent(session)
                if consent is None:
                    raise RegistrationError("REGISTRATION_DISABLED")
                if consent.version != data.consent_version:
                    raise RegistrationError(
                        "CONSENT_VERSION_CHANGED",
                        [("consent.version", "CONSENT_VERSION_CHANGED")],
                    )
                invitation = None
                if mode == "pilot":
                    # Closed pilot: the row lock serializes two sends for one e-mail.
                    # Same public answer as a taken contact, so the reply does not
                    # tell an outsider who was invited.
                    invitation = session.scalar(
                        sa.select(RegistrationInvitation)
                        .where(
                            RegistrationInvitation.email_hmac
                            == self.invitation_key(data.email)
                        )
                        .with_for_update()
                    )
                    if (
                        invitation is None
                        or invitation.consumed_at is not None
                        or invitation.expires_at <= now
                    ):
                        raise RegistrationError("CONTACT_NOT_AVAILABLE")
                if not HASH_SLOTS.acquire(blocking=False):
                    raise RegistrationError("RATE_LIMITED")
                try:
                    password_hash = HASHER.hash(data.password)
                finally:
                    HASH_SLOTS.release()
                account = Account(
                    id=uuid4(),
                    email_canonical=data.email,
                    phone_e164=data.phone_e164,
                    display_name=data.display_name,
                    birth_date=data.birth_date,
                    onboarding_intent=data.requested_role,
                    created_at=now,
                )
                session.add(account)
                session.flush()
                if invitation is not None:
                    invitation.consumed_at = now
                    invitation.account_id = account.id
                session.add_all(
                    [
                        AccountCredential(
                            account_id=account.id,
                            password_hash=password_hash,
                            updated_at=now,
                        ),
                        AccountRole(account_id=account.id, role="passenger"),
                        AccountConsent(
                            account_id=account.id,
                            consent_version=consent.version,
                            accepted=True,
                            accepted_at=now,
                        ),
                    ]
                )
                response = {
                    "id": str(account.id),
                    "display_name": account.display_name,
                    "roles": ["passenger"],
                    "driver_approved": False,
                    "driver_review_status": "not_submitted",
                    "created_at": now.isoformat(),
                    "consent_receipt": {
                        "version": consent.version,
                        "recorded_at": now.isoformat(),
                    },
                }
                session.add(
                    RegistrationReceipt(
                        key=key,
                        request_fingerprint=fingerprint,
                        account_id=account.id,
                        response_body=response,
                        created_at=now,
                        expires_at=now + timedelta(hours=24),
                    )
                )
                session.flush()
            return response, False
        except IntegrityError as error:
            if getattr(getattr(error.orig, "diag", None), "constraint_name", None) in {
                "uq_accounts_email",
                "uq_accounts_phone",
            }:
                raise RegistrationError("CONTACT_NOT_AVAILABLE") from None
            raise
