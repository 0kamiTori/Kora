"""Driver applications: submit, corrections, rejection, appeals and waiting period.

Administrative decisions are simulated by writing the row directly, as the
portal does with its own role; the API under test never takes them.
"""

import hashlib
from datetime import date, datetime, timedelta
from uuid import uuid4

import pytest
import sqlalchemy as sa
from test_pilot_registration import FIXED, pilot, post  # noqa: F401
from test_sessions import PASSWORD, auth, offline_client, sign_in

from kora_api.driver_applications import (
    MAX_APPEALS,
    MESSAGES,
    REAPPLY_WAIT,
    DriverApplicationError,
    DriverApplicationService,
    validate_application,
)
from kora_api.models import (
    DriverApplication,
    DriverApplicationEvent,
    DriverAuthorizationVersion,
)

URL = "/api/v2/driver-application"
TODAY = date(2026, 12, 3)


def form(**changes):
    return {
        "legal_name": "Ana María Prueba Ríos",
        "document_type": "CC",
        "document_number": "1.098.765.432",
        "license_number": "1098765432",
        "license_category": "b1",
        "license_expires_on": "2030-05-01",
        "vehicle_plate": "abc-123",
        "vehicle_brand": "Renault",
        "vehicle_model": "Logan",
        "vehicle_year": 2019,
        "vehicle_color": "Gris",
        **changes,
    }


@pytest.fixture
def driver(pilot, postgres_engine):  # noqa: F811
    client, _, invite, data, email, settings, _ = pilot
    version = "driver-authorization-" + uuid4().hex
    body = "Texto sintético de autorización para la solicitud de conductora."
    with postgres_engine.begin() as connection:
        connection.execute(
            sa.insert(DriverAuthorizationVersion).values(
                version=version,
                body=body,
                content_sha256=hashlib.sha256(body.encode()).digest(),
                approved_at=FIXED - timedelta(days=1),
            )
        )
    settings.driver_authorization_version = version
    state = client.app.state
    state.sessions.clock = state.drivers.clock = lambda: FIXED
    invite("ana")
    assert post(client, data("ana")).status_code == 201
    token = sign_in(client, email("ana")).json()["token"]

    def send(**changes):
        return client.put(
            URL,
            json={
                **form(),
                "authorization": {"accepted": True, "version": version},
                **changes,
            },
            headers=auth(token),
        )

    def decide(status, reason=None, at=FIXED):
        """What the portal does with its own role."""
        with postgres_engine.begin() as connection:
            connection.execute(
                sa.update(DriverApplication)
                .where(
                    DriverApplication.id
                    == sa.select(DriverApplication.id)
                    .order_by(DriverApplication.submitted_at.desc())
                    .where(DriverApplication.authorization_version == version)
                    .limit(1)
                    .scalar_subquery()
                )
                .values(
                    status=status,
                    decision_reason=reason,
                    decided_at=at,
                    decided_by="Verificación",
                    next_application_at=sa.case(
                        (
                            DriverApplication.appeals_used == MAX_APPEALS,
                            at + REAPPLY_WAIT,
                        )
                    )
                    if status == "rejected"
                    else None,
                )
            )

    try:
        yield client, token, send, decide, version
    finally:
        with postgres_engine.begin() as connection:
            ids = sa.select(DriverApplication.id).where(
                DriverApplication.authorization_version == version
            )
            connection.execute(
                sa.delete(DriverApplicationEvent).where(
                    DriverApplicationEvent.application_id.in_(ids)
                )
            )
            connection.execute(
                sa.delete(DriverApplication).where(
                    DriverApplication.authorization_version == version
                )
            )
            connection.execute(
                sa.delete(DriverAuthorizationVersion).where(
                    DriverAuthorizationVersion.version == version
                )
            )


def get(client, token):
    return client.get(URL, headers=auth(token))


@pytest.mark.postgres
def test_starts_as_draft_and_submits(driver, postgres_engine):
    client, token, send, _, version = driver
    start = get(client, token).json()
    assert start["available"] is True
    assert start["authorization"]["version"] == version
    assert start["application"] is None
    assert start["review"] == {
        "stage": "draft",
        "appeals_used": 0,
        "reason": None,
        "next_application_at": None,
        "can_submit": True,
        "can_appeal": False,
    }
    sent = send()
    assert sent.status_code == 200, sent.text
    body = sent.json()
    assert body["review"]["stage"] == "pending"
    assert body["review"]["can_submit"] is False
    application = body["application"]
    # Values are stored normalised.
    assert application["document_number"] == "1098765432"
    assert application["vehicle_plate"] == "ABC123"
    assert application["license_category"] == "B1"
    assert application["legal_name"] == "Ana María Prueba Ríos"
    assert get(client, token).json() == body
    with postgres_engine.connect() as connection:
        kinds = connection.scalars(
            sa.select(DriverApplicationEvent.kind).where(
                DriverApplicationEvent.application_id
                == sa.text(f"'{application['id']}'::uuid")
            )
        ).all()
    assert kinds == ["submitted"]
    # A second application while one is under review is refused.
    again = send()
    assert again.status_code == 409
    assert again.json()["code"] == "APPLICATION_NOT_ALLOWED"


@pytest.mark.postgres
def test_corrections_are_resubmitted_on_the_same_application(driver):
    client, token, send, decide, _ = driver
    first = send().json()["application"]["id"]
    decide("corrections", "La placa no coincide con el modelo indicado.")
    review = get(client, token).json()["review"]
    assert review["stage"] == "corrections"
    assert review["reason"] == "La placa no coincide con el modelo indicado."
    assert review["can_submit"] is True
    fixed = send(vehicle_plate="XYZ987").json()
    assert fixed["application"]["id"] == first
    assert fixed["application"]["vehicle_plate"] == "XYZ987"
    assert fixed["review"]["stage"] == "pending"
    assert fixed["review"]["reason"] is None


@pytest.mark.postgres
def test_rejection_allows_two_appeals_and_then_a_waiting_period(driver):
    client, token, send, decide, _ = driver
    first = send().json()["application"]["id"]

    def appeal(reason="Mi licencia está vigente y la categoría es correcta."):
        return client.post(
            URL + "/appeal", json={"reason": reason}, headers=auth(token)
        )

    assert appeal().json()["code"] == "APPLICATION_NOT_ALLOWED"
    for used in (1, 2):
        at = FIXED + timedelta(days=used)
        client.app.state.drivers.clock = lambda: at
        decide("rejected", "La licencia no corresponde a la categoría exigida.", at)
        review = get(client, token).json()["review"]
        assert review["stage"] == "rejected" and review["can_appeal"] is True
        assert review["can_submit"] is False
        assert review["next_application_at"] is None
        sent = appeal()
        assert sent.status_code == 200, sent.text
        assert sent.json()["review"] == {
            "stage": "appeal_pending",
            "appeals_used": used,
            "reason": None,
            "next_application_at": None,
            "can_submit": False,
            "can_appeal": False,
        }
        assert appeal().json()["code"] == "APPLICATION_NOT_ALLOWED"
    decision = FIXED + timedelta(days=3)
    deadline = decision + timedelta(days=30)
    client.app.state.drivers.clock = lambda: decision
    decide("rejected", "Decisión definitiva tras la segunda apelación.", decision)
    final = get(client, token).json()["review"]
    assert datetime.fromisoformat(final["next_application_at"]) == deadline
    assert final["can_appeal"] is False and final["appeals_used"] == 2
    assert appeal().status_code == 409
    client.app.state.drivers.clock = lambda: deadline - timedelta(microseconds=1)
    assert get(client, token).json()["review"]["can_submit"] is False
    assert send().json()["code"] == "APPLICATION_NOT_ALLOWED"
    # The device clock is irrelevant: only the server date opens a new application.
    client.app.state.drivers.clock = lambda: deadline
    assert get(client, token).json()["review"]["can_submit"] is True
    renewed = send()
    assert renewed.status_code == 200
    assert renewed.json()["application"]["id"] != first
    assert renewed.json()["review"]["appeals_used"] == 0


@pytest.mark.parametrize("used", [0, 1])
@pytest.mark.postgres
def test_old_expired_date_cannot_bypass_appeals(driver, postgres_engine, used):
    client, token, send, _, _ = driver
    key = send().json()["application"]["id"]
    with postgres_engine.begin() as connection:
        connection.execute(
            sa.update(DriverApplication)
            .where(DriverApplication.id == key)
            .values(
                status="rejected",
                appeals_used=used,
                decided_at=FIXED,
                next_application_at=FIXED + REAPPLY_WAIT,
            )
        )
    client.app.state.drivers.clock = lambda: FIXED + timedelta(days=31)
    review = get(client, token).json()["review"]
    assert review["next_application_at"] is None and review["can_appeal"]
    assert not review["can_submit"]
    assert send().status_code == 409
    result = client.post(
        URL + "/appeal",
        json={"reason": "Solicito revisar la decisión."},
        headers=auth(token),
    )
    assert result.json()["review"]["appeals_used"] == used + 1
    with postgres_engine.connect() as connection:
        assert (
            connection.scalar(
                sa.select(DriverApplication.next_application_at).where(
                    DriverApplication.id == key
                )
            )
            is None
        )


@pytest.mark.parametrize(
    ("stage", "used", "days", "allowed"),
    [
        ("rejected", 0, 30, False),
        ("rejected", 1, 30, False),
        ("appeal_pending", 2, 30, False),
        ("approved", 2, 30, False),
        ("rejected", 2, None, False),
        ("rejected", 2, 29, False),
        ("rejected", 2, 30, True),
    ],
)
def test_reapply_requires_final_decision_and_full_wait(stage, used, days, allowed):
    service = DriverApplicationService(None, None, None)
    deadline = FIXED + timedelta(days=30)
    application = DriverApplication(
        status=stage,
        appeals_used=used,
        decided_at=FIXED,
        next_application_at=FIXED + timedelta(days=days) if days else None,
    )
    authorization = DriverAuthorizationVersion()
    service.clock = lambda: deadline - timedelta(microseconds=1)
    assert not service._can_submit(application, authorization)
    service.clock = lambda: deadline
    assert service._can_submit(application, authorization) is allowed
    assert not service._can_submit(application, None)


@pytest.mark.postgres
def test_approved_application_is_final_for_the_app(driver):
    client, token, send, decide, _ = driver
    send()
    decide("approved")
    review = get(client, token).json()["review"]
    assert review["stage"] == "approved"
    assert review["can_submit"] is False and review["can_appeal"] is False
    assert send().status_code == 409
    # Approval does not change the account: no driver role, no trips.
    account = client.get("/api/v2/sessions/current", headers=auth(token)).json()
    assert account["account"]["roles"] == ["passenger"]
    assert account["account"]["driver_approved"] is False


@pytest.mark.postgres
def test_authorization_is_required_and_must_be_current(driver):
    client, token, send, _, version = driver
    for value in (None, {}, {"accepted": False, "version": version}, "sí"):
        response = send(authorization=value)
        assert response.status_code == 422
        assert response.json()["code"] == "AUTHORIZATION_REQUIRED"
    changed = send(authorization={"accepted": True, "version": "otra"})
    assert changed.status_code == 409
    assert changed.json()["code"] == "AUTHORIZATION_VERSION_CHANGED"
    assert get(client, token).json()["application"] is None


@pytest.mark.postgres
def test_invalid_data_names_each_field(driver):
    client, token, send, _, _ = driver
    response = send(
        legal_name="Ana",
        document_type="TI",
        license_expires_on="2020-01-01",
        vehicle_plate="AB1234",
        vehicle_year=1980,
    )
    assert response.status_code == 422
    body = response.json()
    assert body["code"] == "VALIDATION_ERROR"
    assert [item["field"] for item in body["field_errors"]] == [
        "legal_name",
        "document_type",
        "license_expires_on",
        "vehicle_plate",
        "vehicle_year",
    ]
    # Submitted values are never echoed back.
    assert "AB1234" not in response.text
    missing = send(vehicle_color=" ", license_number=None)
    assert missing.json()["code"] == "REQUIRED_FIELDS_MISSING"
    assert {item["field"] for item in missing.json()["field_errors"]} == {
        "license_number",
        "vehicle_color",
    }
    assert send(extra="x").json()["code"] == "REQUEST_INVALID"
    short = client.post(URL + "/appeal", json={"reason": "corto"}, headers=auth(token))
    assert short.status_code == 422
    assert short.json()["field_errors"][0]["field"] == "reason"


@pytest.mark.postgres
def test_closed_without_an_approved_authorization(driver):
    client, token, send, _, _ = driver
    client.app.state.drivers.settings.driver_authorization_version = None
    closed = get(client, token).json()
    assert closed["available"] is False and closed["authorization"] is None
    assert closed["review"]["can_submit"] is False
    response = send()
    assert response.status_code == 503
    assert response.json()["code"] == "APPLICATIONS_UNAVAILABLE"
    assert response.json()["retryable"] is False


@pytest.mark.postgres
def test_each_account_sees_only_its_own_application(driver, pilot):  # noqa: F811
    client, token, send, _, _ = driver
    send()
    _, _, invite, data, email, _, _ = pilot
    invite("bea")
    created = post(
        client,
        data(
            "bea",
            phone={"country_calling_code": "+57", "national_number": "3015550177"},
        ),
    )
    assert created.status_code == 201, created.text
    other = client.post(
        "/api/v2/sessions", json={"email": email("bea"), "password": PASSWORD}
    ).json()["token"]
    assert get(client, other).json()["application"] is None
    assert get(client, token).json()["application"] is not None


def test_requires_a_session_without_touching_the_database(tmp_path):
    with offline_client(tmp_path) as client:
        for response in (
            client.get(URL),
            client.put(URL, json=form()),
            client.post(URL + "/appeal", json={"reason": "x" * 30}),
            client.get(URL, headers={"Authorization": "Basic abc"}),
        ):
            assert response.status_code == 401
            assert response.json()["code"] == "SESSION_INVALID"


def test_validation_rules():
    values = validate_application(form(), TODAY)
    assert values["license_expires_on"] == date(2030, 5, 1)
    for changes in (
        {"legal_name": "Ana1 Prueba"},
        {"legal_name": "Monónimo"},
        {"document_number": "12"},
        {"license_category": "A2"},
        {"license_expires_on": "01/05/2030"},
        {"vehicle_year": "2019"},
        {"vehicle_year": True},
        {"vehicle_year": TODAY.year + 2},
        {"vehicle_brand": "R\u0000"},
    ):
        with pytest.raises(DriverApplicationError) as failure:
            validate_application(form(**changes), TODAY)
        assert failure.value.code == "VALIDATION_ERROR"
        assert list(failure.value.fields) == list(changes)
    assert all(len(pair) == 2 for pair in MESSAGES.values())


@pytest.mark.parametrize(
    ("year", "accepted"),
    [(1989, False), (1990, True), (1991, True), (TODAY.year, True)],
)
def test_vehicle_model_year_starts_at_1990_without_one_year_age_rule(year, accepted):
    if accepted:
        assert (
            validate_application(form(vehicle_year=year), TODAY)["vehicle_year"] == year
        )
    else:
        with pytest.raises(DriverApplicationError) as error:
            validate_application(form(vehicle_year=year), TODAY)
        assert error.value.fields == {"vehicle_year": "INVALID"}
