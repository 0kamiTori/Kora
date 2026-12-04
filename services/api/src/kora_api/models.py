from datetime import date, datetime
from uuid import UUID, uuid4

import sqlalchemy as sa
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    metadata = sa.MetaData(schema="kora")


class Account(Base):
    __tablename__ = "accounts"
    __table_args__ = (
        sa.UniqueConstraint("email_canonical", name="uq_accounts_email"),
        sa.UniqueConstraint("phone_e164", name="uq_accounts_phone"),
        sa.CheckConstraint(
            "email_canonical = lower(btrim(email_canonical)) AND length(email_canonical) >= 3",
            name="ck_accounts_email_canonical",
        ),
        sa.CheckConstraint(
            "length(display_name) BETWEEN 1 AND 100 AND length(btrim(display_name)) > 0",
            name="ck_accounts_display_name",
        ),
        sa.CheckConstraint(
            "phone_e164 ~ '^\\+[1-9][0-9]{6,14}$'", name="ck_accounts_phone_shape"
        ),
        sa.CheckConstraint(
            "onboarding_intent IN ('passenger','driver')", name="ck_accounts_intent"
        ),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    email_canonical: Mapped[str] = mapped_column(sa.String(254))
    phone_e164: Mapped[str] = mapped_column(sa.String(16))
    display_name: Mapped[str] = mapped_column(sa.String(100))
    birth_date: Mapped[date] = mapped_column(sa.Date)
    onboarding_intent: Mapped[str] = mapped_column(
        sa.String(9), server_default="passenger"
    )
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )


class AccountCredential(Base):
    __tablename__ = "account_credentials"
    __table_args__ = (
        sa.CheckConstraint(
            "password_hash LIKE '$argon2id$%'", name="ck_credentials_hash_shape"
        ),
    )
    account_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="RESTRICT"), primary_key=True
    )
    password_hash: Mapped[str] = mapped_column(sa.Text)
    updated_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )


class AccountRole(Base):
    __tablename__ = "account_roles"
    __table_args__ = (
        sa.CheckConstraint(
            "role IN ('passenger','driver','admin')", name="ck_account_roles_value"
        ),
    )
    account_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="RESTRICT"), primary_key=True
    )
    role: Mapped[str] = mapped_column(sa.String(9), primary_key=True)


class ConsentVersion(Base):
    __tablename__ = "consent_versions"
    __table_args__ = (
        sa.CheckConstraint(
            "state IN ('draft','approved','retired')", name="ck_consent_state"
        ),
        sa.CheckConstraint("scope = 'account_creation'", name="ck_consent_scope"),
        sa.CheckConstraint("length(body) > 0", name="ck_consent_body"),
        sa.CheckConstraint(
            "content_sha256 = sha256(convert_to(body, 'UTF8'))",
            name="ck_consent_digest",
        ),
        sa.CheckConstraint(
            "(state='draft' AND approved_at IS NULL) OR "
            "(state IN ('approved','retired') AND approved_at IS NOT NULL)",
            name="ck_consent_approval_time",
        ),
    )
    version: Mapped[str] = mapped_column(sa.String(100), primary_key=True)
    scope: Mapped[str] = mapped_column(sa.String(32), server_default="account_creation")
    body: Mapped[str] = mapped_column(sa.Text)
    content_sha256: Mapped[bytes] = mapped_column(sa.LargeBinary)
    state: Mapped[str] = mapped_column(sa.String(8), server_default="draft")
    approved_at: Mapped[datetime | None] = mapped_column(sa.DateTime(timezone=True))
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )


class AccountConsent(Base):
    __tablename__ = "account_consents"
    __table_args__ = (
        sa.UniqueConstraint("account_id", "consent_version", name="uq_account_consent"),
        sa.CheckConstraint("accepted IS TRUE", name="ck_account_consent_accepted"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    account_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="RESTRICT")
    )
    consent_version: Mapped[str] = mapped_column(
        sa.ForeignKey("kora.consent_versions.version", ondelete="RESTRICT")
    )
    accepted: Mapped[bool] = mapped_column(sa.Boolean, server_default=sa.true())
    accepted_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )


class RegistrationReceipt(Base):
    __tablename__ = "registration_receipts"
    __table_args__ = (
        sa.CheckConstraint(
            "octet_length(request_fingerprint)=32", name="ck_receipt_fingerprint"
        ),
        sa.CheckConstraint("expires_at > created_at", name="ck_receipt_expiry"),
        sa.CheckConstraint(
            "jsonb_typeof(response_body)='object' AND NOT "
            "(response_body ?| ARRAY['password','email','phone','birth_date','access_token','refresh_token'])",
            name="ck_receipt_response_shape",
        ),
    )
    key: Mapped[UUID] = mapped_column(primary_key=True)
    request_fingerprint: Mapped[bytes] = mapped_column(sa.LargeBinary)
    account_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="RESTRICT")
    )
    response_body: Mapped[dict] = mapped_column(JSONB)
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )
    expires_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))


class RegistrationInvitation(Base):
    """Closed-pilot allow list. Holds a keyed digest of the e-mail, not the e-mail."""

    __tablename__ = "registration_invitations"
    __table_args__ = (
        sa.CheckConstraint("octet_length(email_hmac)=32", name="ck_invitation_hmac"),
        sa.CheckConstraint("expires_at > created_at", name="ck_invitation_expiry"),
        sa.CheckConstraint(
            "(consumed_at IS NULL) = (account_id IS NULL)",
            name="ck_invitation_consumed",
        ),
    )
    email_hmac: Mapped[bytes] = mapped_column(sa.LargeBinary, primary_key=True)
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )
    expires_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))
    consumed_at: Mapped[datetime | None] = mapped_column(sa.DateTime(timezone=True))
    account_id: Mapped[UUID | None] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="RESTRICT")
    )


class AccountSession(Base):
    """A signed-in device. Holds the SHA-256 of the bearer token, not the token."""

    __tablename__ = "account_sessions"
    __table_args__ = (
        sa.UniqueConstraint("token_sha256", name="uq_session_token"),
        sa.CheckConstraint("octet_length(token_sha256)=32", name="ck_session_token"),
        sa.CheckConstraint("expires_at > created_at", name="ck_session_expiry"),
        sa.Index("ix_account_sessions_account", "account_id"),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    account_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="CASCADE")
    )
    token_sha256: Mapped[bytes] = mapped_column(sa.LargeBinary)
    created_at: Mapped[datetime] = mapped_column(
        sa.DateTime(timezone=True), server_default=sa.func.now()
    )
    expires_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))
    revoked_at: Mapped[datetime | None] = mapped_column(sa.DateTime(timezone=True))


class DriverAuthorizationVersion(Base):
    """Authorization text for driver-application data. Written only by the owner."""

    __tablename__ = "driver_authorization_versions"
    __table_args__ = (
        sa.CheckConstraint("length(body) > 0", name="ck_driver_auth_body"),
        sa.CheckConstraint(
            "content_sha256 = sha256(convert_to(body, 'UTF8'))",
            name="ck_driver_auth_digest",
        ),
    )
    version: Mapped[str] = mapped_column(sa.String(100), primary_key=True)
    body: Mapped[str] = mapped_column(sa.Text)
    content_sha256: Mapped[bytes] = mapped_column(sa.LargeBinary)
    approved_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))


class DriverApplication(Base):
    __tablename__ = "driver_applications"
    __table_args__ = (
        sa.CheckConstraint(
            "status IN ('pending','corrections','rejected','appeal_pending','approved')",
            name="ck_driver_app_status",
        ),
        sa.CheckConstraint(
            "appeals_used BETWEEN 0 AND 2", name="ck_driver_app_appeals"
        ),
        sa.CheckConstraint(
            "document_type IN ('CC','CE','PPT')", name="ck_driver_app_document"
        ),
        sa.Index("ix_driver_applications_account", "account_id", "submitted_at"),
        sa.Index(
            "uq_driver_application_open",
            "account_id",
            unique=True,
            postgresql_where=sa.text("status <> 'rejected'"),
        ),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    account_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.accounts.id", ondelete="CASCADE")
    )
    status: Mapped[str] = mapped_column(sa.String(16))
    legal_name: Mapped[str] = mapped_column(sa.String(100))
    document_type: Mapped[str] = mapped_column(sa.String(3))
    document_number: Mapped[str] = mapped_column(sa.String(15))
    license_number: Mapped[str] = mapped_column(sa.String(20))
    license_category: Mapped[str] = mapped_column(sa.String(2))
    license_expires_on: Mapped[date] = mapped_column(sa.Date)
    vehicle_plate: Mapped[str] = mapped_column(sa.String(6))
    vehicle_brand: Mapped[str] = mapped_column(sa.String(40))
    vehicle_model: Mapped[str] = mapped_column(sa.String(40))
    vehicle_year: Mapped[int] = mapped_column(sa.SmallInteger)
    vehicle_color: Mapped[str] = mapped_column(sa.String(30))
    authorization_version: Mapped[str] = mapped_column(
        sa.String(100),
        sa.ForeignKey(
            "kora.driver_authorization_versions.version", ondelete="RESTRICT"
        ),
    )
    authorized_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))
    submitted_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))
    updated_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))
    decided_at: Mapped[datetime | None] = mapped_column(sa.DateTime(timezone=True))
    decided_by: Mapped[str | None] = mapped_column(sa.String(120))
    decision_reason: Mapped[str | None] = mapped_column(sa.String(500))
    appeals_used: Mapped[int] = mapped_column(sa.SmallInteger, server_default="0")
    next_application_at: Mapped[datetime | None] = mapped_column(
        sa.DateTime(timezone=True)
    )


class DriverApplicationEvent(Base):
    __tablename__ = "driver_application_events"
    __table_args__ = (
        sa.CheckConstraint(
            "kind IN ('submitted','resubmitted','corrections_requested','rejected',"
            "'appealed','approved')",
            name="ck_driver_event_kind",
        ),
        sa.Index(
            "ix_driver_application_events_application", "application_id", "created_at"
        ),
    )
    id: Mapped[UUID] = mapped_column(primary_key=True, default=uuid4)
    application_id: Mapped[UUID] = mapped_column(
        sa.ForeignKey("kora.driver_applications.id", ondelete="CASCADE")
    )
    kind: Mapped[str] = mapped_column(sa.String(24))
    actor: Mapped[str] = mapped_column(sa.String(120))
    note: Mapped[str | None] = mapped_column(sa.String(500))
    created_at: Mapped[datetime] = mapped_column(sa.DateTime(timezone=True))
