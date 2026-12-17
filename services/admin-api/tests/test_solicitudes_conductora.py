"""Solicitudes de conductora: el portal lee lo que la app envió y registra la decisión.

El esquema kora y las cuentas salen del código real de services/api (alta_v2.py).
La solicitud se inserta aquí con datos sintéticos, como lo haría esa API.
"""
import hashlib
import uuid
from datetime import datetime, timedelta

import psycopg
import pytest
from fastapi.testclient import TestClient

from test_flujo_completo import API, admin_headers, alta_v2, synthetic_account

URL = f"{API}/driver-applications"
VERSION = "driver-authorization-test-web"
TEXT = "PRUEBA SINTÉTICA. Autorizo el tratamiento ficticio de datos de la solicitud."


def new_application(status: str = "pending", appeals: int = 0) -> str:
    from app.db import tx

    account = alta_v2([synthetic_account("Lucía Ejemplo", "driver")])[0]
    assert account["status"] == 201
    key = str(uuid.uuid4())
    with tx() as cur:
        cur.execute(
            "INSERT INTO kora.driver_authorization_versions (version, body, content_sha256, approved_at) "
            "VALUES (%s, %s, %s, now()) ON CONFLICT DO NOTHING",
            (VERSION, TEXT, hashlib.sha256(TEXT.encode()).digest()),
        )
        cur.execute(
            "INSERT INTO kora.driver_applications (id, account_id, status, legal_name, document_type, "
            "document_number, license_number, license_category, license_expires_on, vehicle_plate, "
            "vehicle_brand, vehicle_model, vehicle_year, vehicle_color, authorization_version, "
            "authorized_at, submitted_at, updated_at, appeals_used) VALUES (%s, %s, %s, "
            "'Lucía Ejemplo Sintética', 'CC', '1098765432', '1098765432', 'B1', DATE '2030-05-01', "
            "'ABC123', 'Renault', 'Logan', 2019, 'Gris', %s, now(), now(), now(), %s)",
            (key, account["id"], status, VERSION, appeals),
        )
        cur.execute(
            "INSERT INTO kora.driver_application_events (id, application_id, kind, actor, created_at) "
            "VALUES (gen_random_uuid(), %s, 'submitted', 'applicant', now())",
            (key,),
        )
    return key


def decide(client, headers, key, decision, reason=None):
    return client.post(f"{URL}/{key}/decision", headers=headers, json={"decision": decision, "reason": reason})


def test_lista_y_detalle_segun_el_rol(client: TestClient):
    key = new_application()
    verifier = admin_headers(client, "verificadora@piloto.test")
    operator = admin_headers(client, "operadora@piloto.test")
    auditor = admin_headers(client, "auditora@piloto.test")

    listed = client.get(URL, headers=operator).json()
    assert listed["connected"] is True
    item = next(entry for entry in listed["items"] if entry["id"] == key)
    assert item["status"] == "pending" and item["displayName"] == "Lucía Ejemplo"
    assert item["documentNumberMasked"] == "******5432"
    # La lista nunca trae los números completos.
    assert "1098765432" not in str(listed)
    assert item["vehicle"] == {
        "plate": "ABC123", "brand": "Renault", "model": "Logan", "year": 2019, "color": "Gris",
    }

    # Operación ve la lista pero no el detalle; auditoría no ve ninguna de las dos.
    assert client.get(f"{URL}/{key}", headers=operator).status_code == 403
    assert client.get(URL, headers=auditor).status_code == 403
    assert client.get(URL).status_code == 401

    detail = client.get(f"{URL}/{key}", headers=verifier)
    assert detail.status_code == 200, detail.text
    body = detail.json()
    assert body["documentNumber"] == "1098765432" and body["licenseCategory"] == "B1"
    assert body["authorizationVersion"] == VERSION
    assert [event["kind"] for event in body["events"]] == ["submitted"]
    assert body["events"][0]["actor"] == "Solicitante"

    log = client.get(f"{API}/audit-log", headers=auditor).json()
    viewed = [e for e in log if e["action"] == "driver_application.viewed" and e["resourceId"] == key]
    assert len(viewed) == 1
    # La bitácora no copia datos de la solicitud.
    assert "1098765432" not in str(viewed) and "ABC123" not in str(viewed)

    assert client.get(f"{URL}/{uuid.uuid4()}", headers=verifier).status_code == 404
    assert client.get(f"{URL}/no-es-uuid", headers=verifier).status_code == 404


def test_solo_el_rechazo_de_la_segunda_apelacion_inicia_la_espera(client: TestClient):
    from app.db import tx

    key = new_application(status="appeal_pending", appeals=1)
    verifier = admin_headers(client, "verificadora@piloto.test")
    reason = "La licencia no corresponde a la categoría exigida."
    first = decide(client, verifier, key, "reject", reason).json()
    assert first["status"] == "rejected" and first["nextApplicationAt"] is None
    with tx() as cur:
        # Fecha asignada por una versión previa del portal.
        cur.execute(
            "UPDATE kora.driver_applications SET next_application_at = now() WHERE id = %s",
            (key,),
        )
    detail = client.get(f"{URL}/{key}", headers=verifier).json()
    assert detail["nextApplicationAt"] is None
    with tx() as cur:
        cur.execute(
            "UPDATE kora.driver_applications SET status = 'appeal_pending', appeals_used = 2 "
            "WHERE id = %s", (key,),
        )
    assert decide(client, verifier, key, "reject", " ").status_code == 422
    assert decide(client, verifier, key, "corrections", reason).status_code == 409
    final = decide(client, verifier, key, "reject", reason).json()
    assert final["status"] == "rejected" and final["appealsUsed"] == 2
    assert datetime.fromisoformat(final["nextApplicationAt"]) == (
        datetime.fromisoformat(final["decidedAt"]) + timedelta(days=30)
    )
    assert decide(client, verifier, key, "reject", reason).status_code == 409
    detail = client.get(f"{URL}/{key}", headers=verifier).json()
    assert detail["nextApplicationAt"] == final["nextApplicationAt"]
    assert [e["kind"] for e in detail["events"]].count("rejected") == 2


def test_correcciones_rechazo_y_apelacion(client: TestClient):
    from app.db import tx

    key = new_application()
    verifier = admin_headers(client, "verificadora@piloto.test")
    operator = admin_headers(client, "operadora@piloto.test")

    assert decide(client, operator, key, "approve").status_code == 403
    assert decide(client, verifier, key, "aprobar").json()["code"] == "invalid_decision"
    for decision in ("corrections", "reject"):
        missing = decide(client, verifier, key, decision, "  ")
        assert missing.status_code == 422 and missing.json()["code"] == "reason_required"
    long = decide(client, verifier, key, "reject", "x" * 501)
    assert long.json()["code"] == "reason_too_long"

    asked = decide(client, verifier, key, "corrections", "La placa no coincide con el modelo indicado.")
    assert asked.status_code == 200, asked.text
    body = asked.json()
    assert body["status"] == "corrections" and body["nextApplicationAt"] is None
    assert body["decisionReason"] == "La placa no coincide con el modelo indicado."
    assert body["decidedBy"] and body["decidedAt"]
    assert [event["kind"] for event in body["events"]] == ["submitted", "corrections_requested"]
    # Mientras la persona corrige no hay nada que decidir.
    again = decide(client, verifier, key, "approve")
    assert again.status_code == 409 and again.json()["code"] == "already_reviewed"

    # La app reenvía (lo hace services/api): vuelve a pendiente.
    with tx() as cur:
        cur.execute("UPDATE kora.driver_applications SET status = 'pending' WHERE id = %s", (key,))
    rejected = decide(client, verifier, key, "reject", "La licencia no corresponde a la categoría exigida.")
    assert rejected.json()["status"] == "rejected"
    assert rejected.json()["nextApplicationAt"] is None
    with tx() as cur:
        assert cur.execute(
            "SELECT next_application_at FROM kora.driver_applications WHERE id = %s", (key,),
        ).fetchone()["next_application_at"] is None
        # La app apela (lo hace services/api).
        cur.execute(
            "UPDATE kora.driver_applications SET status = 'appeal_pending', appeals_used = 1 WHERE id = %s",
            (key,),
        )
    back = decide(client, verifier, key, "corrections", "Falta revisar el año del vehículo.")
    assert back.status_code == 409 and back.json()["code"] == "appeal_needs_decision"
    approved = decide(client, verifier, key, "approve")
    assert approved.status_code == 200
    final = approved.json()
    assert final["status"] == "approved" and final["decisionReason"] is None
    assert final["nextApplicationAt"] is None and final["appealsUsed"] == 1
    assert [event["kind"] for event in final["events"]][-1] == "approved"

    # Aprobar no cambia la cuenta: sigue siendo solo pasajera.
    with tx() as cur:
        roles = cur.execute(
            "SELECT array_agg(role::text) AS r FROM kora.account_roles WHERE account_id = %s",
            (final["accountId"],),
        ).fetchone()["r"]
    assert roles == ["passenger"]

    auditor = admin_headers(client, "auditora@piloto.test")
    actions = [
        e["action"] for e in client.get(f"{API}/audit-log", headers=auditor).json() if e["resourceId"] == key
    ]
    assert sorted(actions) == sorted([
        "driver_application.corrections_requested",
        "driver_application.rejected",
        "driver_application.approved",
    ])


def test_permisos_del_rol_del_portal_sobre_las_solicitudes(client: TestClient):
    """Con kora_portal_app: decide, pero no altera lo enviado, ni crea, ni borra."""
    from app.config import settings

    key = new_application()
    grants = (settings.sql_dir / "permisos" / "kora_portal_app.sql").read_text(encoding="utf-8")
    lectura = (settings.sql_dir / "permisos" / "kora_lectura.sql").read_text(encoding="utf-8")
    with psycopg.connect(settings.database_url, autocommit=True) as conn:
        if conn.execute("SELECT 1 FROM pg_roles WHERE rolname = 'kora_portal_app'").fetchone() is None:
            conn.execute("CREATE ROLE kora_portal_app NOLOGIN")
        conn.execute(lectura)
        conn.execute(grants)
        conn.execute("SET ROLE kora_portal_app")
        conn.execute(
            "UPDATE kora.driver_applications SET status = 'corrections', decided_at = now(), "
            "decided_by = 'x', decision_reason = 'motivo de prueba', updated_at = now() WHERE id = %s",
            (key,),
        )
        conn.execute(
            "INSERT INTO kora.driver_application_events (id, application_id, kind, actor, created_at) "
            "VALUES (gen_random_uuid(), %s, 'corrections_requested', 'x', now())",
            (key,),
        )
        for forbidden in (
            "UPDATE kora.driver_applications SET document_number = '1'",
            "UPDATE kora.driver_applications SET vehicle_plate = 'XXX000'",
            "UPDATE kora.driver_applications SET appeals_used = 0",
            "DELETE FROM kora.driver_applications",
            "DELETE FROM kora.driver_application_events",
            "UPDATE kora.driver_application_events SET note = 'x'",
            "SELECT 1 FROM kora.driver_authorization_versions",
            "INSERT INTO kora.account_roles VALUES (gen_random_uuid(), 'driver')",
        ):
            with pytest.raises(psycopg.errors.InsufficientPrivilege):
                conn.execute(forbidden)
        conn.execute("RESET ROLE")
