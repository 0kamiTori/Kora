# Autorización para la solicitud de conductora

Actualizado 04/12/2026 · CON01-R1. **Contenido aprobado expresamente por Julian el 04/12/2026 junto con los diez puntos.** Evidencia, revisión de origen y huella en AUTORIZACION_CONDUCTORA_APROBACION.json. Versión prevista para publicación: driver-authorization-v1. Publicación técnica y configuración pendientes; el nombre histórico del archivo se conserva por compatibilidad. Mientras no haya una versión aprobada y configurada, la app no permite enviar solicitudes. Es una autorización distinta del consentimiento de cuenta account-consent-v1, que no cambia.

## Diez puntos confirmados por el responsable

1. **Datos nuevos.** Que la app pida, solo en texto y solo a quien solicite ser conductora: nombre legal, tipo y número de documento de identidad; número, categoría y fecha de vencimiento de la licencia; placa, marca, línea o modelo, año y color del automóvil. Sin fotos, sin biometría, sin ubicación.
2. **Finalidad.** Que se usan únicamente para que administración decida si habilita el perfil de conductora en el piloto académico.
3. **Autorización separada.** Que exista este texto propio, aceptado al enviar la solicitud, y aprobar su redacción final.
4. **Quién los ve.** Que las solicitudes las revise el usuario verificacion@kora.internal del portal. Confirmado el 04/12: lo usarán Julian o John y podrán ver completos los números de documento y licencia. No implica que existan cuentas individuales para cada persona. Hoy la lista del portal muestra el documento enmascarado y el detalle muestra los números completos solo a verificación y administración general, con registro en la bitácora.
5. **Conservación.** Cuánto tiempo se guardan los datos de una solicitud rechazada o retirada. Julian acepta el 04/12 la propuesta de eliminarlos con la cuenta o a solicitud, en máximo 30 días. La ejecución y el procedimiento técnico siguen pendientes.
6. **Reglas de revisión.** Aprobar, pedir correcciones o rechazar con motivo; máximo 2 apelaciones; 30 días de espera para una solicitud nueva tras un rechazo definitivo.
7. **Requisitos mínimos.** Confirmado el 04/12: categorías B1, B2, B3, C1, C2 y C3; automóviles modelo 1990 en adelante; rechazo de licencias vencidas. La última corrección elimina tanto la experiencia mínima de la conductora como el año mínimo de antigüedad del vehículo; no se exige ninguno de esos dos requisitos.
8. **Proveedores y canales.** Misma base Neon (Ohio) y misma API en Render (Oregón); su correo y teléfono publicados como canal de consultas y eliminación.
9. **Alcance.** Aprobar una solicitud no habilita viajes ni cambia el rol de la cuenta.
10. **Cambios en su servicio.** Migración 0005 en la base compartida y rutas nuevas en services/api.

## Texto aprobado para lectura antes de enviar

Quiero solicitar mi habilitación como conductora en el piloto académico cerrado de Köra. Esta autorización cubre únicamente los datos de mi solicitud y se suma a la que di al crear mi cuenta.

Autorizo a Julian Hernando Perez Villamizar, como responsable declarado del tratamiento para este proyecto, a recolectar, almacenar, consultar y utilizar mi nombre legal, el tipo y número de mi documento de identidad, el número, la categoría y la fecha de vencimiento de mi licencia de conducción, y la placa, marca, línea o modelo, año y color de mi automóvil, exclusivamente para revisar mi solicitud, comunicarme la decisión y su motivo, y atender mis apelaciones.

Mi solicitud será revisada por Julian Hernando Perez Villamizar o John Ortiz como personal de verificación del proyecto mediante el portal de administración; podrán consultar completos los números de mi documento y licencia para esa finalidad. Cada consulta del detalle de mi solicitud queda registrada. Estos datos no se publicarán ni se usarán para publicidad, y los resultados académicos que se divulguen estarán agregados o anonimizados.

Los datos se almacenan en PostgreSQL administrado por Neon, en la región us-east-2 de AWS (Ohio, Estados Unidos), y se accede a ellos mediante la API de Köra, alojada en Render en la región de Oregón, Estados Unidos. Autorizo que se almacenen y procesen en esos servidores, por cuenta del responsable y según las condiciones de esos proveedores.

Los datos de mi solicitud se conservarán mientras mi cuenta esté activa y se eliminarán junto con ella, o antes si lo solicito, dentro de los 30 días siguientes a que se apruebe la eliminación. La supresión se atiende a solicitud y la ejecuta manualmente el responsable.

Esta autorización no comprende fotografías de documentos, captura facial, plantillas biométricas, ubicación ni viajes. Una aprobación administrativa no me habilita para realizar viajes en esta entrega. Si no autorizo este tratamiento, no se enviará mi solicitud y mi cuenta de pasajera se conserva.

Puedo conocer, actualizar y rectificar mis datos, pedir prueba de esta autorización, revocarla o solicitar la supresión, escribiendo a julianhernandoperezv@gmail.com o al teléfono +57 3212632815. La política completa está en https://github.com/0kamiTori/Kora/blob/main/Documentaci%C3%B3n/POLITICA_TRATAMIENTO_DATOS.md

## Casilla aprobada

«Leí y autorizo el tratamiento de estos datos para revisar mi solicitud.» Inicia desmarcada. Mensaje si falta: **!OJO! Confirma tu autorización para enviar la solicitud**.

## Publicación técnica pendiente tras la aprobación

La política de tratamiento debe actualizarse para mencionar estos datos antes de publicar. Luego, con la credencial de migración, se inserta la versión aprobada en kora.driver_authorization_versions (la API no puede escribir esa tabla) y se configura DRIVER_AUTHORIZATION_VERSION en Render. Una versión publicada no se sobrescribe: un cambio de texto es una versión nueva.


## Alcance de las respuestas del 04 de diciembre

Las respuestas iniciales registradas en CONDUCTORA_DECISIONES_2026-12-04.json completaron los puntos 4, 5 y 7. Posteriormente Julian declaró «Apruebo el texto y confirmo los diez puntos»; la aprobación final está registrada en AUTORIZACION_CONDUCTORA_APROBACION.json. No volver a solicitar esta misma aprobación salvo cambios materiales del texto o alcance. El envío sigue sujeto a una autorización separada aprobada y configurada. La bitácora identifica el usuario del portal; si comparten credenciales, no distingue cuál persona realizó la consulta. Se recomiendan cuentas nominativas sin afirmar que ya existen.
