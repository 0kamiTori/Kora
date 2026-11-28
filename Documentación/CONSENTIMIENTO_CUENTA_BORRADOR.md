# Consentimiento para crear una cuenta en Köra

Actualizado 28/11/2026 · CAM-2026-016 · Contenido de draft-account-consent-v1 aprobado expresamente por Julian el 28/11/2026 para piloto académico cerrado, sujeto a completar los pendientes técnicos antes de datos reales. No vigente ni instalado en Neon. Evidencia y revisión de origen en CONSENTIMIENTO_APROBACION.json. Se conserva el nombre de archivo por compatibilidad. Datos de identificación y contacto del responsable completos. Preparación operativa y publicación pendientes, según el apartado final. La política completa se encuentra en POLITICA_TRATAMIENTO_DATOS.md.

## Responsable y alcance

Responsable declarado por el usuario: **Julian Hernando Perez Villamizar**. Debe confirmarse el alcance institucional de esa responsabilidad antes de captar datos reales. No se atribuye aprobación del director o de la institución, ni se designa automáticamente a John como responsable o encargado.

Correo y dirección electrónica de contacto autorizados para publicación: **julianhernandoperezv@gmail.com**. Teléfono: **+57 3212632815**. Domicilio: **Bucaramanga, Santander, Colombia**, confirmado por Julian. Julian atiende consultas y reclamos de datos por ese correo; asunto recomendado «Datos personales Köra». Debe comprobarse recepción y seguimiento antes de participantes. No se enviarán mensajes de prueba a terceros automáticamente.

## Texto aprobado para lectura antes del registro

Köra es un proyecto académico de una aplicación de movilidad para mujeres. Participaré en un piloto cerrado por invitación, dirigido a personas de 18 años cumplidos o más en Colombia. Esta autorización cubre el registro de cuenta y no implica que se ofrezca un servicio operativo de viajes.

Autorizo a Julian Hernando Perez Villamizar, como responsable declarado del tratamiento para este proyecto, a recolectar, registrar, almacenar, consultar, actualizar y utilizar mi correo electrónico, nombre de usuario, fecha de nacimiento, número de celular con código de país e intención de perfil, exclusivamente para crear y administrar mi cuenta, comprobar requisitos de registro, evitar cuentas duplicadas, gestionar mi acceso y atender solicitudes relacionadas con la cuenta.

La contraseña se utilizará para proteger el acceso y se almacenará transformada mediante Argon2id; no será información disponible para consulta de administración. El sistema conservará constancia de la versión del texto aceptado y del momento en que se registró mi autorización. Los datos de cuenta no se publicarán en el repositorio ni se utilizarán para publicidad por esta autorización. Los resultados académicos que se divulguen deberán estar agregados o anonimizados.

Se prevé almacenar la cuenta en PostgreSQL administrado por Neon, mediante la API de Köra. La conexión de desarrollo indica alojamiento en Ohio, Estados Unidos; la región y los proveedores del piloto deberán confirmarse y figurar en la política antes de habilitarlo. La aplicación no recibirá contraseñas de la base de datos. El tratamiento por proveedores se limitará a las instrucciones y finalidades documentadas; no autoriza venta o uso independiente de mis datos. Los destinos, condiciones y garantías aplicables deben estar definidos antes de aceptar esta versión para participantes.

Mis datos de cuenta se conservarán mientras esté activa. Si procede su eliminación, se suprimirán o anonimizarán dentro de 30 días de aprobarla, sin ampliar los términos legales de atención ni aplazar indebidamente una supresión procedente. Se conservará prueba mínima de autorización hasta 2 años después del cierre, diagnóstico saneado hasta 90 días y copias hasta 30 días, según la política. Toda excepción justificada deberá informarse. Estos plazos acordados aún requieren implementación y verificación antes del piloto.

Este consentimiento no comprende captura facial, plantillas biométricas, fotografías de documentos, licencia, vehículo, ubicación, viajes ni cesión de mis datos para otras finalidades. Esos tratamientos requerirán su definición e información propias antes de integrarse. Elegir que quiero conducir no equivale a recibir aprobación como conductora.

Puedo conocer, actualizar y rectificar mis datos; solicitar prueba de mi autorización e información sobre su uso; acceder gratuitamente a mis datos y formular consultas y reclamos. También podré solicitar la revocación o supresión cuando corresponda conforme al régimen aplicable. Puedo dirigirme a julianhernandoperezv@gmail.com o al teléfono +57 3212632815; el procedimiento y los términos de atención están en la política completa, que debe ser accesible antes de aceptar. Podré acudir ante la SIC conforme al procedimiento aplicable.

La aceptación será expresa mediante una casilla inicialmente desmarcada. Si no autorizo el tratamiento necesario para crear la cuenta, esta no se creará. La negativa no deberá producir capturas biométricas ni otra recolección adicional. La aplicación está dirigida a personas de 18 años cumplidos o más.

## Casilla aprobada

“He leído la información sobre el tratamiento de mis datos y autorizo su uso para crear y administrar mi cuenta en Köra, según la versión indicada.”

La casilla no se marca automáticamente y debe permitir consultar el texto completo. Mantener el mensaje acordado cuando falte aceptación: **!OJO! Confirma tu consentimiento para crear la cuenta**. Un cambio de versión requiere mostrar el texto nuevo y obtener la aceptación correspondiente para un registro nuevo; no reescribir autorizaciones anteriores.

## Antes de publicar y habilitar

Actualización 28/11/2026 · CAM-2026-016: la política completa candidata está en [POLITICA_TRATAMIENTO_DATOS.md](POLITICA_TRATAMIENTO_DATOS.md) y la preparación remota en [CONSENTIMIENTO_NEON_PREPARACION.md](CONSENTIMIENTO_NEON_PREPARACION.md). Julian autorizó publicar correo y teléfono, aceptó los plazos de conservación y confirmó piloto académico cerrado. Julian confirmó domicilio en Bucaramanga, Santander, Colombia. Julian aprobó expresamente el contenido; falta completar la preparación operativa y la información de proveedores antes de publicarlo. Cualquier cambio material posterior requiere revisión de la nueva redacción. La política de prueba no se convierte en consentimiento real ni se importa a Neon.

Poner en operación el procedimiento de derechos; implementar los plazos acordados y definir la limpieza de recibos técnicos; documentar proveedores, regiones y condiciones del alojamiento, incluidos los que se seleccionen para API y Neon; revisar accesos del equipo y el alcance institucional. Precisar la política de atención y sus tiempos aplicables. No se inventan plazos o compromisos operativos en este borrador.

La revisión debe confirmar que el texto coincide con lo que el sistema realmente hace. Hasta entonces, la política del servicio mantendrá registration_enabled=false y consent=null para personas reales. Los ejemplos habilitados con versión test-account-consent-v1 solo se usarán en pruebas aisladas; no son autorización para usar el consentimiento de prueba con participantes.

Referencia para revisión: [Ley 1581 de 2012, artículos 8, 9, 12 y 14 a 17](https://cancilleria.gov.co/normograma/compilacion/docs/ley_1581_2012.htm). Se consultan para derechos, información y prueba de autorización, sin afirmar que el borrador cubra todas las obligaciones del proyecto.
