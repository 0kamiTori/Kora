# Solicitud de conductora

03/12/2026 · CON01. Una cuenta con sesión iniciada puede enviar desde la app una solicitud de conductora con datos escritos; verificación la decide en el portal. Contenido de autorización y diez puntos aprobados expresamente por Julian el 04/12/2026: [AUTORIZACION_CONDUCTORA_BORRADOR.md](AUTORIZACION_CONDUCTORA_BORRADOR.md). Hasta publicarla, el envío permanece cerrado en todos los entornos.

## Recorrido

1. La app consulta GET /api/v2/driver-application: disponibilidad, texto de autorización, estado de la revisión y última solicitud.
2. Con la casilla de autorización marcada envía PUT /api/v2/driver-application. Queda «pendiente».
3. En el portal, «Solicitudes de conductora» lista las solicitudes con el documento enmascarado. Verificación o administración general abre el detalle (queda en la bitácora) y aprueba, pide correcciones o rechaza con motivo.
4. La app muestra la decisión y su motivo. Con correcciones, la solicitante reenvía la misma solicitud. Tras un rechazo puede apelar mediante POST /api/v2/driver-application/appeal. Solo el rechazo de la segunda apelación inicia el plazo de 30 días para una nueva solicitud.

## Apelaciones y rechazo definitivo · 17/12/2026

| Decisión o acción | Estado | Apelaciones usadas | Siguiente acción |
|---|---|---|---|
| Rechazo inicial | rejected | 0 | Presentar la primera apelación |
| Primera apelación enviada | appeal_pending | 1 | Esperar decisión |
| Primera apelación rechazada | rejected | 1 | Presentar la segunda apelación |
| Segunda apelación enviada | appeal_pending | 2 | Esperar decisión |
| Segunda apelación rechazada | rejected | 2 | Esperar 30 días desde esta decisión |
| Aprobación en cualquier revisión pendiente | approved | Las ya usadas | Se cierra la revisión escrita |

Cada apelación requiere un motivo de 20 a 500 caracteres. La API bloquea la fila durante la transición y registra un evento por apelación admitida. Mientras esté pendiente, otro envío se rechaza con 409. Cada rechazo administrativo requiere un motivo. Una decisión repetida sobre una revisión ya resuelta devuelve 409.

Solo el rechazo definitivo genera `next_application_at` en la API móvil y `nextApplicationAt` en el portal. La fecha equivale al instante de la última decisión más 720 horas. Las fechas antiguas de rechazos apelables se ignoran y se limpian al apelar. La app muestra la hora de Colombia y consulta `can_submit` al actualizar el estado. El servidor vuelve a validar la fecha y la autorización al recibir el PUT. La nueva solicitud obtiene otro identificador, conserva la cuenta y empieza con cero apelaciones utilizadas.

Para desplegar, actualizar ambas API y los clientes. No se modifica el esquema 0005 ni se requiere una actualización masiva de registros. Verificar el ciclo con una sesión autorizada y la misma cuenta en teléfono y portal antes de cerrar la entrega.

## Reglas

- Estados: pending, corrections, rejected, appeal_pending, approved. Solo el portal decide; la API de la app no puede aprobar, rechazar ni reiniciar apelaciones.
- Una cuenta tiene como máximo una solicitud que no esté rechazada.
- Una apelación se aprueba o se rechaza; no vuelve a correcciones.
- Aprobar no cambia los roles de la cuenta ni habilita viajes.
- Datos: nombre legal, tipo (CC, CE, PPT) y número de documento, número, categoría (B1 a C3) y vencimiento de licencia, placa (ABC123), marca, línea, año (desde 1990) y color. Sin fotos, biometría ni ubicación.
- Límite por proceso: 10 envíos por minuto por cuenta.

## Base de datos y permisos

Migración 0005 de services/api: kora.driver_authorization_versions, kora.driver_applications y kora.driver_application_events.

| Rol | Permisos |
|---|---|
| kora_api_app | Lee la autorización; crea y corrige solicitudes; añade eventos. No borra. |
| kora_portal_app | Lee solicitudes y eventos; actualiza solo las columnas de la decisión; añade eventos. No crea ni borra solicitudes, no cambia lo enviado ni lee la tabla de autorizaciones. |

El portal añade db/005_solicitudes_conductora.sql (acciones nuevas de la bitácora).

## Despliegue

1. Migración 0005 en Neon y permisos/kora_api_app.sql (services/api).
2. `init-db` del portal para aplicar 005, y db/permisos/kora_portal_app.sql (services/admin-api).
3. Desplegar ambas API, el portal y compilar la APK.
4. Aprobación de Julian recibida el 04/12/2026. Ampliar la política con los datos de solicitud, publicar el texto aprobado en la tabla propia con huella coincidente y configurar DRIVER_AUTHORIZATION_VERSION en Render. No modificar account-consent-v1. La política quedó ampliada el 04/12/2026 (v1.1). Para publicar, con la credencial de migración y el texto aprobado en un archivo UTF-8: `python -m kora_api.driver_authorization publish --version driver-authorization-v1 --sha256 <approved_text_sha256 de AUTORIZACION_CONDUCTORA_APROBACION.json> < texto.txt`. El comando rechaza un texto cuya huella no coincida.
5. Publicada en Neon el 04/12/2026 con aprobación de John: una fila driver-authorization-v1, 2341 caracteres, huella 4273957f791f609c12c7c4e37ac4b1afd8c6c24a54499d8aa8449f46711908d2, igual a la aprobada. Comprobado por consulta: la API puede leerla y no escribirla; 0 solicitudes y cuentas sin cambios. Falta configurar DRIVER_AUTHORIZATION_VERSION=driver-authorization-v1 en Render; hasta entonces el envío sigue cerrado. Sin probar aún en teléfono ni con una sesión real.

## Fuera de alcance

Fotografías de documentos, biometría, verificación contra RUNT u otra fuente, unicidad de placa o documento entre cuentas, retiro de la solicitud desde la app, notificaciones y viajes.


## Aclaración definitiva del 04 de diciembre CON01 R1

Julian confirma B1, B2, B3, C1, C2 y C3, rechazo de licencias vencidas y únicamente automóviles modelo **1990 en adelante**. La corrección final deja sin efecto las interpretaciones anteriores sobre un año de experiencia de la conductora o un año mínimo de antigüedad del automóvil. No se exige ninguno de esos requisitos y no se recogen fechas de experiencia o primera matrícula.

El código existente ya usa 1990 como año modelo mínimo tanto en la API como en Flutter. Se conserva su validación estructural superior (año actual más uno); no se añade la restricción año actual menos uno. El cambio experimental de antigüedad se retiró antes de publicarse. No hay cambios de código de producto, campos, contratos, migraciones o datos remotos por esta aclaración; se añade una prueba del límite 1989/1990 y de que admite el modelo del año actual.

Revisores confirmados: Julian o John mediante verificacion@kora.internal, con números completos de documento y licencia. Conservación propuesta aceptada; su ejecución no se implementa por este ajuste. La autorización separada fue aprobada posteriormente por Julian; publicación y configuración técnicas pendientes. Evidencia: CONDUCTORA_DECISIONES_2026-12-04.json. Aprobar una solicitud no habilita viajes.


## Aprobación final del responsable CON01 R2

Julian aprobó expresamente el texto y los diez puntos el 04/12/2026. Evidencia: AUTORIZACION_CONDUCTORA_APROBACION.json. No se requiere repetir su aprobación para las acciones ya autorizadas. Esta actualización documental no aplica la migración 0005, no publica en Neon, no cambia Render ni distribuye APK. Antes de recopilar solicitudes, ampliar la política, comprobar permisos y publicación del texto exacto, y verificar los criterios técnicos. La regla confirmada de 30 días desde rechazo definitivo debe contrastarse con las transiciones efectivas; no se da por validada toda la función por registrar la aprobación.
