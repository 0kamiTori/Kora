"""Closed-pilot registration: environment gates and e-mail invitations.

The gates are checked without connecting. The invitation flow runs on the guarded
disposable PostgreSQL with the mode forced to pilot, because a real pilot
configuration requires a remote TLS database that tests must never reach.
"""

import hashlib
from datetime import datetime, timedelta, timezone
from uuid import uuid4

import pytest
import sqlalchemy as sa
from fastapi.testclient import TestClient
from test_base import validate_contract
from test_registration_validation import TODAY, payload, synthetic_settings

from kora_api.invitations import add_invitations
from kora_api.main import create_app
from kora_api.models import (
    Account,
    AccountConsent,
    AccountCredential,
    AccountRole,
    ConsentVersion,
    RegistrationInvitation,
    RegistrationReceipt,
)
from kora_api.registration import RegistrationService
from kora_api.registration_errors import RegistrationError
from kora_api.registration_validation import validate_registration

REMOTE = "postgresql://app:synthetic@pilot-db.example.com/kora_pilot?sslmode=require"
FIXED = datetime(2026, 12, 1, 12, tzinfo=timezone.utc)


def pilot_settings(tmp_path, **changes):
    values = dict(
        app_env="pilot",
        database_url=REMOTE,
        registration_mode="pilot",
        registration_consent_version="account-consent-v1",
    )
    values.update(changes)
    return synthetic_settings(tmp_path, **values)


def mode(settings):
    return create_app(settings).state.registration.mode


def test_pilot_mode_needs_every_gate(tmp_path):
    assert mode(pilot_settings(tmp_path)) == "pilot"
    assert mode(synthetic_settings(tmp_path)) == "synthetic_test"
    closed = [
        {"app_env": "test"},
        {"app_env": "local"},
        {"app_env": "integration"},
        {"registration_mode": "disabled"},
        {"registration_mode": "synthetic_test"},
        {"registration_consent_version": None},
        {"registration_consent_version": "test-account-consent-v1"},
        {"registration_hmac_key": None},
        {"registration_hmac_key": "short"},
        {"database_url": None},
        {"database_url": REMOTE.replace("?sslmode=require", "")},
        {"database_url": REMOTE.replace("kora_pilot", "kora_test_pilot")},
        {"database_url": "postgresql://a:b@127.0.0.1/kora_pilot?sslmode=require"},
        {"database_url": "postgresql://a:b@localhost/kora_pilot?sslmode=require"},
    ]
    for changes in closed:
        assert mode(pilot_settings(tmp_path, **changes)) is None, changes
    # The synthetic flow cannot be opened with pilot values either.
    for changes in [
        {"app_env": "pilot"},
        {"registration_mode": "pilot"},
        {"database_url": REMOTE},
        {"registration_consent_version": "account-consent-v1"},
    ]:
        assert mode(synthetic_settings(tmp_path, **changes)) is None, changes


def test_closed_pilot_configuration_answers_disabled_without_connecting(tmp_path):
    settings = pilot_settings(tmp_path, registration_mode="disabled")
    with TestClient(create_app(settings), base_url="http://localhost") as client:
        policy = client.get("/api/v2/registration-policy").json()
        assert policy["registration_enabled"] is False and policy["consent"] is None
        response = client.post(
            "/api/v2/accounts",
            json=payload(),
            headers={"Idempotency-Key": str(uuid4())},
        )
        assert response.status_code == 503
        assert response.json()["code"] == "REGISTRATION_DISABLED"


def test_pilot_validation_takes_real_domains_and_rejects_reserved_ones():
    real = validate_registration(
        payload(email=" Persona@Example.ORG "), TODAY, synthetic=False
    )
    assert real.email == "persona@example.org"
    for email in [
        "cuenta01@kora.example.invalid",
        "a@b.test",
        "a@localhost",
        "sin-arroba",
    ]:
        with pytest.raises(RegistrationError) as error:
            validate_registration(payload(email=email), TODAY, synthetic=False)
        assert error.value.code == "CONTACT_INVALID"
    # The synthetic flow keeps refusing ordinary domains.
    with pytest.raises(RegistrationError) as error:
        validate_registration(payload(email="persona@example.org"), TODAY)
    assert error.value.code == "VALIDATION_ERROR"


@pytest.fixture
def pilot(postgres_engine, tmp_path, monkeypatch):
    namespace = "pilot" + uuid4().hex
    version = "account-consent-" + namespace
    body = "Texto sintético para probar el modo de piloto en la base desechable."
    with postgres_engine.begin() as connection:
        connection.execute(
            sa.insert(ConsentVersion).values(
                version=version,
                body=body,
                content_sha256=hashlib.sha256(body.encode()).digest(),
                state="approved",
                approved_at=FIXED - timedelta(days=1),
            )
        )
    url = postgres_engine.url.render_as_string(hide_password=False)
    settings = synthetic_settings(
        tmp_path, database_url=url, registration_consent_version=version
    )
    # Force the mode only here: the real gate demands a remote TLS database.
    monkeypatch.setattr(RegistrationService, "mode", property(lambda self: "pilot"))
    app = create_app(settings)
    service = app.state.registration
    service.clock = lambda: FIXED
    digests = []

    def email(name):
        return f"{name}@{namespace}.example.org"

    def invite(name, days=14, now=FIXED):
        digest = service.invitation_key(email(name))
        with postgres_engine.begin() as connection:
            connection.execute(
                sa.insert(RegistrationInvitation).values(
                    email_hmac=digest,
                    created_at=now,
                    expires_at=now + timedelta(days=days),
                )
            )
        digests.append(digest)
        return digest

    def data(name, **changes):
        return payload(
            email=email(name), consent={"accepted": True, "version": version}, **changes
        )

    with TestClient(app, raise_server_exceptions=False) as client:
        try:
            yield client, service, invite, data, email, settings, digests
        finally:
            # Cleanup confined to this fixture's namespace on the disposable database.
            with postgres_engine.begin() as connection:
                ids = list(
                    connection.scalars(
                        sa.select(Account.id).where(
                            Account.email_canonical.like(f"%@{namespace}.example.org")
                        )
                    )
                )
                connection.execute(
                    sa.delete(RegistrationInvitation).where(
                        sa.or_(
                            RegistrationInvitation.email_hmac.in_(digests),
                            RegistrationInvitation.account_id.in_(ids),
                        )
                    )
                )
                for model in (
                    RegistrationReceipt,
                    AccountConsent,
                    AccountCredential,
                    AccountRole,
                ):
                    connection.execute(
                        sa.delete(model).where(model.account_id.in_(ids))
                    )
                connection.execute(sa.delete(Account).where(Account.id.in_(ids)))
                connection.execute(
                    sa.delete(ConsentVersion).where(ConsentVersion.version == version)
                )


def post(client, body, key=None):
    return client.post(
        "/api/v2/accounts", json=body, headers={"Idempotency-Key": str(key or uuid4())}
    )


def phone(number):
    return {"country_calling_code": "+57", "national_number": number}


@pytest.mark.postgres
def test_pilot_policy_and_invited_account(pilot, postgres_engine):
    client, _, invite, data, _, _, _ = pilot
    policy = client.get("/api/v2/registration-policy").json()
    validate_contract("RegistrationPolicy", policy)
    assert policy["registration_enabled"] is True
    assert policy["policy_version"] == "registration-v2-pilot"

    digest = invite("invitada")
    key = uuid4()
    created = post(client, data("invitada", phone=phone("3015550111")), key)
    assert created.status_code == 201, created.text
    validate_contract("AccountCreatedV2", created.json())
    # A lost answer is recovered with the same key, although the invitation is used.
    replay = post(client, data("invitada", phone=phone("3015550111")), key)
    assert replay.status_code == 201
    assert replay.headers["Idempotency-Replayed"] == "true"
    assert replay.json()["id"] == created.json()["id"]
    with postgres_engine.connect() as connection:
        row = connection.execute(
            sa.select(
                RegistrationInvitation.consumed_at, RegistrationInvitation.account_id
            ).where(RegistrationInvitation.email_hmac == digest)
        ).one()
        assert row.consumed_at == FIXED and str(row.account_id) == created.json()["id"]
    # A used invitation does not open a second account.
    again = post(client, data("invitada", phone=phone("3015550112")))
    assert again.status_code == 409 and again.json()["code"] == "CONTACT_NOT_AVAILABLE"


@pytest.mark.postgres
def test_pilot_rejects_uninvited_expired_and_synthetic_contacts(pilot, postgres_engine):
    client, _, invite, data, email, _, _ = pilot
    outsider = post(client, data("ajena", phone=phone("3015550121")))
    assert outsider.status_code == 409
    assert outsider.json()["code"] == "CONTACT_NOT_AVAILABLE"
    assert email("ajena") not in outsider.text

    invite("vencida", days=1, now=FIXED - timedelta(days=2))
    expired = post(client, data("vencida", phone=phone("3015550122")))
    assert (
        expired.status_code == 409 and expired.json()["code"] == "CONTACT_NOT_AVAILABLE"
    )

    synthetic = post(client, payload(consent=data("x")["consent"]))
    assert (
        synthetic.status_code == 422 and synthetic.json()["code"] == "CONTACT_INVALID"
    )
    with postgres_engine.connect() as connection:
        assert (
            connection.scalar(
                sa.select(sa.func.count())
                .select_from(Account)
                .where(Account.email_canonical.in_([email("ajena"), email("vencida")]))
            )
            == 0
        )


@pytest.mark.postgres
def test_invitation_command_stores_digests_only(pilot, postgres_engine):
    client, service, _, data, email, settings, digests = pilot
    pilot_like = settings.model_copy(update={"app_env": "local"})
    lines = [
        email("lista") + "\n",
        "  " + email("Lista").upper() + "  \n",
        "\n",
        "no-es-correo\n",
    ]
    assert add_invitations(pilot_like, lines, 14, now=FIXED) == (1, 1)
    digest = service.invitation_key(email("lista"))
    digests.append(digest)
    with postgres_engine.connect() as connection:
        stored = connection.execute(
            sa.select(RegistrationInvitation).where(
                RegistrationInvitation.email_hmac == digest
            )
        ).one()
        assert (
            stored.expires_at == FIXED + timedelta(days=14)
            and stored.consumed_at is None
        )
        assert (
            len(stored.email_hmac) == 32
            and email("lista").encode() not in stored.email_hmac
        )
    # Renewing an unused invitation extends it; a used one is never reopened.
    assert add_invitations(pilot_like, [email("lista")], 30, now=FIXED) == (1, 0)
    assert post(client, data("lista", phone=phone("3015550131"))).status_code == 201
    assert add_invitations(pilot_like, [email("lista")], 30, now=FIXED) == (0, 0)
    weak = settings.model_copy(update={"registration_hmac_key": None})
    with pytest.raises(ValueError):
        add_invitations(weak, [email("lista")], 14)
