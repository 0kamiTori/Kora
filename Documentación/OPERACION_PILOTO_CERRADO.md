# Operación del registro del piloto cerrado de Köra

02/12/2026 · DOC26. Guía de cuatro bloques técnicos en Render, Vercel y Android. Describe acciones por ejecutar o verificar; no acredita que se hayan realizado en esta tarea. La documentación previa informa despliegues y permisos existentes; contrastarlos con el servicio desplegado antes de operar. Ninguna credencial o lista real de invitadas debe añadirse al repositorio.

## Estado y alcance

El registro v2 es la única fuente de cuentas, en kora.accounts. REM01 ya implementa pilot, invitaciones por huella HMAC y rechazo genérico de no invitadas. La política y account-consent-v1 figuran registrados en la documentación del 02/12; el alta permanecía en disabled al corte de esa evidencia. La confirmación del responsable se solicita por separado en CONFIRMACION_RESPONSABLE_PILOTO.md: aporta respaldo escrito y no crea una condición nueva de software.

La configuración descrita admite solo datos de cuenta del piloto por invitación. No implica sesión móvil, aprobación de conductoras, documentos, biometría o viajes. No se despliega ni se abre el registro por guardar esta guía en GitHub.

## 1 Render API compartida y preparación de invitaciones

Servicio de services/api. La dirección registrada en el repositorio es https://kora-api-vpvv.onrender.com; confirmar que continúa siendo la API correcta. Mantener la apertura controlada en disabled mientras se valida la configuración y se prepara la lista.

| Variable | Valor o criterio |
|---|---|
| APP_ENV | pilot |
| REGISTRATION_MODE | disabled durante preparación; pilot al ejecutar la apertura deliberada |
| REGISTRATION_CONSENT_VERSION | account-consent-v1; comprobar que existe aprobada y coincide con su huella |
| REGISTRATION_HMAC_KEY | Secreto de al menos 32 bytes, configurado en Render y en el operador que carga invitaciones; nunca en Git, APK o esta guía |
| DATABASE_URL | Conexión TLS de Neon con kora_api_app, no el propietario |
| ALLOWED_HOSTS | Host concreto del servicio y los hosts internos que realmente necesite; comprobar salud después de cambiarlo |

No hace falta instalar la credencial propietaria como variable del servidor de registro. El operador usa su credencial de migración de forma separada para cargar invitaciones. Confirmar revisión 0003_pilot_invitations y privilegios sin modificar los permisos de consentimiento de 0002.

Con las variables locales de operación configuradas de forma privada, desde services/api:

```powershell
rtk proxy uv run --frozen python -m kora_api.invitations add --days 14
```

El comando lee un correo por línea desde entrada estándar. Suministrar la lista mediante una herramienta privada que preserve UTF-8 y cierre la entrada al terminar; no pegarla en comandos compartidos o logs. No enviar mensajes de invitación automáticamente. Usar la misma clave HMAC que el despliegue: rotarla invalida invitaciones pendientes. No reabrir invitaciones ya consumidas ni eliminar recibos para reutilizar claves.

Comprobar salud, estado de la política, versión/texto exactos y presencia de invitaciones vigentes con consultas limitadas. La huella documentada de account-consent-v1 es 6b5e4240586d9a18e768910399dcf70fd01c056e91629fec71df4d30e99da427; compararla con el servidor, no solo con un documento local. Una discrepancia no se arregla sobrescribiendo una versión aprobada.

El límite de intentos actual es por proceso y no acredita protección distribuida. Comprobar el comportamiento del proxy y limitar el volumen del ensayo sin afirmar que el piloto soporta carga pública. En fallo de la apertura, volver a disabled y conservar cuentas, invitaciones y autorizaciones para diagnosticar; no ejecutar downgrade, limpieza o pruebas destructivas en Neon.

## 2 Render API del portal

Servicio de services/admin-api, dirección registrada https://kora-api-lp9p.onrender.com. Comprobar DATABASE_URL con kora_portal_app y las concesiones aplicadas. Mantener APP_ENV fuera de test, BIOMETRIC_MODE=pending y COOKIE_SECURE=true al servir HTTPS. Las rutas provisionales /api/v1/mobile no deben montarse fuera de test.

Confirmar que el servicio lee kora.accounts de la misma base que la API v2. No crear cuentas en public.accounts ni duplicar contraseñas para conseguir que aparezcan en el portal. Probar inicio, renovación y cierre de sesión administrativos y lectura de cuentas por roles, con la enmascaración u omisión de contactos prevista.

Criterio: ninguna API ejecuta con el propietario; el portal conserva lectura de cuentas de aplicación sin acceso a credenciales o invitaciones. Registrar resultados saneados, sin contraseñas ni contactos completos.

## 3 Vercel portal administrativo

Confirmar raíz del proyecto apps/admin-web, despliegue del commit revisado y configuración del entorno objetivo. El archivo vercel.json ya reenvía /api al servicio del portal en Render; revisar el destino antes de desplegar.

- VITE_USE_MOCKS=false para el ensayo real.
- VITE_API_BASE_URL=/api/v1, para usar el reenvío del mismo origen y su cookie.
- VITE_WS_URL=wss://kora-api-lp9p.onrender.com/ws/admin si ese sigue siendo el servicio correcto.
- Reconstruir y desplegar tras cambiar variables VITE_*: quedan incorporadas al paquete del frontend. No poner secretos, conexiones PostgreSQL o credenciales de administración en variables VITE_*.

Probar acceso, renovación de sesión, recarga de una ruta interna, listado de cuentas y roles. Verificar el origen real en CORS cuando corresponda; no habilitar comodines con credenciales. Un WebSocket conectado no acredita atención de alertas ni sincronización persistida.

## 4 Android APK y prueba del recorrido real

Desde apps/mobile, con Flutter y Android SDK configurados:

```powershell
rtk proxy flutter build apk --debug --dart-define=KORA_API_BASE_URL=https://kora-api-vpvv.onrender.com/api/v2 --dart-define=KORA_SYNTHETIC_INTEGRATION=false
```

La dirección debe ser HTTPS y terminar en /api/v2. No incluir claves HMAC o PostgreSQL. Registrar commit, SHA256 y firma de la APK. Si cambia la firma debug, informar antes de desinstalar: se pierden preferencias y envíos pendientes en memoria, no las cuentas del servidor. No se instala ni desinstala nada por este documento.

En el Redmi Android 16, usar un ensayo autorizado y datos ficticios aptos para el modo pilot: este modo rechaza .invalid, .test y localhost. Utilizar un buzón de prueba controlado y autorizado por el equipo, sin inventar direcciones que pertenezcan a terceros. La cuenta y su eliminación de ensayo deben planificarse en la base compartida; no se ejecuta aquí esa escritura.

Comprobar texto y versión de consentimiento; casilla desmarcada; alta solo para invitación vigente; contacto ocupado o no invitado con «Este correo o número no está disponible»; reintento con igual clave/cuerpo sin duplicado; cuenta visible en el portal según rol. No probar desconexión remota cortando el USB: contra Render el teléfono utiliza Internet, no adb reverse.

Anotar por separado el resultado de cada comprobación. Probar atención y supresión manual con el operador y su credencial administrativa; no distribuirla a la APK ni añadir DELETE al rol de registro. La ejecución debe respetar la conservación mínima de prueba de autorización: el borrado en cascada actual de una cuenta no demuestra por sí solo el cumplimiento del plazo de 2 años.

## Evidencias que deben adjuntarse

Fecha, commit desplegado de cada servicio, variables verificadas sin valores secretos, resultado HTTP/Android/portal, coincidencia de versión y huella, control de invitaciones, conteos de cuenta antes/después y prueba de atención/supresión. Mantener respaldo documental del responsable separado del consentimiento individual de participantes. No dar por cerrado RF01 o una fase por el despliegue o por un único 201.
