# Arquitectura y módulos de Köra

Corte de arquitectura 2026-12-14, America/Bogota; sincronización actualizada el 16/12. Base local sincronizada con `origin/main` en `a21b6231c7d576db96d7e16c9126a4851e847de3`: los tres commits ya se incorporaron por pull --ff-only sin conflictos. Las rutas descritas están disponibles en esta base. Leer `02_estado_git_y_deuda_tecnica.md` antes de ejecutar comandos.

## Mapa mínimo

| Directorio | Responsabilidad y stack detectado | Lectura por tarea |
|---|---|---|
| `services/api` | kora-api 0.2.0; Python >=3.12,<3.13, FastAPI 0.165.0, SQLAlchemy 2.1.9, Psycopg 3.3.9, Alembic 1.20.1, Argon2id; `pyproject.toml`, `uv.lock` | `src/kora_api/main.py`, `config.py`, `models.py`; lógica por dominio |
| `services/admin-api` | API del portal; FastAPI 0.115.6, Psycopg 3.2.3/pool, PyJWT 2.10.1; `requirements.txt`; CI Python 3.12 | `app/main.py`, `security.py`, `routers/admin.py`, `db/` |
| `apps/mobile` | Flutter 3.50.1/Dart >=3.14; Riverpod 3.5.0, GoRouter 18.1.4, Dio 5.11.1, secure storage 11.2.0 | `lib/core/`, `features/session`, `features/driver`, `features/onboarding`; `pubspec.lock` |
| `apps/admin-web` | React 18.3.1, TypeScript 5.6.3, Vite 5.4.11, React Query 5.59.0; Node >=20.19, CI Node 22 | `src/features/`, `shared/api/`, `app/providers/`; `package-lock.json` |
| `Documentación` | Visión, contratos, aprobaciones, planes, evidencias y Word de revisión | Abrir solo el dominio pertinente; Historial es antecedente |
| `docs/rag` | Índice de recuperación y continuidad solicitado el 14/12 | No sustituye contratos ni autorizaciones; excepción documental validada desde el 16/12 |

Las dos API conviven sobre PostgreSQL/PostGIS. No son una única aplicación FastAPI: tienen paquetes, dependencias y credenciales propios. No mezclar sus entornos Python. El portal lee las cuentas de `kora.accounts`; la convergencia de servicios sigue siendo una decisión arquitectónica pendiente, no una migración ya efectuada.

## Datos e identidad

`services/api/src/kora_api/models.py` contiene 11 tablas del esquema `kora`: accounts, account_credentials, account_roles, consent_versions, account_consents, registration_receipts, registration_invitations, account_sessions, driver_authorization_versions, driver_applications y driver_application_events.

Migraciones: 0001 base, 0002 trigger de consentimiento, 0003 invitaciones, 0004 sesiones y 0005 solicitudes de conductora. No inferir que están aplicadas en un servicio por existir en Git. Las entidades del portal —admin_users, permisos, viajes, posiciones, alertas, auditoría, solicitudes de privacidad— están en `services/admin-api/db/` y el esquema public. `public.accounts` pertenece al doble de prueba legado y no es la identidad de producción de Android.

No duplicar cuentas, viajes o claves entre clientes. Driver applications y su historial referencian una cuenta existente. Aprobar administrativamente una solicitud no concede por sí mismo un viaje ni una verificación biométrica.

## Flujos y rutas verificadas en código

| Servicio | Ruta | Función |
|---|---|---|
| kora-api | GET `/health/live`, GET `/health/ready` | Vida y preparación de base/revisión |
| kora-api | GET `/api/v2/registration-policy` | Disponibilidad y consentimiento versionado |
| kora-api | POST `/api/v2/accounts` | Alta transaccional, `Idempotency-Key`, validación e invitación en piloto |
| kora-api | POST `/api/v2/sessions` | Ingreso con correo/contraseña; token opaco |
| kora-api | GET/DELETE `/api/v2/sessions/current` | Comprobar/revocar sesión Bearer |
| kora-api | GET/PUT `/api/v2/driver-application` | Consultar/enviar o corregir solicitud autenticada |
| kora-api | POST `/api/v2/driver-application/appeal` | Apelar con motivo y control de intentos |
| admin-api | GET `/api/v1/app-accounts` | Cuentas de la app, enmascaración y permisos |
| admin-api | GET `/api/v1/driver-applications`, GET `/{id}`, POST `/{id}/decision` sobre ese recurso | Lista, detalle auditado y decisión administrativa |
| admin-api | `/ws/admin` | Eventos del portal; historial actual en memoria |

Contratos: `Documentación/Contratos/registration-v2.openapi.json`, `sessions-v2.openapi.json`, diseño v1 `openapi.json` y `events.schema.json`. Las rutas de conductora se documentan en `Documentación/SOLICITUD_CONDUCTORA.md`; no asumir que todo el portal implementa esos contratos comunes.

Alta: política → aceptación expresa → validación en API → transacción cuenta/credencial/rol/consentimiento/recibo. Argon2id protege la contraseña; la idempotencia permite recuperar el mismo 201 sin duplicado. En piloto, la invitación es una huella HMAC del correo, con vigencia y consumo transaccional; no demuestra titularidad del buzón. Una no invitada recibe CONTACT_NOT_AVAILABLE.

Sesión: token aleatorio; la base guarda su SHA256 y expiración/revocación; Android usa almacenamiento protegido, no guarda contraseña. Recuperación/cambio de contraseña, verificación del buzón y cierre global de sesiones no están implementados según `Documentación/SESIONES.md`.

Conductora: autorización separada, datos escritos, revisión por Julian o John. Categorías B1/B2/B3/C1/C2/C3; licencia vigente; automóvil desde 1990. Sin mínimo de experiencia o de un año de antigüedad. DT02 corregida localmente el 17/12. Solo el rechazo de la segunda apelación inicia los 30 días de espera. Ver [solicitud de conductora](../../Documentación/SOLICITUD_CONDUCTORA.md). Sin fotografías, GPS ni biometría en este avance.

## Configuración y límites

`disabled`, `synthetic_test` y `pilot` son modos distintos de registro. synthetic_test exige entorno test, base local kora_test_*, consentimiento test-* y correos .invalid. Pilot exige sus guardas propias, TLS, versión real, HMAC e invitación. No relajar un modo para simular otro.

`account-consent-v1` no es `driver-authorization-v1`. Aprobaciones y huellas viven en `Documentación/CONSENTIMIENTO_APROBACION.json` y `AUTORIZACION_CONDUCTORA_APROBACION.json`. El remoto documenta publicada la autorización de conductora el 04/12, pero pendiente `DRIVER_AUTHORIZATION_VERSION` en Render y prueba física; es evidencia histórica, no inspección del servicio en vivo el 14/12.

Render aloja las API y Vercel el portal según documentación. Neon usa base compartida de desarrollo para el piloto, decisión documentada: no existe aislamiento de piloto acreditado. No leer ni copiar valores de .env al contexto. Preservar 0002: catálogo sin escritura desde runtime, trigger SECURITY DEFINER con search_path fijo y EXECUTE explícito.

Biometría: `services/admin-api/app/biometrics.py` devuelve pendiente sin motor; simulación solo en test. Viajes Android: `features/shell/trips_page.dart` es un marcador sin integración. `/api/v1/mobile` de admin-api se monta únicamente en test; no conectar Flutter a esas rutas para aparentar funciones terminadas.
