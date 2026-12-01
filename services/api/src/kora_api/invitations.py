"""Operator command for closed-pilot invitations.

    python -m kora_api.invitations add --days 14 < correos.txt

Reads one e-mail per line from standard input, so addresses never reach the
shell history or the process list. Only a keyed digest is stored; nothing read
is printed. Run it with the migration credential, never from the API process.
The digest depends on REGISTRATION_HMAC_KEY: rotating that key voids pending
invitations.
"""

import argparse
import hmac
import sys
from datetime import datetime, timedelta, timezone

import sqlalchemy as sa
from email_validator import EmailNotValidError
from sqlalchemy.dialects.postgresql import insert

from kora_api.config import Settings
from kora_api.database import make_engine, postgres_url
from kora_api.models import RegistrationInvitation
from kora_api.registration_validation import canonical_email


def invitation_digest(key: str, email: str) -> bytes:
    return hmac.digest(key.encode(), b"invitation:" + email.encode("utf-8"), "sha256")


def add_invitations(settings: Settings, lines, days: int, now=None) -> tuple[int, int]:
    """Returns (stored, rejected). Used invitations are never reopened."""
    key = settings.registration_hmac_key
    if not key or len(key.get_secret_value().encode("utf-8")) < 32:
        raise ValueError("REGISTRATION_HMAC_KEY")
    now = now or datetime.now(timezone.utc)
    digests, rejected = set(), 0
    for line in lines:
        if not line.strip():
            continue
        try:
            email = canonical_email(line, synthetic=settings.app_env == "test")
            digests.add(invitation_digest(key.get_secret_value(), email))
        except (ValueError, EmailNotValidError):
            rejected += 1
    stored = 0
    engine = make_engine(
        postgres_url(
            settings.migration_database_url or settings.database_url,
            require_tls=settings.app_env == "pilot",
        )
    )
    try:
        with engine.begin() as connection:
            for digest in sorted(digests):
                statement = insert(RegistrationInvitation).values(
                    email_hmac=digest,
                    created_at=now,
                    expires_at=now + timedelta(days=days),
                )
                result = connection.execute(
                    statement.on_conflict_do_update(
                        index_elements=[RegistrationInvitation.email_hmac],
                        set_={
                            "created_at": now,
                            "expires_at": statement.excluded.expires_at,
                        },
                        where=RegistrationInvitation.consumed_at.is_(None),
                    ).returning(sa.literal(1))
                )
                stored += len(result.fetchall())
    finally:
        engine.dispose()
    return stored, rejected


def main() -> int:
    parser = argparse.ArgumentParser(description="Köra closed-pilot invitations")
    parser.add_argument("action", choices=["add"])
    parser.add_argument(
        "--days", type=int, default=14, choices=range(1, 91), metavar="1-90"
    )
    args = parser.parse_args()
    try:
        stored, rejected = add_invitations(Settings(), sys.stdin, args.days)
    except Exception:
        print(
            "Invitation command failed. Check key, connection and privileges; "
            "nothing read is displayed.",
            file=sys.stderr,
        )
        return 1
    print(f"Invitations stored or renewed: {stored}. Lines rejected: {rejected}.")
    return 1 if rejected else 0


if __name__ == "__main__":
    raise SystemExit(main())
