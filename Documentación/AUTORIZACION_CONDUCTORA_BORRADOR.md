# Autorización para la solicitud de conductora (borrador)

03/12/2026 · CON01. **Borrador sin aprobar ni publicar.** Lo redactó Claude a pedido de John para que Julian, como responsable declarado, lo revise. Mientras no haya una versión aprobada y configurada, la app no permite enviar solicitudes. Es una autorización distinta del consentimiento de cuenta account-consent-v1, que no cambia.

## Qué debe confirmar Julian

1. **Datos nuevos.** Que la app pida, solo en texto y solo a quien solicite ser conductora: nombre legal, tipo y número de documento de identidad; número, categoría y fecha de vencimiento de la licencia; placa, marca, línea o modelo, año y color del automóvil. Sin fotos, sin biometría, sin ubicación.
2. **Finalidad.** Que se usan únicamente para que administración decida si habilita el perfil de conductora en el piloto académico.
3. **Autorización separada.** Que exista este texto propio, aceptado al enviar la solicitud, y aprobar su redacción final.
4. **Quién los ve.** Que las solicitudes las revise el usuario verificacion@kora.internal del portal. Falta que indique qué persona lo usa. Hoy la lista del portal muestra el documento enmascarado y el detalle muestra los números completos solo a verificación y administración general, con registro en la bitácora.
5. **Conservación.** Cuánto tiempo se guardan los datos de una solicitud rechazada o retirada. El borrador propone eliminarlos con la cuenta o a solicitud, en máximo 30 días.
6. **Reglas de revisión.** Aprobar, pedir correcciones o rechazar con motivo; máximo 2 apelaciones; 30 días de espera para una solicitud nueva tras un rechazo.
7. **Requisitos mínimos.** Categorías de licencia aceptadas (hoy B1, B2, B3, C1, C2 y C3), año mínimo del vehículo (hoy 1990) y rechazo de licencias vencidas (hoy sí).
8. **Proveedores y canales.** Misma base Neon (Ohio) y misma API en Render (Oregón); su correo y teléfono publicados como canal de consultas y eliminación.
9. **Alcance.** Aprobar una solicitud no habilita viajes ni cambia el rol de la cuenta.
10. **Cambios en su servicio.** Migración 0005 en la base compartida y rutas nuevas en services/api.

## Texto propuesto para lectura antes de enviar

Quiero solicitar mi habilitación como conductora en el piloto académico cerrado de Köra. Esta autorización cubre únicamente los datos de mi solicitud y se suma a la que di al crear mi cuenta.

Autorizo a Julian Hernando Perez Villamizar, como responsable declarado del tratamiento para este proyecto, a recolectar, almacenar, consultar y utilizar mi nombre legal, el tipo y número de mi documento de identidad, el número, la categoría y la fecha de vencimiento de mi licencia de conducción, y la placa, marca, línea o modelo, año y color de mi automóvil, exclusivamente para revisar mi solicitud, comunicarme la decisión y su motivo, y atender mis apelaciones.

Mi solicitud será revisada por el personal de verificación del proyecto mediante el portal de administración. Cada consulta del detalle de mi solicitud queda registrada. Estos datos no se publicarán ni se usarán para publicidad, y los resultados académicos que se divulguen estarán agregados o anonimizados.

Los datos se almacenan en PostgreSQL administrado por Neon, en la región us-east-2 de AWS (Ohio, Estados Unidos), y se accede a ellos mediante la API de Köra, alojada en Render en la región de Oregón, Estados Unidos. Autorizo que se almacenen y procesen en esos servidores, por cuenta del responsable y según las condiciones de esos proveedores.

Los datos de mi solicitud se conservarán mientras mi cuenta esté activa y se eliminarán junto con ella, o antes si lo solicito, dentro de los 30 días siguientes a que se apruebe la eliminación. La supresión se atiende a solicitud y la ejecuta manualmente el responsable.

Esta autorización no comprende fotografías de documentos, captura facial, plantillas biométricas, ubicación ni viajes. Una aprobación administrativa no me habilita para realizar viajes en esta entrega. Si no autorizo este tratamiento, no se enviará mi solicitud y mi cuenta de pasajera se conserva.

Puedo conocer, actualizar y rectificar mis datos, pedir prueba de esta autorización, revocarla o solicitar la supresión, escribiendo a julianhernandoperezv@gmail.com o al teléfono +57 3212632815. La política completa está en https://github.com/0kamiTori/Kora/blob/main/Documentaci%C3%B3n/POLITICA_TRATAMIENTO_DATOS.md

## Casilla propuesta

«Leí y autorizo el tratamiento de estos datos para revisar mi solicitud.» Inicia desmarcada. Mensaje si falta: **!OJO! Confirma tu autorización para enviar la solicitud**.

## Para publicarla después de la aprobación

La política de tratamiento debe actualizarse para mencionar estos datos antes de publicar. Luego, con la credencial de migración, se inserta la versión aprobada en kora.driver_authorization_versions (la API no puede escribir esa tabla) y se configura DRIVER_AUTHORIZATION_VERSION en Render. Una versión publicada no se sobrescribe: un cambio de texto es una versión nueva.
