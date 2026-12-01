"""Closed-pilot invitations. Stores a keyed digest, never the invited e-mail."""

import sqlalchemy as sa
from alembic import op

revision = "0003_pilot_invitations"
down_revision = "0002_consent_guard"
branch_labels = None
depends_on = None


def upgrade():
    # Does not seed invitations and does not enable registration by itself.
    op.create_table(
        "registration_invitations",
        sa.Column("email_hmac", sa.LargeBinary(), primary_key=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("consumed_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column(
            "account_id",
            sa.Uuid(),
            sa.ForeignKey("kora.accounts.id", ondelete="RESTRICT"),
            nullable=True,
        ),
        sa.CheckConstraint("octet_length(email_hmac)=32", name="ck_invitation_hmac"),
        sa.CheckConstraint("expires_at > created_at", name="ck_invitation_expiry"),
        sa.CheckConstraint(
            "(consumed_at IS NULL) = (account_id IS NULL)",
            name="ck_invitation_consumed",
        ),
        schema="kora",
    )


def downgrade():
    # Only exercised on the guarded disposable test database.
    op.drop_table("registration_invitations", schema="kora")
