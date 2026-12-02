"""Operator command that registers an approved account-consent version.

    python -m kora_api.consent publish --version account-consent-v1 < texto.txt

Reads the full approved text from standard input and stores it with its SHA-256
digest as an approved, immutable row. Run it with the migration credential: the
API role cannot write the catalogue. It never replaces an existing version and
does not enable registration by itself. Test versions (test-*) are accepted only
with APP_ENV=test; every other environment rejects them.
"""

import argparse
import hashlib
import re
import sys
from datetime import datetime, timezone

import sqlalchemy as sa

from kora_api.config import Settings
from kora_api.database import make_engine, postgres_url
from kora_api.models import ConsentVersion

VERSION = re.compile(r"[a-z0-9][a-z0-9.-]{2,99}")
MINIMUM_LENGTH = 200


class ConsentError(Exception):
    """Carries a short reason code; never the text or a connection detail."""


def publish_consent(settings: Settings, version: str, text: str, now=None) -> str:
    """Stores the version as approved and returns the hex digest of its text."""
    body = text.replace("\r\n", "\n").strip()
    if not VERSION.fullmatch(version):
        raise ConsentError("VERSION_INVALID")
    if version.startswith("test-") != (settings.app_env == "test"):
        raise ConsentError("VERSION_NOT_ALLOWED_IN_THIS_ENVIRONMENT")
    if len(body) < MINIMUM_LENGTH:
        raise ConsentError("TEXT_TOO_SHORT")
    digest = hashlib.sha256(body.encode("utf-8"))
    engine = make_engine(
        postgres_url(
            settings.migration_database_url or settings.database_url,
            require_tls=settings.app_env == "pilot",
        )
    )
    try:
        with engine.begin() as connection:
            if connection.scalar(
                sa.select(ConsentVersion.version).where(
                    ConsentVersion.version == version
                )
            ):
                raise ConsentError("VERSION_ALREADY_EXISTS")
            connection.execute(
                sa.insert(ConsentVersion).values(
                    version=version,
                    body=body,
                    content_sha256=digest.digest(),
                    state="approved",
                    approved_at=now or datetime.now(timezone.utc),
                )
            )
    finally:
        engine.dispose()
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Köra account-consent catalogue")
    parser.add_argument("action", choices=["publish"])
    parser.add_argument("--version", required=True)
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read().decode("utf-8-sig")
        digest = publish_consent(Settings(), args.version, raw)
    except ConsentError as error:
        print(f"Consent not published: {error}.", file=sys.stderr)
        return 1
    except Exception:
        print(
            "Consent command failed. Check input encoding, connection and "
            "privileges; credentials are not displayed.",
            file=sys.stderr,
        )
        return 1
    print(f"Published {args.version} as approved. SHA-256 of the text: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
