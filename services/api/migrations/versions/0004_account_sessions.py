"""Account sessions. Stores a digest of the bearer token, never the token."""

import sqlalchemy as sa
from alembic import op

revision = "0004_account_sessions"
down_revision = "0003_pilot_invitations"
branch_labels = None
depends_on = None


def upgrade():
    # Does not create sessions and does not change any existing account.
    op.create_table(
        "account_sessions",
        sa.Column("id", sa.Uuid(), primary_key=True),
        sa.Column(
            "account_id",
            sa.Uuid(),
            sa.ForeignKey("kora.accounts.id", ondelete="CASCADE"),
            nullable=False,
        ),
        sa.Column("token_sha256", sa.LargeBinary(), nullable=False),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            nullable=False,
            server_default=sa.func.now(),
        ),
        sa.Column("expires_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("revoked_at", sa.DateTime(timezone=True), nullable=True),
        sa.UniqueConstraint("token_sha256", name="uq_session_token"),
        sa.CheckConstraint("octet_length(token_sha256)=32", name="ck_session_token"),
        sa.CheckConstraint("expires_at > created_at", name="ck_session_expiry"),
        schema="kora",
    )
    op.create_index(
        "ix_account_sessions_account", "account_sessions", ["account_id"], schema="kora"
    )


def downgrade():
    # Only exercised on the guarded disposable test database.
    op.drop_index("ix_account_sessions_account", "account_sessions", schema="kora")
    op.drop_table("account_sessions", schema="kora")
