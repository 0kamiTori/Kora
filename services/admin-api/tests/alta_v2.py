"""Crea cuentas sintéticas con el alta v2 real de services/api.

No se importa desde las pruebas del portal: se ejecuta con el intérprete de
services/api (`uv run --frozen --project services/api python alta_v2.py`), para
que el esquema `kora` y las cuentas salgan del código de la API compartida y no
de una copia escrita a mano.

Entrada (stdin, JSON): lista de {"key": uuid, "body": cuerpo del alta v2 sin
"consent"}. Salida (stdout, JSON): lista de {"status", "id", "replayed"}.

Solo acepta una base local desechable `kora_test_*` con APP_ENV=test. No lee
ningún .env: toda la configuración llega por variables de entorno.
"""
import hashlib
import json
import os
import secrets
import sys
import tempfile
from datetime import datetime, timedelta, timezone

import sqlalchemy as sa
from alembic import command
from fastapi.testclient import TestClient
from pydantic import SecretStr
from sqlalchemy.engine import make_url

from kora_api.config import Settings
from kora_api.database import make_engine, postgres_url
from kora_api.main import create_app
from kora_api.migrate import migration_config
from kora_api.models import ConsentVersion

CONSENT = "test-web01-account-v1"
TEXT = (
    "PRUEBA SINTÉTICA DE KÖRA. Acepto crear una cuenta ficticia para comprobar que el "
    "portal la muestra. No usar datos personales reales."
)


def main() -> int:
    raw = os.environ.get("KORA_TEST_DATABASE_URL", "")
    url = make_url(raw) if raw else None
    if (
        url is None
        or url.host not in {"127.0.0.1", "localhost"}
        or not (url.database or "").startswith("kora_test_")
        or os.environ.get("APP_ENV") != "test"
    ):
        print("Se exige APP_ENV=test y una base local desechable kora_test_*.", file=sys.stderr)
        return 2

    # Esquema: las migraciones reales, y comprobación de que no hay deriva.
    # Alembic escribe avisos en la salida estándar; aquí se reserva para el resultado.
    os.environ["MIGRATION_DATABASE_URL"] = raw
    config = migration_config()
    config.stdout = sys.stderr
    command.upgrade(config, "head")
    command.check(config)

    # El catálogo de consentimiento solo lo escribe quien migra, nunca la API.
    engine = make_engine(postgres_url(SecretStr(raw)))
    try:
        with engine.begin() as connection:
            exists = connection.scalar(
                sa.select(ConsentVersion.version).where(ConsentVersion.version == CONSENT)
            )
            if exists is None:
                connection.execute(
                    sa.insert(ConsentVersion).values(
                        version=CONSENT,
                        body=TEXT,
                        content_sha256=hashlib.sha256(TEXT.encode()).digest(),
                        state="approved",
                        approved_at=datetime.now(timezone.utc) - timedelta(minutes=1),
                    )
                )
    finally:
        engine.dispose()

    settings = Settings(
        _env_file=None,
        app_env="test",
        database_url=raw,
        registration_mode="synthetic_test",
        registration_consent_version=CONSENT,
        registration_hmac_key=secrets.token_urlsafe(48),
        incident_directory=tempfile.mkdtemp(prefix="kora-web01-"),
    )
    results = []
    with TestClient(create_app(settings), raise_server_exceptions=False) as client:
        policy = client.get("/api/v2/registration-policy").json()
        if not policy["registration_enabled"]:
            print("El alta sintética no quedó habilitada.", file=sys.stderr)
            return 3
        for item in json.load(sys.stdin):
            body = {**item["body"], "consent": {"accepted": True, "version": CONSENT}}
            response = client.post(
                "/api/v2/accounts", json=body, headers={"Idempotency-Key": item["key"]}
            )
            data = response.json()
            results.append(
                {
                    "status": response.status_code,
                    "id": data.get("id"),
                    "replayed": response.headers.get("Idempotency-Replayed"),
                }
            )
    json.dump(results, sys.stdout)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
