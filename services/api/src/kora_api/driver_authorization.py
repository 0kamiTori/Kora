"""Operator command that registers an approved driver-authorization version.

    python -m kora_api.driver_authorization publish \
        --version driver-authorization-v1 --sha256 <huella aprobada> < texto.txt

Reads the full approved text from standard input and stores it with its SHA-256
digest in kora.driver_authorization_versions. The digest recorded with the
owner's approval is mandatory: a text that differs from the approved one is
refused before any connection is opened. Run it with the migration credential:
the API role cannot write the table. It never replaces an existing version and
does not open submissions by itself; DRIVER_AUTHORIZATION_VERSION does that.
Test versions (test-*) are accepted only with APP_ENV=test.
"""

import argparse
import hashlib
import re
import sys
from datetime import datetime, timezone

import sqlalchemy as sa

from kora_api.config import Settings
from kora_api.consent import MINIMUM_LENGTH, VERSION
from kora_api.database import make_engine, postgres_url
from kora_api.models import DriverAuthorizationVersion

DIGEST = re.compile(r"[0-9a-f]{64}")


class DriverAuthorizationError(Exception):
    """Carries a short reason code; never the text or a connection detail."""


def publish_driver_authorization(
    settings: Settings, version: str, text: str, approved_sha256: str, now=None
) -> str:
    """Stores the approved text and returns the hex digest of what was stored."""
    body = text.replace("\r\n", "\n").strip()
    if not VERSION.fullmatch(version):
        raise DriverAuthorizationError("VERSION_INVALID")
    if version.startswith("test-") != (settings.app_env == "test"):
        raise DriverAuthorizationError("VERSION_NOT_ALLOWED_IN_THIS_ENVIRONMENT")
    if len(body) < MINIMUM_LENGTH:
        raise DriverAuthorizationError("TEXT_TOO_SHORT")
    if not DIGEST.fullmatch(approved_sha256):
        raise DriverAuthorizationError("APPROVED_DIGEST_INVALID")
    digest = hashlib.sha256(body.encode("utf-8"))
    if digest.hexdigest() != approved_sha256:
        raise DriverAuthorizationError("TEXT_DOES_NOT_MATCH_APPROVED_DIGEST")
    engine = make_engine(
        postgres_url(
            settings.migration_database_url or settings.database_url,
            require_tls=settings.app_env == "pilot",
        )
    )
    try:
        with engine.begin() as connection:
            if connection.scalar(
                sa.select(DriverAuthorizationVersion.version).where(
                    DriverAuthorizationVersion.version == version
                )
            ):
                raise DriverAuthorizationError("VERSION_ALREADY_EXISTS")
            connection.execute(
                sa.insert(DriverAuthorizationVersion).values(
                    version=version,
                    body=body,
                    content_sha256=digest.digest(),
                    approved_at=now or datetime.now(timezone.utc),
                )
            )
    finally:
        engine.dispose()
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Köra driver-authorization catalogue")
    parser.add_argument("action", choices=["publish"])
    parser.add_argument("--version", required=True)
    parser.add_argument("--sha256", required=True)
    args = parser.parse_args()
    try:
        raw = sys.stdin.buffer.read().decode("utf-8-sig")
        digest = publish_driver_authorization(
            Settings(), args.version, raw, args.sha256.lower()
        )
    except DriverAuthorizationError as error:
        print(f"Authorization not published: {error}.", file=sys.stderr)
        return 1
    except Exception:
        print(
            "Authorization command failed. Check input encoding, connection and "
            "privileges; credentials are not displayed.",
            file=sys.stderr,
        )
        return 1
    print(f"Published {args.version}. SHA-256 of the text: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
