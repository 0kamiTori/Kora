"""Driver applications: text-only data, its own authorization and review history."""

import sqlalchemy as sa
from alembic import op

revision = "0005_driver_applications"
down_revision = "0004_account_sessions"
branch_labels = None
depends_on = None

STATES = "('pending','corrections','rejected','appeal_pending','approved')"
KINDS = (
    "('submitted','resubmitted','corrections_requested','rejected',"
    "'appealed','approved')"
)


def upgrade():
    # Creates empty tables. Does not publish an authorization text nor change accounts.
    op.create_table(
        "driver_authorization_versions",
        sa.Column("version", sa.String(100), primary_key=True),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column("content_sha256", sa.LargeBinary(), nullable=False),
        sa.Column("approved_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint("length(body) > 0", name="ck_driver_auth_body"),
        sa.CheckConstraint(
            "content_sha256 = sha256(convert_to(body, 'UTF8'))",
            name="ck_driver_auth_digest",
        ),
        schema="kora",
    )
    op.create_table(
        "driver_applications",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "account_id",
            sa.Uuid(),
            sa.ForeignKey("kora.accounts.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("status", sa.String(16), nullable=False),
        sa.Column("legal_name", sa.String(100), nullable=False),
        sa.Column("document_type", sa.String(3), nullable=False),
        sa.Column("document_number", sa.String(15), nullable=False),
        sa.Column("license_number", sa.String(20), nullable=False),
        sa.Column("license_category", sa.String(2), nullable=False),
        sa.Column("license_expires_on", sa.Date(), nullable=False),
        sa.Column("vehicle_plate", sa.String(6), nullable=False),
        sa.Column("vehicle_brand", sa.String(40), nullable=False),
        sa.Column("vehicle_model", sa.String(40), nullable=False),
        sa.Column("vehicle_year", sa.SmallInteger(), nullable=False),
        sa.Column("vehicle_color", sa.String(30), nullable=False),
        sa.Column(
            "authorization_version",
            sa.String(100),
            sa.ForeignKey(
                "kora.driver_authorization_versions.version", ondelete="RESTRICT"
            ),
            nullable=False,
        ),
        sa.Column("authorized_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("submitted_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("decided_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("decided_by", sa.String(120), nullable=True),
        sa.Column("decision_reason", sa.String(500), nullable=True),
        sa.Column(
            "appeals_used", sa.SmallInteger(), nullable=False, server_default="0"
        ),
        sa.Column("next_application_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(f"status IN {STATES}", name="ck_driver_app_status"),
        sa.CheckConstraint(
            "appeals_used BETWEEN 0 AND 2", name="ck_driver_app_appeals"
        ),
        sa.CheckConstraint(
            "document_type IN ('CC','CE','PPT')", name="ck_driver_app_document"
        ),
        schema="kora",
    )
    op.create_index(
        "ix_driver_applications_account",
        "driver_applications",
        ["account_id", "submitted_at"],
        schema="kora",
    )
    # At most one application that is not a rejection per account.
    op.create_index(
        "uq_driver_application_open",
        "driver_applications",
        ["account_id"],
        unique=True,
        schema="kora",
        postgresql_where=sa.text("status <> 'rejected'"),
    )
    op.create_table(
        "driver_application_events",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "application_id",
            sa.Uuid(),
            sa.ForeignKey("kora.driver_applications.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("kind", sa.String(24), nullable=False),
        sa.Column("actor", sa.String(120), nullable=False),
        sa.Column("note", sa.String(500), nullable=True),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.CheckConstraint(f"kind IN {KINDS}", name="ck_driver_event_kind"),
        schema="kora",
    )
    op.create_index(
        "ix_driver_application_events_application",
        "driver_application_events",
        ["application_id", "created_at"],
        schema="kora",
    )


def downgrade():
    # Only exercised on the guarded disposable test database.
    op.drop_table("driver_application_events", schema="kora")
    op.drop_table("driver_applications", schema="kora")
    op.drop_table("driver_authorization_versions", schema="kora")
