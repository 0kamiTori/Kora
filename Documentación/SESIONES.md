# Inicio de sesión de la app

03/12/2026 · SES01. Las cuentas creadas por el registro v2 pueden ingresar desde la app. Contrato: [Contratos/sessions-v2.openapi.json](Contratos/sessions-v2.openapi.json). Código: services/api/src/kora_api/sessions.py y apps/mobile/lib/features/session.

## Qué hace

| Ruta | Uso |
|---|---|
| POST /api/v2/sessions | Correo y contraseña. Responde 201 con el token, su vencimiento y los datos básicos de la cuenta. |
| GET /api/v2/sessions/current | Con `Authorization: Bearer`. Confirma que la sesión sigue vigente. |
| DELETE /api/v2/sessions/current | Cierra la sesión. Responde 204. |

- El token es aleatorio y opaco. La tabla kora.account_sessions (migración 0004) guarda solo su SHA-256, la cuenta, la creación, el vencimiento y el cierre.
- La sesión dura 30 días y no se renueva sola. Cada ingreso crea una sesión propia; cerrar una no cierra las demás.
- Correo desconocido y contraseña incorrecta reciben la misma respuesta, «Correo o contraseña incorrectos», y el mismo trabajo de Argon2id.
- Límite por proceso: 10 intentos por minuto por origen y 10 por correo. Igual que en el registro, no es una protección distribuida.
- La respuesta trae identificador, nombre, roles e intención; no trae correo, teléfono, fecha de nacimiento ni contraseña.
- El rol kora_api_app recibe SELECT, INSERT y UPDATE sobre kora.account_sessions, sin DELETE. Borrar una cuenta borra sus sesiones en cascada.

## En la app

Perfil muestra «Ingresar» y «Crear mi cuenta» sin sesión; con sesión saluda por el nombre y ofrece «Cerrar sesión». El token se guarda en el almacenamiento cifrado del teléfono (flutter_secure_storage), nunca la contraseña. Al abrir la app se confirma el token con el servicio: si lo rechaza se olvida; si no hay conexión se conserva y se ofrece reintentar. Cerrar sesión siempre deja el teléfono sin sesión aunque no haya red.

## Lo que no incluye

Recuperación o cambio de contraseña, verificación del correo, cierre de todas las sesiones, solicitud de conductora, viajes, biometría y ubicación. Ingresar no otorga ninguna habilitación. El texto de consentimiento y la política v1 no cambian: la sesión usa los datos de cuenta ya autorizados.

## Despliegue

1. Aplicar la migración 0004 en Neon con la credencial de migración (`python -m kora_api.migrate upgrade`) y volver a ejecutar permisos/kora_api_app.sql.
2. Desplegar services/api. Hasta aplicar el paso 1, /health/ready responde no listo porque exige la revisión exacta.
3. Compilar la APK como indica OPERACION_PILOTO_CERRADO.md.
