# Consentimiento para crear una cuenta en Köra

Actualizado 02/12/2026 · Texto de account-consent-v1. Contenido aprobado por Julian el 28/11/2026 para piloto académico cerrado. El 02/12/2026 John informa que Julian autoriza habilitar el registro del piloto y confirma tres ajustes del texto: proveedores y regiones reales, aceptación de sus condiciones y supresión manual a solicitud; se añade la dirección de la política. Registrado en Neon como versión aprobada el 02/12/2026; huella en ESTADO.md. Se conserva el nombre de archivo por compatibilidad. Evidencia de la aprobación original en CONSENTIMIENTO_APROBACION.json.

## Responsable y alcance

Responsable declarado por el usuario: **Julian Hernando Perez Villamizar**. Debe confirmarse el alcance institucional de esa responsabilidad antes de captar datos reales. No se atribuye aprobación del director o de la institución, ni se designa automáticamente a John como responsable o encargado.

Correo y dirección electrónica de contacto autorizados para publicación: **julianhernandoperezv@gmail.com**. Teléfono: **+57 3212632815**. Domicilio: **Bucaramanga, Santander, Colombia**, confirmado por Julian. Julian atiende consultas y reclamos de datos por ese correo; asunto recomendado «Datos personales Köra». Debe comprobarse recepción y seguimiento antes de participantes. No se enviarán mensajes de prueba a terceros automáticamente.

## Texto aprobado para lectura antes del registro

Köra es un proyecto académico de una aplicación de movilidad para mujeres. Participaré en un piloto cerrado por invitación, dirigido a personas de 18 años cumplidos o más en Colombia. Esta autorización cubre el registro de cuenta y no implica que se ofrezca un servicio operativo de viajes.

Autorizo a Julian Hernando Perez Villamizar, como responsable declarado del tratamiento para este proyecto, a recolectar, registrar, almacenar, consultar, actualizar y utilizar mi correo electrónico, nombre de usuario, fecha de nacimiento, número de celular con código de país e intención de perfil, exclusivamente para crear y administrar mi cuenta, comprobar requisitos de registro, evitar cuentas duplicadas, gestionar mi acceso y atender solicitudes relacionadas con la cuenta.

La contraseña se utilizará para proteger el acceso y se almacenará transformada mediante Argon2id; no será información disponible para consulta de administración. El sistema conservará constancia de la versión del texto aceptado y del momento en que se registró mi autorización. Los datos de cuenta no se publicarán en el repositorio ni se utilizarán para publicidad por esta autorización. Los resultados académicos que se divulguen deberán estar agregados o anonimizados.

La cuenta se almacena en PostgreSQL administrado por Neon, en la región us-east-2 de AWS (Ohio, Estados Unidos), y se accede a ella mediante la API de Köra, alojada en Render en la región de Oregón, Estados Unidos. Autorizo que mis datos se almacenen y procesen en esos servidores. La aplicación no recibirá contraseñas de la base de datos. El tratamiento por proveedores se limitará a las instrucciones y finalidades documentadas; no autoriza venta o uso independiente de mis datos. Esos proveedores tratan los datos por cuenta del responsable, según sus condiciones de servicio y de tratamiento de datos, aceptadas por el responsable para este piloto y descritas en la política.

Mis datos de cuenta se conservarán mientras esté activa. Si procede su eliminación, se suprimirán o anonimizarán dentro de 30 días de aprobarla, sin ampliar los términos legales de atención ni aplazar indebidamente una supresión procedente. Se conservará prueba mínima de autorización hasta 2 años después del cierre, diagnóstico saneado hasta 90 días y copias hasta 30 días, según la política. Toda excepción justificada deberá informarse. La supresión se atiende a solicitud y la ejecuta manualmente el responsable dentro del plazo indicado.

Este consentimiento no comprende captura facial, plantillas biométricas, fotografías de documentos, licencia, vehículo, ubicación, viajes ni cesión de mis datos para otras finalidades. Esos tratamientos requerirán su definición e información propias antes de integrarse. Elegir que quiero conducir no equivale a recibir aprobación como conductora.

Puedo conocer, actualizar y rectificar mis datos; solicitar prueba de mi autorización e información sobre su uso; acceder gratuitamente a mis datos y formular consultas y reclamos. También podré solicitar la revocación o supresión cuando corresponda conforme al régimen aplicable. Puedo dirigirme a julianhernandoperezv@gmail.com o al teléfono +57 3212632815; el procedimiento y los términos de atención están en la política completa, disponible en https://github.com/0kamiTori/Kora/blob/main/Documentaci%C3%B3n/POLITICA_TRATAMIENTO_DATOS.md Podré acudir ante la SIC conforme al procedimiento aplicable.

La aceptación será expresa mediante una casilla inicialmente desmarcada. Si no autorizo el tratamiento necesario para crear la cuenta, esta no se creará. La negativa no deberá producir capturas biométricas ni otra recolección adicional. La aplicación está dirigida a personas de 18 años cumplidos o más.

## Casilla aprobada

“He leído la información sobre el tratamiento de mis datos y autorizo su uso para crear y administrar mi cuenta en Köra, según la versión indicada.”

La casilla no se marca automáticamente y debe permitir consultar el texto completo. Mantener el mensaje acordado cuando falte aceptación: **!OJO! Confirma tu consentimiento para crear la cuenta**. Un cambio de versión requiere mostrar el texto nuevo y obtener la aceptación correspondiente para un registro nuevo; no reescribir autorizaciones anteriores.

## Antes de publicar y habilitar

Actualización 28/11/2026 · CAM-2026-016: la política completa candidata está en [POLITICA_TRATAMIENTO_DATOS.md](POLITICA_TRATAMIENTO_DATOS.md) y la preparación remota en [CONSENTIMIENTO_NEON_PREPARACION.md](CONSENTIMIENTO_NEON_PREPARACION.md). Julian autorizó publicar correo y teléfono, aceptó los plazos de conservación y confirmó piloto académico cerrado. Julian confirmó domicilio en Bucaramanga, Santander, Colombia. Julian aprobó expresamente el contenido; falta completar la preparación operativa y la información de proveedores antes de publicarlo. Cualquier cambio material posterior requiere revisión de la nueva redacción. La política de prueba no se convierte en consentimiento real ni se importa a Neon.

Poner en operación el procedimiento de derechos; implementar los plazos acordados y definir la limpieza de recibos técnicos; documentar proveedores, regiones y condiciones del alojamiento, incluidos los que se seleccionen para API y Neon; revisar accesos del equipo y el alcance institucional. Precisar la política de atención y sus tiempos aplicables. No se inventan plazos o compromisos operativos en este borrador.

La revisión debe confirmar que el texto coincide con lo que el sistema realmente hace. Hasta entonces, la política del servicio mantendrá registration_enabled=false y consent=null para personas reales. Los ejemplos habilitados con versión test-account-consent-v1 solo se usarán en pruebas aisladas; no son autorización para usar el consentimiento de prueba con participantes.

Referencia para revisión: [Ley 1581 de 2012, artículos 8, 9, 12 y 14 a 17](https://cancilleria.gov.co/normograma/compilacion/docs/ley_1581_2012.htm). Se consultan para derechos, información y prueba de autorización, sin afirmar que el borrador cubra todas las obligaciones del proyecto.

Respaldo documental DOC26 (02/12/2026): los seis puntos ampliados se solicitan en [CONFIRMACION_RESPONSABLE_PILOTO.md](CONFIRMACION_RESPONSABLE_PILOTO.md); el 02/12/2026 John transmite que Julian confirma los seis; la respuesta original se conserva fuera del repositorio. La aprobación del 28/11 se conserva con su alcance original. Este seguimiento no cambia el texto mostrado a participantes ni sobrescribe account-consent-v1.
