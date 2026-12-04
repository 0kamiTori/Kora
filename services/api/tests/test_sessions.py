"""Sign-in, current session and sign-out for accounts created by registration.

Runs on the guarded disposable PostgreSQL through the pilot fixture, which
registers real rows in its own namespace and removes them afterwards.
"""

import hashlib
from datetime import timedelta
from uuid import uuid4

import pytest
import sqlalchemy as sa
from fastapi.testclient import TestClient
from test_pilot_registration import FIXED, pilot, post  # noqa: F401
from test_registration_validation import synthetic_settings

from kora_api.main import create_app
from kora_api.models import AccountSession
from kora_api.sessions import MESSAGES, SESSION_LIFETIME

PASSWORD = "PruebaKora2026!"


@pytest.fixture
def signed_up(pilot):  # noqa: F811
    client, _, invite, data, email, _, _ = pilot
    client.app.state.sessions.clock = lambda: FIXED
    invite("ana")
    created = post(client, data("ana"))
    assert created.status_code == 201, created.text
    return client, email("ana"), created.json()


def sign_in(client, email, password=PASSWORD):
    return client.post("/api/v2/sessions", json={"email": email, "password": password})


def validate_session(name, instance):
    import json
    from pathlib import Path

    from jsonschema import Draft202012Validator

    document = json.loads(
        (
            Path(__file__).resolve().parents[3]
            / "Documentación/Contratos/sessions-v2.openapi.json"
        ).read_text(encoding="utf-8")
    )
    Draft202012Validator(
        {"$ref": f"#/components/schemas/{name}", "components": document["components"]}
    ).validate(instance)


def auth(token):
    return {"Authorization": f"Bearer {token}"}


@pytest.mark.postgres
def test_sign_in_current_and_sign_out(signed_up, postgres_engine):
    client, email, created = signed_up
    response = sign_in(client, f"  {email.upper()} ")
    assert response.status_code == 201, response.text
    assert response.headers["cache-control"] == "no-store"
    body = response.json()
    assert set(body) == {"token", "expires_at", "account"}
    assert body["expires_at"] == (FIXED + SESSION_LIFETIME).isoformat()
    account = body["account"]
    validate_session("SessionCreated", body)
    assert account == {
        "id": created["id"],
        "display_name": created["display_name"],
        "roles": ["passenger"],
        "onboarding_intent": "passenger",
        "driver_approved": False,
        "driver_review_status": "not_submitted",
        "created_at": created["created_at"],
    }
    # The answer never returns contact data, the birth date or the password.
    assert email not in response.text and PASSWORD not in response.text
    token = body["token"]
    with postgres_engine.connect() as connection:
        stored = connection.execute(
            sa.select(AccountSession).where(
                AccountSession.account_id == sa.text(f"'{created['id']}'::uuid")
            )
        ).all()
    assert len(stored) == 1
    assert stored[0].token_sha256 == hashlib.sha256(token.encode()).digest()
    assert stored[0].revoked_at is None

    current = client.get("/api/v2/sessions/current", headers=auth(token))
    assert current.status_code == 200
    assert current.json() == {"expires_at": body["expires_at"], "account": account}
    validate_session("SessionCurrent", current.json())

    assert (
        client.delete("/api/v2/sessions/current", headers=auth(token)).status_code
        == 204
    )
    for call in (client.get, client.delete):
        ended = call("/api/v2/sessions/current", headers=auth(token))
        assert ended.status_code == 401
        assert ended.json()["code"] == "SESSION_INVALID"
        assert ended.headers["www-authenticate"] == "Bearer"


@pytest.mark.postgres
def test_wrong_password_and_unknown_email_answer_the_same(signed_up):
    client, email, _ = signed_up
    wrong = sign_in(client, email, "OtraClave2026!")
    unknown = sign_in(client, "nadie@" + email.split("@")[1])
    too_long = sign_in(client, email, "x" * 300)
    for response in (wrong, unknown, too_long):
        assert response.status_code == 401
        body = response.json()
        body.pop("request_id")
        assert body == {
            "code": "INVALID_CREDENTIALS",
            "message": MESSAGES["INVALID_CREDENTIALS"][1],
            "retryable": False,
            "field_errors": [],
        }
        assert "token" not in response.text


@pytest.mark.postgres
def test_sessions_expire_and_each_device_gets_its_own(signed_up):
    client, email, _ = signed_up
    first = sign_in(client, email).json()["token"]
    second = sign_in(client, email).json()["token"]
    assert first != second
    client.delete("/api/v2/sessions/current", headers=auth(first))
    assert (
        client.get("/api/v2/sessions/current", headers=auth(second)).status_code == 200
    )
    client.app.state.sessions.clock = lambda: FIXED + SESSION_LIFETIME
    expired = client.get("/api/v2/sessions/current", headers=auth(second))
    assert expired.status_code == 401
    assert expired.json()["code"] == "SESSION_INVALID"


@pytest.mark.postgres
def test_repeated_attempts_are_limited(signed_up):
    client, email, _ = signed_up
    codes = [sign_in(client, email, "OtraClave2026!").status_code for _ in range(11)]
    assert codes[:10] == [401] * 10 and codes[10] == 429
    limited = sign_in(client, email)
    assert limited.json()["code"] == "RATE_LIMITED"
    assert limited.headers["retry-after"] == "60"


def offline_client(tmp_path, **changes):
    return TestClient(
        create_app(synthetic_settings(tmp_path, **changes)),
        base_url="http://localhost",
        raise_server_exceptions=False,
    )


def test_malformed_requests_are_refused_without_a_database(tmp_path):
    with offline_client(tmp_path) as client:
        cases = [
            ({"json": {"email": "a@b.co"}}, 422, "REQUIRED_FIELDS_MISSING"),
            ({"json": {"email": " ", "password": ""}}, 422, "REQUIRED_FIELDS_MISSING"),
            ({"json": {"email": 1, "password": []}}, 422, "REQUIRED_FIELDS_MISSING"),
            (
                {"json": {"email": "a@b.co", "password": "x", "role": "admin"}},
                400,
                "REQUEST_INVALID",
            ),
            ({"json": ["a@b.co", "x"]}, 400, "REQUEST_INVALID"),
            (
                {"content": "{", "headers": {"Content-Type": "application/json"}},
                400,
                "REQUEST_INVALID",
            ),
            ({"content": "email=a"}, 415, "UNSUPPORTED_MEDIA_TYPE"),
        ]
        for arguments, status, code in cases:
            response = client.post("/api/v2/sessions", **arguments)
            assert (response.status_code, response.json()["code"]) == (status, code)
        missing = client.post("/api/v2/sessions", json={"password": "x"}).json()
        assert [item["field"] for item in missing["field_errors"]] == ["email"]


def test_missing_or_malformed_bearer_is_refused_without_a_database(tmp_path):
    with offline_client(tmp_path) as client:
        for headers in (
            {},
            {"Authorization": "Bearer "},
            {"Authorization": "Basic abc"},
            {"Authorization": "Bearer " + "x" * 200},
            {"Authorization": "Bearer ñ".encode("latin-1")},
        ):
            for call in (client.get, client.delete):
                response = call("/api/v2/sessions/current", headers=headers)
                assert response.status_code == 401
                assert response.json()["code"] == "SESSION_INVALID"


def test_sign_in_is_unavailable_without_the_service_key(tmp_path):
    for key in (None, "short"):
        with offline_client(tmp_path, registration_hmac_key=key) as client:
            response = client.post(
                "/api/v2/sessions", json={"email": "a@b.co", "password": "x"}
            )
            assert response.status_code == 503
            assert response.json()["code"] == "SESSIONS_UNAVAILABLE"


def test_database_failure_is_reported_without_details(tmp_path):
    # The synthetic URL points at a closed local port.
    with offline_client(tmp_path) as client:
        response = client.post(
            "/api/v2/sessions",
            json={"email": f"{uuid4().hex}@b.co", "password": "PruebaKora2026!"},
        )
        assert response.status_code == 503
        body = response.json()
        assert body["code"] == "DATABASE_UNAVAILABLE" and body["retryable"] is True
        assert "127.0.0.1" not in response.text and "incident_id" in body
        assert timedelta(0) < SESSION_LIFETIME


def test_messages_and_answers_match_the_contract(tmp_path):
    import json
    from pathlib import Path

    from jsonschema import Draft202012Validator

    from kora_api.sessions import RETRYABLE

    document = json.loads(
        (
            Path(__file__).resolve().parents[3]
            / "Documentación/Contratos/sessions-v2.openapi.json"
        ).read_text(encoding="utf-8")
    )
    assert set(document["x-error-codes"]) == set(MESSAGES)
    for code, expected in document["x-error-codes"].items():
        assert MESSAGES[code] == (expected["http_status"], expected["message"])
        assert (code in RETRYABLE) == expected["retryable"]
    schema = {
        "$ref": "#/components/schemas/SessionError",
        "components": document["components"],
    }
    with offline_client(tmp_path) as client:
        for response in (
            client.post("/api/v2/sessions", json={"password": "x"}),
            client.get("/api/v2/sessions/current"),
            client.post("/api/v2/sessions", json={"email": "a@b.co", "password": "x"}),
        ):
            Draft202012Validator(schema).validate(response.json())
