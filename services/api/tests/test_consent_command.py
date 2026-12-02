"""Operator command that registers an approved consent version."""

import hashlib
from datetime import datetime, timezone
from uuid import uuid4

import pytest
import sqlalchemy as sa
from test_registration_validation import synthetic_settings

from kora_api.consent import ConsentError, publish_consent
from kora_api.models import ConsentVersion

TEXT = "Texto sintético de consentimiento para probar el comando de publicación. " * 4
FIXED = datetime(2026, 12, 2, 12, tzinfo=timezone.utc)


def reason(settings, version, text=TEXT):
    with pytest.raises(ConsentError) as error:
        publish_consent(settings, version, text)
    return str(error.value)


def test_publication_rules_are_checked_before_connecting(tmp_path):
    test = synthetic_settings(tmp_path)
    pilot = synthetic_settings(tmp_path, app_env="pilot")
    assert reason(test, "Con Espacios") == "VERSION_INVALID"
    assert reason(test, "x") == "VERSION_INVALID"
    assert reason(test, "test-short", "corto") == "TEXT_TOO_SHORT"
    # A test text never reaches a real catalogue, and tests never publish a real one.
    for settings in (pilot, synthetic_settings(tmp_path, app_env="local")):
        assert (
            reason(settings, "test-account-consent-v1")
            == "VERSION_NOT_ALLOWED_IN_THIS_ENVIRONMENT"
        )
    assert (
        reason(test, "account-consent-v1") == "VERSION_NOT_ALLOWED_IN_THIS_ENVIRONMENT"
    )


@pytest.mark.postgres
def test_publish_stores_an_approved_immutable_version(postgres_engine, tmp_path):
    version = "test-cmd-" + uuid4().hex
    settings = synthetic_settings(
        tmp_path,
        database_url=postgres_engine.url.render_as_string(hide_password=False),
    )
    try:
        digest = publish_consent(settings, version, "\r\n" + TEXT + "\r\n", now=FIXED)
        assert digest == hashlib.sha256(TEXT.strip().encode()).hexdigest()
        with postgres_engine.connect() as connection:
            row = connection.execute(
                sa.select(ConsentVersion).where(ConsentVersion.version == version)
            ).one()
        assert row.state == "approved" and row.approved_at == FIXED
        assert row.body == TEXT.strip() and row.content_sha256.hex() == digest
        # A published version is never replaced, not even with the same text.
        assert reason(settings, version) == "VERSION_ALREADY_EXISTS"
        assert reason(settings, version, TEXT + " cambio") == "VERSION_ALREADY_EXISTS"
    finally:
        with postgres_engine.begin() as connection:
            connection.execute(
                sa.delete(ConsentVersion).where(ConsentVersion.version == version)
            )
