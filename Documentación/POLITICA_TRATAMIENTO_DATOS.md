# Política de tratamiento de datos de cuenta de Köra

02/12/2026 · **Versión v1, publicada para el piloto académico cerrado por invitación.** Contenido aprobado por Julian el 28/11/2026. El 02/12/2026 John informa que Julian autoriza habilitar el registro del piloto y confirma los proveedores y la supresión manual. Acompaña la autorización account-consent-v1 (texto en CONSENTIMIENTO_CUENTA_BORRADOR.md). Varios controles se operan de forma manual o no están verificados técnicamente; cada sección lo indica. Evidencia de la aprobación original en CONSENTIMIENTO_APROBACION.json.

**Actualización v1.1 del 04/12/2026.** Añade la sección «Solicitud de conductora», con los datos, la finalidad, las personas que revisan y la conservación que Julian aprobó ese día junto con la autorización driver-authorization-v1 (evidencia en AUTORIZACION_CONDUCTORA_APROBACION.json), y corrige dos frases desactualizadas: el inicio de sesión ya existe y la solicitud de conductora ya tiene información propia. No cambia el tratamiento de los datos de cuenta ni el texto de account-consent-v1. La redacción de esta actualización la preparó Claude a pedido de John a partir del texto aprobado; Julian aprobó ese texto y sus diez puntos, no esta redacción concreta, que puede revisar.

## Responsable y atención

Julian Hernando Perez Villamizar es el responsable declarado del tratamiento. Se encuentra pendiente confirmar su alcance institucional; no se atribuye responsabilidad a la universidad ni aprobación institucional. Julian atiende las peticiones de datos del proyecto; John desarrolla la web y participa en backend, sin convertirse por ello en otro responsable.

Contactos autorizados por Julian para publicación el 28/11/2026: correo y dirección electrónica **julianhernandoperezv@gmail.com**; teléfono **+57 3212632815**. Domicilio: **Bucaramanga, Santander, Colombia**, confirmado por Julian. El correo recibirá consultas y reclamos; no se requiere publicar una dirección residencial. Falta comprobar recepción y seguimiento del canal, sin enviar mensajes a terceros automáticamente.

## Alcance de esta versión

Cuenta de pasajera y expresión de intención de solicitar habilitación como conductora, para personas de 18 años cumplidos o más en Colombia. Julian confirma un **piloto académico cerrado con personas invitadas**, sin registro público. Solo puede registrarse quien recibió una invitación a su correo; el sistema guarda una huella del correo invitado, no el correo. La aplicación permite iniciar y cerrar sesión desde el 03/12/2026. La eliminación automática de la cuenta aún no existe en la aplicación: las solicitudes de eliminación se atienden por el canal de contacto.

No se ofrece un servicio operativo de viajes por aceptar esta autorización. La solicitud de conductora con datos escritos se describe en la sección «Solicitud de conductora» y exige una autorización propia. Elegir conductora al registrarse no otorga aprobación.

## Datos y finalidades

Se solicitarán correo, contraseña, nombre de usuario, fecha de nacimiento, celular con código de país, intención de perfil y aceptación expresa. Correo y teléfono identifican una sola cuenta; el nombre puede repetirse. La fecha comprueba el requisito de edad. Estos datos se destinan a crear y administrar la cuenta, validar requisitos, prevenir duplicados y atender gestiones de la cuenta. Correo y contraseña se usan también para iniciar sesión; de cada sesión se guarda una huella de su identificador, con sus fechas de creación, vencimiento (30 días) y cierre, no el identificador mismo.

La contraseña se transforma mediante Argon2id: no se almacena como texto legible ni se ofrece para consulta administrativa. Se guardan el identificador de cuenta, rol, fechas y constancia de autorización. La política aceptada se identifica mediante versión, texto íntegro y huella de integridad; la aceptación conserva su fecha. El recibo técnico de reintento evita duplicar el alta y tiene vigencia de 24 horas; el vencimiento no implica borrado automático de ese recibo en la implementación actual.

Se generan identificadores y categorías técnicas de incidente para diagnosticar fallos. No se incluirán contraseñas, cuerpos del formulario, credenciales de Neon o contenido de documentos en registros de diagnóstico. Esta política no habilita publicidad, venta de datos o publicación de cuentas identificables en GitHub. Los resultados académicos que se divulguen deberán ser agregados o anonimizados, sin publicar contactos individuales.

La autorización de cuenta no cubre rostros, biometría, documentos de identidad, licencia, fotos del vehículo, GPS, rutas o viajes. Su integración necesita información y controles propios; no se interpretará la casilla de cuenta como autorización global para funciones futuras. Los números de documento y de licencia y los datos del automóvil solo se tratan con la autorización separada de la sección siguiente.

## Solicitud de conductora

Quien tenga una cuenta y quiera solicitar su habilitación como conductora en el piloto entrega, solo por escrito: nombre legal; tipo y número de documento de identidad; número, categoría y fecha de vencimiento de la licencia de conducción; y placa, marca, línea o modelo, año y color del automóvil. No se piden fotografías de documentos, captura facial, plantillas biométricas ni ubicación. Los datos no se contrastan con el RUNT ni con otra fuente.

Estos datos se usan exclusivamente para revisar la solicitud, comunicar la decisión y su motivo, y atender apelaciones. Requieren una autorización propia, driver-authorization-v1, distinta de la de cuenta: se muestra completa antes de enviar, su casilla comienza desmarcada y no aceptarla impide enviar la solicitud sin afectar la cuenta de pasajera. Se guarda la versión aceptada y la fecha. Texto aprobado y evidencia en AUTORIZACION_CONDUCTORA_BORRADOR.md y AUTORIZACION_CONDUCTORA_APROBACION.json.

Revisan las solicitudes Julian Hernando Perez Villamizar o John Ortiz, mediante el usuario de verificación del portal de administración. La lista muestra el número de documento enmascarado; el detalle muestra completos los números de documento y de licencia, y cada consulta del detalle y cada decisión quedan en la bitácora. Ese usuario es compartido: la bitácora no distingue cuál de las dos personas actuó.

Se aceptan licencias vigentes de categorías B1, B2, B3, C1, C2 y C3 y automóviles modelo 1990 en adelante. La revisión puede aprobar, pedir correcciones o rechazar con motivo; se admiten hasta 2 apelaciones y, tras un rechazo, una solicitud nueva solo después de 30 días. Una aprobación administrativa no habilita viajes ni cambia el rol de la cuenta.

Los datos de la solicitud, incluida una rechazada, se conservan mientras la cuenta esté activa y se eliminan junto con ella, o antes a solicitud de la persona, dentro de los 30 días siguientes a que se apruebe la eliminación. La eliminación la ejecuta manualmente el responsable; no existe un borrado automático ni se ha ensayado. Se almacenan en la misma base de Neon y se acceden por las mismas API en Render descritas en «Proveedores y acceso desde otros países».

## Autorización y derechos

La autorización de registro será previa, expresa, informada y consultable. La casilla comienza desmarcada; no aceptar impide crear la cuenta. Se conserva prueba de aceptación. Puede conocerse, actualizarse y rectificarse la información, pedir prueba de autorización y explicación de su uso, acceder gratuitamente, reclamar y solicitar revocación o supresión cuando proceda. Puede acudirse a la SIC después del trámite previo aplicable ante el responsable. [Ley 1581, arts. 8, 9, 12 y 16](https://jurinfo.jep.gov.co/normograma/compilacion/docs/ley_1581_2012.htm).

## Consultas, reclamos y eliminación

Las consultas y reclamos se dirigirán a **julianhernandoperezv@gmail.com**, indicando como asunto «Datos personales Köra»; el teléfono de contacto es **+57 3212632815**. La solicitud indicará una forma segura de respuesta y los datos mínimos para localizar la cuenta y entender la petición. Se verificará la identidad proporcionalmente; no se pedirá por defecto contraseña, biometría o foto de cédula por correo. Cada solicitud tendrá radicado, responsable de atención y seguimiento. El procedimiento debe ponerse en operación antes de participantes.

Consultas: hasta 10 días hábiles desde su recibo; prórroga motivada informada hasta 5 días hábiles adicionales. Reclamos: hasta 15 días hábiles desde el día siguiente al recibo; prórroga motivada informada hasta 8 días hábiles adicionales. Se aplicarán además las reglas de subsanación, traslado y anotación del reclamo de la ley. No se exigirán pagos para ejercer estos derechos. [Ley 1581, arts. 14 y 15](https://jurinfo.jep.gov.co/normograma/compilacion/docs/ley_1581_2012.htm).

Se explicará la procedencia de la eliminación, las excepciones justificadas y su ejecución. El plazo técnico propuesto de eliminación no ampliará los términos legales de atención ni diferirá indebidamente una supresión procedente. La eliminación la ejecuta manualmente el responsable con la credencial de administración de la base; no existe una función automática y el procedimiento no se ha ensayado con una cuenta real.

## Conservación acordada

Julian aceptó los siguientes plazos el 28/11/2026. Son decisiones y compromisos del proyecto, no plazos impuestos automáticamente por la ley. Se cumplen mediante operación manual; la columna de la derecha indica lo que aún no está automatizado ni verificado técnicamente, incluido el límite efectivo de las copias del proveedor:

| Categoría | Plazo acordado | Pendiente de automatizar o verificar |
|---|---|---|
| Datos y credencial de cuenta | Mientras la cuenta esté activa; supresión o anonimización dentro de 30 días de aprobar la eliminación | Definir también cierre del piloto/inactividad y ejecutar dentro de los términos aplicables |
| Datos de la solicitud de conductora (aceptado por Julian el 04/12/2026) | Mientras la cuenta esté activa; eliminación con la cuenta o a solicitud, dentro de 30 días de aprobarla | Procedimiento manual sin ensayar; sin borrado automático |
| Prueba mínima de autorización | Hasta 2 años después del cierre | Validar necesidad y fundamento; acceso restringido, sin guardar contraseña |
| Diagnóstico saneado | Hasta 90 días | Implementar rotación, borrado y acceso limitado |
| Copias de respaldo | Hasta 30 días | Confirmar plan real de Neon y de los demás almacenes; documentar excepciones justificadas |
| Recibos de idempotencia | Vigencia funcional de 24 horas | Definir limpieza, separación de prueba de autorización y tratamiento tras cierre |

No mantener datos indefinidamente por omisión. Cualquier conservación excepcional debe tener motivo, alcance, plazo y acceso restringido. Tras restaurar una copia deberán reaplicarse las eliminaciones pendientes antes de volver a operar. Debe fijarse además cómo se cerrarán las cuentas al terminar el piloto para evitar conservación indefinida.

## Proveedores y acceso desde otros países

La base PostgreSQL la administra Neon. Su DPA describe tratamiento por cuenta del cliente; ese documento no demuestra por sí solo la adecuación del proyecto al régimen colombiano. El 02/12/2026 John confirma que el proyecto acepta las condiciones de Neon y de Render para el piloto; no se ha hecho una revisión jurídica independiente de subencargados y medidas. [DPA publicado por Neon](https://neon.com/pdf/DPA.pdf).

La base que recibe el piloto está en la región us-east-2 de AWS (Ohio, Estados Unidos), comprobada en el nombre del servidor el 02/12/2026. Es la base compartida de desarrollo del proyecto; no existe un entorno de piloto separado. La región de la base no demuestra que todos los procesos auxiliares se limiten a ella. [Regiones de Neon](https://neon.com/docs/introduction/regions).

La API del registro y la API del portal administrativo se alojan en Render, región de Oregón, Estados Unidos, según indica John. El portal administrativo se sirve desde Vercel, que reenvía las consultas del personal autorizado a la API; por él pasan datos de cuenta con el contacto enmascarado y, para el personal de verificación, los datos de las solicitudes de conductora. Los diagnósticos de la API quedan en el almacenamiento temporal de Render. Estas operaciones se tratan como transmisión por encargo a proveedores fuera de Colombia, informada en la autorización; no se ha formalizado un instrumento adicional. Aceptar una casilla no sustituye los acuerdos con proveedores. No se añade una autorización genérica para cualquier país o finalidad futura.

## Seguridad y responsabilidades operativas

La arquitectura exige que Android y web consuman la API mediante HTTPS; ninguna recibirá credenciales PostgreSQL. La API usa un rol de base de datos limitado, separado del operador de migraciones, que no puede modificar ni borrar cuentas (comprobado el 01/12/2026). Los accesos de Julian y John deberán ser nominativos, mínimos, revocables y registrados, con deber de confidencialidad. Los usuarios actuales del portal son por rol y no nominativos; ese control está pendiente.

Siguen sin ensayo comprobado el canal de incidentes, la atención de derechos y la restauración y borrado; los permisos de base de datos sí se comprobaron. Las migraciones preservarán las autorizaciones históricas. La política y la prueba de consentimiento no se modificarán retroactivamente para ampliar finalidades.

## Publicación y cambios

La política completa puede consultarse antes de aceptar y después en https://github.com/0kamiTori/Kora/blob/main/Documentaci%C3%B3n/POLITICA_TRATAMIENTO_DATOS.md Se comunicará cualquier modificación sustancial antes de aplicarla y se obtendrá nueva autorización cuando corresponda. Cambiar de base de datos no modifica por sí mismo la finalidad aceptada. Versión v1, efectiva desde el 02/12/2026; actualización v1.1 del 04/12/2026, que añade la solicitud de conductora.

La estructura considera los contenidos mínimos de política y aviso descritos por la SIC; no constituye certificación de cumplimiento ni aprobación institucional. [Orientación oficial sobre política y aviso](https://sedeelectronica.sic.gov.co/publicaciones/boletin-juridico/concepto/politicas-de-tratamiento-de-datos-personales).

Respaldo documental DOC26 (02/12/2026): los seis puntos ampliados se solicitan en [CONFIRMACION_RESPONSABLE_PILOTO.md](CONFIRMACION_RESPONSABLE_PILOTO.md); el 02/12/2026 John transmite que Julian confirma los seis; la respuesta original se conserva fuera del repositorio. La aprobación del 28/11 se conserva con su alcance original. Este seguimiento no cambia el texto mostrado a participantes ni sobrescribe account-consent-v1.
