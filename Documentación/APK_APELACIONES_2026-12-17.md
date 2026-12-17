# APK de pruebas de apelaciones · 17/12/2026

## Preparación

Fuente: rama `codex/apelaciones-rechazo-definitivo`, con DT02 (`f70e097`) y formato Dart (`0cb0531`), base de sesión `57248ed`. Versión Android prevista: 0.3.1-integration, código 4. Identificador: `dev.kora.kora_mobile.integration`; nombre visible Köra pruebas. Conserva Flutter 3.50.1 y sus dependencias fijadas.

El workflow Android ejecuta formato, análisis, pruebas Flutter y dos compilaciones debug:

| Artefacto | API | Uso |
|---|---|---|
| kora-android-integration-debug | http://127.0.0.1:8000/api/v2 | Integración sintética local y USB, como antes |
| kora-android-pilot-debug | https://kora-api-vpvv.onrender.com/api/v2 | APK solicitada para el teléfono; modo sintético desactivado |

Esta preparación no contiene una prueba física ni acredita despliegue de DT02. No se incluyen credenciales de base, secretos o datos de cuentas en la entrega. El equipo local tiene Flutter/Dart, pero carece de cmdline-tools y SDK Android de compilación; se usa GitHub Actions en lugar de instalar herramientas globales.

## Instalación y recorrido a comprobar

1. Copiar la APK de esta entrega al teléfono y abrirla. Si Android permite actualizar, conservará el almacenamiento de la app.
2. Si indica conflicto de firma, conservar cualquier dato o envío pendiente necesario antes de decidir desinstalar la versión anterior. Desinstalar borra sesión/preferencias locales y el envío en memoria; no borra la cuenta del servidor. No se desinstala nada desde Codex.
3. Ingresar con una cuenta autorizada y abrir la solicitud de conductora. Actualizar el estado tras cada decisión tomada por el administrador en el portal.
4. Rechazo inicial: primera apelación con motivo. Mientras esté pendiente no debe aceptar otra. Primer rechazo de apelación: segunda apelación con motivo.
5. Rechazo de la segunda apelación: debe indicar rechazo definitivo y fecha de nueva solicitud a 30 días. El backend decide la habilitación. No cambiar el reloj del teléfono para intentar autorizarla ni alterar fechas en Neon.

Antes de la prueba completa, ambas API y el portal deben contener DT02 y la configuración/permisos de solicitudes. Una APK por sí sola no corrige la regla en el servidor. No se activa registro público ni se cambia el consentimiento aprobado para distribuirla.

## Evidencia de compilación y descarga

Pendiente de completar con el run aprobado, commit, artefacto, SHA256, certificado y carpeta de Descargas después de verificarlos. Las consultas públicas de salud respondieron en ambas API, pero no prueban revisión de código, permisos o flujo de apelaciones desplegado.
