"""Operator command that registers an approved driver-authorization version."""

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import pytest
import sqlalchemy as sa
from test_registration_validation import synthetic_settings

from kora_api.driver_authorization import (
    DriverAuthorizationError,
    publish_driver_authorization,
)
from kora_api.models import DriverAuthorizationVersion

TEXT = "Texto sintético de autorización de conductora para probar el comando. " * 4
SHA = hashlib.sha256(TEXT.strip().encode()).hexdigest()
FIXED = datetime(2026, 12, 4, 12, tzinfo=timezone.utc)
DOCS = Path(__file__).resolve().parents[3] / "Documentación"


def reason(settings, version, text=TEXT, digest=SHA):
    with pytest.raises(DriverAuthorizationError) as error:
        publish_driver_authorization(settings, version, text, digest)
    return str(error.value)


def test_publication_rules_are_checked_before_connecting(tmp_path):
    test = synthetic_settings(tmp_path)
    pilot = synthetic_settings(tmp_path, app_env="pilot")
    assert reason(test, "Con Espacios") == "VERSION_INVALID"
    assert reason(test, "test-short", "corto") == "TEXT_TOO_SHORT"
    assert reason(test, "test-driver-v1", digest="abc") == "APPROVED_DIGEST_INVALID"
    # One changed character is enough to refuse the text.
    assert (
        reason(test, "test-driver-v1", TEXT + " cambio")
        == "TEXT_DOES_NOT_MATCH_APPROVED_DIGEST"
    )
    for settings, version in (
        (pilot, "test-driver-authorization-v1"),
        (test, "driver-authorization-v1"),
    ):
        assert reason(settings, version) == "VERSION_NOT_ALLOWED_IN_THIS_ENVIRONMENT"


def test_approved_document_text_matches_the_recorded_digest():
    approval = json.loads(
        (DOCS / "AUTORIZACION_CONDUCTORA_APROBACION.json").read_text("utf-8")
    )
    document = (DOCS / "AUTORIZACION_CONDUCTORA_BORRADOR.md").read_text("utf-8")
    body = (
        document.replace("\r\n", "\n")
        .split("## Texto aprobado para lectura antes de enviar")[1]
        .split("## Casilla aprobada")[0]
        .strip()
    )
    assert len(body) == approval["approved_text_characters"]
    assert hashlib.sha256(body.encode()).hexdigest() == approval["approved_text_sha256"]


@pytest.mark.postgres
def test_publish_stores_an_immutable_version(postgres_engine, tmp_path):
    version = "test-driver-cmd-" + uuid4().hex
    settings = synthetic_settings(
        tmp_path,
        database_url=postgres_engine.url.render_as_string(hide_password=False),
    )
    try:
        digest = publish_driver_authorization(
            settings, version, "\r\n" + TEXT + "\r\n", SHA, now=FIXED
        )
        assert digest == SHA
        with postgres_engine.connect() as connection:
            row = connection.execute(
                sa.select(DriverAuthorizationVersion).where(
                    DriverAuthorizationVersion.version == version
                )
            ).one()
        assert row.approved_at == FIXED
        assert row.body == TEXT.strip() and row.content_sha256.hex() == SHA
        # A published version is never replaced, not even with the same text.
        assert reason(settings, version) == "VERSION_ALREADY_EXISTS"
    finally:
        with postgres_engine.begin() as connection:
            connection.execute(
                sa.delete(DriverAuthorizationVersion).where(
                    DriverAuthorizationVersion.version == version
                )
            )
