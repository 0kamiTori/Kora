# Estado del proyecto

## 17/12/2026 · APK de apelaciones entregada en Descargas

Android 0.3.1+4 generado desde `61075506edf86c31e897e8e11e8c25394510f936` en `codex/apelaciones-rechazo-definitivo`, con DT02 y su ajuste de formato incorporados. [Android 50136851491](https://github.com/0kamiTori/Kora/actions/runs/50136851491) aprobó análisis, 58 pruebas y dos compilaciones; dos capturas opcionales omitidas. La APK HTTPS del piloto queda en Descargas/Kora_Apelaciones_0.3.1/Kora_Apelaciones_0.3.1.apk, con guía y procedencia. ZIP comparado con digest de GitHub, manifiesto y certificado inspeccionados. Certificado distinto de la entrega anterior local: puede requerir reinstalar si Android rechaza la actualización. No se instaló o desinstaló desde Codex. [Entrega, huellas y límites](APK_APELACIONES_2026-12-17.md).

Las dos API respondieron a consultas de salud sin autenticación; la primera petición de readiness agotó su tiempo, el liveness posterior respondió 200 y readiness respondió 200 al repetir. Salud no acredita que DT02 esté desplegada: el código de la corrección aún está en la rama del PR #10. No se ejecutaron migraciones ni despliegues como parte de generar la APK. El recorrido físico sigue pendiente.

## 17/12/2026 · Continuidad en GitHub

La rama `codex/apelaciones-rechazo-definitivo` incluye la [corrección de DT02](https://github.com/0kamiTori/Kora/commit/f70e097afea712f516e885350968686be1c3965f) y el [ajuste de formato de Android](https://github.com/0kamiTori/Kora/commit/0cb05314d44f053cf773d2acc54dc17afcc1bbf2). Los identificadores de ambos commits se comprobaron contra GitHub. Consultar el PR para conocer el estado de integración en main y la [guía de recuperación](CONTINUIDAD_GITHUB.md) para crear una copia independiente. F3 continúa abierta.

## 17/12/2026 · F3 · Apelaciones y rechazo definitivo

DT02 corregida en la rama local `codex/apelaciones-rechazo-definitivo`, base `b6f2017`. Los dos primeros rechazos permiten apelar. Una sola apelación puede estar pendiente. El rechazo de la segunda apelación fija los 30 días de espera. La API comprueba el plazo al reenviar, conserva el expediente anterior y crea uno nuevo para la misma cuenta. Ver [reglas y estados](SOLICITUD_CONDUCTORA.md).

Pruebas locales con datos sintéticos y bases PostGIS desechables. Pasaron 132 pruebas de la API móvil, 17 de la administrativa, 58 de Flutter, 25 unitarias web y 4 de solicitudes en Chromium con el adaptador de pruebas. Las dos capturas opcionales de Flutter se omitieron. Una prueba local adicional recorrió las dos API sobre la misma base, desde la solicitud inicial hasta su renovación. Detalle en la [bitácora](../docs/rag/04_bitacora_sesiones.md).

Quedan pendientes el despliegue, la comprobación de permisos y configuración en Render y Neon y la validación desde teléfono y portal. F3 sigue abierta. La aprobación escrita conserva el rol de pasajera y no habilita viajes.

## Continuidad vigente 16/12/2026

Pull --ff-only de origin/main realizado sin conflictos desde fc01f30 hasta a21b623, en codex/continuidad-documentacion. Los documentos de auditoría y el archivo ajeno sin rastrear se conservaron; el segundo worktree no se modificó. La publicación de esta rama y sus comprobaciones se registran en la bitácora. El comando de autorización de conductora ya está disponible localmente; no se ejecutó contra Neon.

Se incorpora AGENTS con router y cuatro documentos de recuperación en docs/rag, excepción explícita a la carpeta canónica. [CONTINUIDAD_GITHUB](CONTINUIDAD_GITHUB.md) permite a John y Julian recuperar el mismo contexto, sincronizar con cuidado y coordinar cambios por historia. Foundation admite solo esa excepción y mantiene el rechazo de documentación paralela; cuatro pruebas de regresión incluidas en CI. README y guía de Codex enlazan el corte actual para evitar reinicializar módulos que ya existen.

Verificación local: cuatro pruebas del verificador y Foundation aprobados; contrato v2 con 49 fixtures y forma de 12 escenarios aprobado en un entorno separado con versiones fijadas; dos pruebas del comando recién incorporado aprobadas y una PostgreSQL excluida. No se ejecutaron pruebas de integración contra base, despliegues o teléfono. La ausencia inicial de PyYAML se resolvió solo en el entorno privado de herramientas documentales; sin cambiar locks o dependencias de las API.

DT01 y DT09 resueltas. Cuenta, sesión y solicitud escrita tienen código y evidencias parciales; la espera tras rechazo definitivo (DT02) sigue pendiente. Publicación de driver-authorization-v1 registrada en Neon el 04/12 según SOLICITUD_CONDUCTORA.md; configuración vigente de Render y recorrido físico aún no verificados en esta sesión. Viajes reales, GPS Android, identidad/vida y alertas integrales siguen pendientes. Aprobar una solicitud no habilita viajes.

Esta entrega cambia continuidad y herramientas documentales; conserva reglas de producto, contratos, presupuesto y fecha tentativa. Sin APK nueva ni cierre de fase. Word académico histórico pendiente de conciliación/renderizado; se conserva sin atribuir actualización visual. Los apartados inferiores son antecedentes fechados y no sustituyen este corte.

## Aprobación del texto y diez puntos de conductora CON01 R2

04/12/2026 · CON01-R2. Julian declara «Apruebo el texto y confirmo los diez puntos». Quedan aprobados el texto de autorización separado para conductora y los diez puntos con las aclaraciones finales: revisores Julian/John con números completos, conservación aceptada, B1/B2/B3/C1/C2/C3 y licencias vigentes, automóviles desde 1990, sin un año de antigüedad o experiencia; máximo dos apelaciones y espera de 30 días tras rechazo definitivo. Autoriza la migración y las rutas de solicitud. Fuente, revisión y huella en AUTORIZACION_CONDUCTORA_APROBACION.json; SHA256 del texto aprobado 4273957f791f609c12c7c4e37ac4b1afd8c6c24a54499d8aa8449f46711908d2.

La revisión de contenido del responsable queda cerrada para esa versión; no se repite sin cambios materiales. Quedan pendientes publicación técnica del texto en kora.driver_authorization_versions, ampliación de política para datos de solicitud, permisos/migraciones/configuración y pruebas del flujo, incluida correspondencia de la espera tras rechazo definitivo. Este cambio no ejecuta esas operaciones ni acredita autorización individual de participantes o aprobación institucional. Sin escrituras remotas, cambios de account-consent-v1, APK nueva, viajes o cierre de fase. La aprobación documental se distingue de una versión ya operativa en Neon; Word sigue pendiente de actualización verificada.


## Año modelo mínimo de 1990 CON01 R1

Verificación local de esta aclaración: seis pruebas de solicitud sin PostgreSQL aprobadas, ocho de integración excluidas; Ruff y comprobación documental correctos. Se comprobó con git diff que apps/mobile y services/api/src no cambian respecto de la base f183d6b. Las pruebas del experimento retirado no se presentan como evidencia del cambio definitivo.

04/12/2026 · CON01-R1. Decisión definitiva de Julian: automóviles modelo 1990 en adelante, licencias B1/B2/B3/C1/C2/C3 vigentes y ninguna exigencia de un año de experiencia o antigüedad. Reemplaza las dos interpretaciones anteriores del año mínimo. API y formulario ya cumplen el límite inferior 1990; se retiró el cambio experimental que limitaba al año actual menos uno. Solo se añade una prueba de regresión del límite y se actualiza documentación; sin cambios de código de producto, contratos, migraciones, Neon o despliegues.

Se registran revisión por Julian o John con números completos y aceptación de la conservación propuesta. No se infiere confirmación de los diez puntos ni aprobación del texto final de autorización. El envío continúa sujeto a autorización propia aprobada/configurada. Sin APK nueva, datos reales, cambios de presupuesto/fechas o cierre de fase. Evidencia: CONDUCTORA_DECISIONES_2026-12-04.json. Word del registro sigue pendiente de actualización y revisión visual.


## Solicitud de conductora CON01

03/12/2026 · CON01 · revisión 0.32. Implementada y probada en local la solicitud de conductora con datos escritos: envío desde la app, revisión en el portal, correcciones, rechazo, apelaciones y espera de 30 días; detalle en [SOLICITUD_CONDUCTORA.md](SOLICITUD_CONDUCTORA.md). El envío permanece cerrado hasta que Julian apruebe la autorización de [AUTORIZACION_CONDUCTORA_BORRADOR.md](AUTORIZACION_CONDUCTORA_BORRADOR.md) y se publique. Pendiente: migración 0005 y permisos en Neon, despliegue y prueba en teléfono. No incluye fotografías, biometría ni viajes.

## Inicio de sesión de la app SES01

03/12/2026 · SES01 · revisión 0.31. La app permite ingresar, consultar y cerrar sesión con las cuentas del registro v2; detalle en [SESIONES.md](SESIONES.md). Implementado y probado en local (106 pruebas de API, 45 de la app). Pendiente: aplicar la migración 0004 y los permisos en Neon, desplegar en Render y probar en el teléfono. No incluye recuperación de contraseña, conductoras, viajes, biometría ni ubicación.

## Respaldo del responsable y operación del piloto DOC26

02/12/2026 · DOC26. Actualización del respaldo y preparación operativa del piloto. Los seis puntos pedidos a Julian (apertura de cuenta por invitación, texto final, condiciones de Neon/Render, atención/supresión manual, base de desarrollo compartida y respuesta genérica a no invitadas) quedan como solicitud pendiente en CONFIRMACION_RESPONSABLE_PILOTO.md y CONSENTIMIENTO_APROBACION.json. No se sustituye la aprobación del 28/11 ni se inventa una respuesta nueva de Julian. La confirmación es respaldo documental, no una bandera o nueva guarda técnica.

El código de REM01 y la respuesta CONTACT_NOT_AVAILABLE ya existen en main. OPERACION_PILOTO_CERRADO.md separa cuatro bloques: Render para registro/invitaciones, Render para portal, Vercel y APK/prueba física. Son tareas por verificar o ejecutar, no resultados de esta actualización. Se conservó el cuerpo de account-consent-v1 con SHA256 6b5e4240586d9a18e768910399dcf70fd01c056e91629fec71df4d30e99da427; no se reescribió el consentimiento inmutable ni se accedió a Neon, Render, Vercel o al teléfono. La documentación declara la base compartida como situación actual y pide respaldo para usarla en piloto; no crea aislamiento ni informa una aceptación ya recibida. Sin datos reales, cambios de contratos, código de producto, presupuesto, calendario o cierre de fase. Word del registro de cambios continúa pendiente de actualización verificada.

02/12/2026 · revisión documental 0.26 · DOC26. Las actualizaciones específicas recogen sus evidencias; los apartados anteriores conservan antecedentes.

## Preparación de consentimiento de cuenta para Neon

Se preparó POLITICA_TRATAMIENTO_DATOS.md como candidato no vigente y CONSENTIMIENTO_NEON_PREPARACION.md con criterios de publicación y ruta técnica. Se revisaron fuentes oficiales de Colombia y documentación de Neon. Julian sigue como responsable declarado. Julian autorizó correo y teléfono, aceptó conservación propuesta y confirmó piloto académico cerrado. Julian confirmó domicilio en Bucaramanga, Santander, Colombia; identificación y contacto completos. Se usa el correo como dirección electrónica. Borrado/backups requieren implementación y verificación.

Julian aprobó expresamente el contenido del consentimiento y la política para el piloto académico cerrado, sujeto a completar pendientes técnicos antes de datos reales. La revisión de contenido queda registrada en CONSENTIMIENTO_APROBACION.json; no están publicados ni instalados en Neon. API mantiene disabled/synthetic_test y no admite alta real por cambiar solo una variable o insertar una política. Activación remota requiere otra historia verificable, API HTTPS y operación de derechos/incidentes. No se modifican base, permisos, contrato, APK, fechas o presupuesto. La actualización del registro Word sigue pendiente: el renderizador volvió a fallar porque no encuentra soffice.exe; se conserva el documento publicado y no se entrega una versión sin inspección visual; el contenido está aprobado por Julian y queda pendiente preparación operativa y publicación; ya no falta información de identificación/contacto del responsable.

## Aclaración del mensaje de nombre y pruebas manuales

Entrega posterior preparada: Android 46176695557 e integración HTTP 46176695521 aprobaron el commit 28b1ba6cfd7f56bc531a1f25f5c9c26c9d84b5a2. Se reemplazaron APK/ZIP y procedencia en Descargas/Kora_Pruebas_0.3.0, preservando la entrega previa en Anterior_e8751da. SHA256 del ZIP verificado contra GitHub y manifiesto compilado comprobado; APK SHA256 1ea715a928f70318a1e70fd6cac361333c2f030397b6a12631341d06a8ecaa8c. Conserva versión 0.3.0-integration código 3, pero su certificado debug es distinto al previo, según bloques de firma APK v2. Guía local indica desinstalar solo Köra pruebas antes de instalar (se pierden preferencias y envío en memoria, no cuentas del servidor). No se desinstaló ni instaló desde Codex. La corrección aún requiere prueba física, no pendiente de compilación.

Verificación local del ajuste: flutter test completo aprobó 34 pruebas, con dos capturas opcionales omitidas; flutter analyze sin incidencias, formato Dart correcto y git diff --check sin incidencias.

Seguimiento: Julian informa que el error de nombre persiste incluso tras corregir y volver a pulsar con consentimiento desmarcado. La prueba automatizada reproduce la persistencia al editar, antes de reenviar. Se activa revalidación tras interacción únicamente después del primer intento; una prueba comprueba que María@Prueba falla, María Ñúñez 2 elimina el error al editar y al reenviar, y el consentimiento sigue siendo obligatorio. No se atribuye reproducción automatizada del caso de persistencia tras reenviar en la APK antigua ni prueba física de la corrección. Incorporación a APK y repetición en Redmi pendientes.

Julian confirma en Redmi que el registro bloquea celular repetido con otro correo, ausencia de consentimiento o nombre, edad inferior a 18, contraseña sin categorías o con 11 caracteres y formatos inválidos de correo/celular. Confirma los mensajes de contraseña y contactos. Son reportes manuales; no se atribuye consulta de persistencia adicional ni cierre de RF01/F2.

El caso María@Prueba muestra un error insuficientemente explícito. Se aclara RegistrationMessages.name: «Usa hasta 100 caracteres: letras (con tildes y ñ), números y espacios. No se permiten símbolos ni caracteres especiales.». Se reutiliza para validación local y DISPLAY_NAME_INVALID del servidor; reglas y contrato no cambian. El cambio de texto aún no está en la APK instalada: falta incorporarlo a la siguiente compilación y revisar legibilidad en teléfono. Se conserva el pendiente de consolidación Word y su inspección visual.

## Estado vigente de APP03

Registro móvil HTTP v2 implementado para entorno sintético, con APK 0.3.0+3 descargada en Descargas/Kora_Pruebas_0.3.0. CI: 33 pruebas Flutter y APK, HTTP real con rol limitado y 89 pruebas backend aprobadas. Neon migrado a 0002, cero cuentas y registro real cerrado. WSL 3.0.5 y Docker Desktop 4.100.1 instalados; base, API y transporte Dart verificados localmente. ADB 37.0.3 instalado; falta prueba Redmi por USB; no hay sesión o aprobación de conductora, revisión de John o cierre de fase. Guía INTEGRACION_MOVIL.md y evidencias APP03_EVIDENCIA_INTEGRACION.json/APP03_APK_PROCEDENCIA.json. Word candidatos no publicados por falta de LibreOffice para render.

## Antecedentes de implementación

## Base vigente
Entrega tentativa del sistema completo 14/01/2027. Julian en móvil, John en web y ambos en backend; unas 30 h por persona a la semana. Presupuesto de referencia del documento principal. Fechas, capacidad y financiación no son compromisos nuevos ni aprobación académica.

## Avance real
apps/mobile es una aplicación Flutter Android inicializada: Inicio premium, Viajes sin datos, Perfil y Apariencia. APP01 permite seis acentos y RGB personalizado, cancelar, restaurar y recuperar preferencia local; errores y escrituras rápidas controlados. Premium elegido por el usuario; Órbita es composición de implementación. Ver [MOVIL_APARIENCIA.md](MOVIL_APARIENCIA.md).

F0 continúa en curso. APP01 es preparación independiente; no cierra F1 ni F2. No hay backend o web ejecutables, cuentas, biometría, GPS, viajes reales ni alertas. Los contratos continúan como diseños parciales. El dibujo del inicio no es ubicación ni mapa operativo. No se muestran verificaciones simuladas. Los dobles de almacenamiento existen solo en test.

## Evidencia local de APP01
Flutter 3.50.1, Dart 3.14.0. Análisis estático sin incidencias y doce pruebas locales aprobadas, incluida captura visual; la prueba opcional de captura se omite en CI. Cubren preferencia tras recrear controlador, lectura/escritura fallidas, selecciones rápidas, cancelación, restauración, color global, contraste de colores y texto al doble de tamaño. Capturas Flutter revisadas por separado del prototipo HTML. No equivalen a ejecución Android física.

Flutter preparado fuera del repositorio. Android SDK no está instalado localmente; no se construyó ni ejecutó APK en este equipo. Workflow Android añadido para analizar, probar y generar APK debug en GitHub, con resultado aprobado según la evidencia siguiente. Instalación en teléfono, plugin tras cierre real, TalkBack y rendimiento están pendientes. Los Word 01, 02 y 03 incorporan CAM-2026-007 y quedaron revisados visualmente.

Se refrescaron la clasificación de dependencias del lock y el formato bajo Dart 3.14 tras la primera comprobación Linux; no cambia el comportamiento de APP01. Los tres Word quedaron renderizados e inspeccionados: 10, 6 y 8 páginas. El dispositivo indicado para la prueba física es Redmi Note 15 Pro con Android 16, aún no probado.

## Evidencia Android en GitHub
La [ejecución 45472492695](https://github.com/0kamiTori/Kora/actions/runs/45472492695) aprobó formato, análisis, once pruebas y compilación APK debug del commit 48033679a135fa27752217ab6841a2103cc70e0a. Artefacto kora-android-debug, ID 14958721383. Compilación y pruebas de widgets no equivalen a instalación o pruebas instrumentadas Android. La aceptación física sigue pendiente.

## Próxima tarea verificable
Cerrar los pendientes de RF01_REGISTRO.md y completar el contrato de registro, con implementador y revisor del backend antes del código funcional. La primera entrega académica es registro y aprobación; la biometría se desarrolla e integra en segunda entrega. Web y API compartida siguen pendientes; no crear fuentes de identidad separadas por cliente. No se habilitan viajes operativos en el primer avance.

## Antecedentes
Las cinco propuestas y el HTML se conservan en Diseno, como exploración anterior. Las evidencias documentales CAM005 y diseño CAM006 se conservan en Git y Word; no se atribuyen al funcionamiento del producto. Ver [decisiones](DECISIONES.md), [plan](PLAN_MOVIL.md) y [pendientes](PENDIENTES.md).

## Acuerdos y prueba reportada el 26 de noviembre

RF01_REGISTRO.md contiene las reglas acordadas y mensajes; son requisitos, no funciones implementadas. La primera entrega se divide de la biometría sin reducir el sistema final ni alterar fechas o presupuesto. El usuario reporta que la primera APK funciona correctamente en Redmi Note 15 Pro con Android 16; falta evidencia por caso de persistencia, accesibilidad y rendimiento. Las referencias anteriores a prueba física pendiente se refieren a esas verificaciones específicas, no a ausencia de toda prueba del usuario. Ninguna fase se cierra.

## Sincronización Word pendiente

CAM-2026-008 queda registrado en los documentos de texto. Las versiones actualizadas de Word 01/02/03 están preparadas localmente, pero el renderizador no dispone de LibreOffice y Word no completó la exportación a PDF. Se preservan los Word vigentes anteriores hasta renderizar e inspeccionar las nuevas versiones; no declarar completa la sincronización documental ni publicar candidatos sin revisión.

## Pantallas APP02

27/11/2026 · revisión documental 0.11 · CAM-2026-011. Flutter 0.2.0+2 añade registro, solicitud, estado y apelaciones desde Perfil con apariencia premium configurable. Validaciones locales y modelo de revisión separado de widgets; nueve pruebas nuevas, 20 funcionales aprobadas en total y análisis limpio. Las capturas son de widgets con escenarios de prueba, no decisiones reales. No hay alta, envío de solicitud, historial o revisión administrativa funcionales. Documentos y biometría siguen aplazados. El plazo de 30 días se presenta con fecha y permiso de servidor, aún no implementado. [Guía de pantallas](PANTALLAS_REGISTRO.md).

La verificación Word vuelve a fallar incluso con un documento de control de un párrafo. Los Word vigentes siguen preservados; candidatos CAM008 y CAM009 preparados localmente sin publicación hasta renderizar e inspeccionar. No atribuir este límite a un bloqueo del usuario. La próxima historia funcional necesita contrato y backend compartidos; APP02 no cierra RF01, RF02 ni ninguna fase.

## Evidencia remota y entrega APP02

La ejecución Android 45910392743 aprobó formato, análisis, 20 pruebas y APK debug del commit b6da6476a0dcf897ba2cc266c86b928a009f59fd. Artefacto 15160225624, versión 0.2.0+2, descargado y verificado. Guía y procedencia en PANTALLAS_REGISTRO.md. Instalación física de APP02 y backend pendientes. README, AGENTS, COMPONENTES y GUIA_CODEX incorporan el contexto nuevo. Se preservan los Word vigentes por el fallo de render documentado.

## Primer paso funcional de registro y reporte APP02

CAM-2026-010. Contrato v2 de política y alta preparado en CONTRATO_REGISTRO.md y Contratos/registration-v2.openapi.json, con migración que conserva v1. 49 comprobaciones de esquema y referencias pasan localmente. No hay API, conexión Neon o cuentas funcionales, y no se modifica código Flutter. Julian se declara responsable; el consentimiento aprobado y los contactos siguen pendientes; el contrato mantiene deshabilitado el registro real en esa situación. Próxima historia: revisión técnica, asignación de implementador/revisor y API con migraciones y pruebas REG01–REG11.

El usuario reporta revisión correcta de APP02 en su teléfono con tirones. PRUEBA_APP02.md registra evidencia declarada y PERF01 pendiente; no se atribuye rendimiento medido ni corrección futura automática. Las referencias anteriores a instalación física pendiente describen el momento de entrega o el checklist específico, no ausencia de esta prueba general.

Word: candidatos CAM010 preparados localmente; se preservan los vigentes por el fallo de render ya documentado. No se vuelven a declarar sincronizados ni se cierra fase.

## Responsable declarado y material de pruebas

El usuario designa a Julian Hernando Perez Villamizar como responsable del tratamiento. CONSENTIMIENTO_CUENTA_BORRADOR.md es una propuesta para revisión, con contacto, conservación y condiciones operativas aún por completar; no una autorización legal o institucional aprobada. Se conserva registro real deshabilitado. DATOS_PRUEBA_REGISTRO.md explica 12 escenarios sintéticos, sin envíos o cuentas reales; su forma y los 49 ejemplos de esquema pasan localmente.

La ejecución inicial de CI 45940413728 falló al interpretar YAML por el comando de instalación. Se corrigió con bloque multilínea y comprobación de sintaxis local; la ejecución corregida 45941147338 del commit ba5c7bd984fe9cf6e702b58d125a3dee9b91b440 terminó correctamente: verificación inicial, 49 ejemplos y forma de 12 escenarios sintéticos. No ejecutó backend ni pruebas de negocio. No se realizan cambios Flutter o despliegue. Word candidatos actualizados localmente con esta declaración y borrador; vigentes sin sustituir por el bloqueo conocido de render.

## Base API01

27/11/2026 · CAM-2026-011. services/api contiene FastAPI ejecutable, configuración sin secretos, salud y preparación PostgreSQL/PostGIS, política de registro cerrada y migración de seis tablas compartidas. Guía: BASE_API.md. La aplicación no crea tablas al arrancar ni carga cuentas o textos aprobados de ejemplo. POST /api/v2/accounts responde REGISTRATION_DISABLED; no hay alta, acceso, revisión o conexión móvil implementados.

Python 3.12.16 aislado con uv, dependencias y lock fijados. Localmente: análisis y formato sin incidencias; 13 pruebas aprobadas y 15 de persistencia omitidas por falta de PostgreSQL/Docker local. Workflow API PostgreSQL checks preparado con base PostGIS real y guardas de entorno, pendiente de resultado remoto al registrar este cambio. No se usa SQLite para sustituir esa evidencia ni se realizan consultas a Neon.

Revisión de John y fase F2 pendientes. Los Word reciben candidato CAM011 local sin sustituir los vigentes hasta resolver el fallo de render. PERF01 y consentimiento final/contactos continúan pendientes.

## Evidencia PostgreSQL confirmada

La [ejecución 46066007419](https://github.com/0kamiTori/Kora/actions/runs/46066007419) del commit 54dcb4fca50f98ead7bd8cda3ed90e5a823dba46 terminó correctamente. El job postgres aprobó sincronización del lock, análisis, formato y **28 pruebas sin omisiones**, incluidas las 15 de PostgreSQL/PostGIS real. La suite ejecutó el ciclo de migración y comprobación de deriva, salud preparada, concurrencia de contactos y protección de consentimiento/recibos. La [comprobación documental 46066007221](https://github.com/0kamiTori/Kora/actions/runs/46066007221) también aprobó.

[Procedencia de la evidencia](API01_EVIDENCIA_CI.json). Esto verifica API01 sobre una base efímera de CI, no una conexión a Neon ni el alta funcional REG01–REG11. Las menciones anteriores a CI pendiente describen la preparación previa a este resultado. La revisión humana, consentimiento y Word siguen pendientes; no se cierra F2.

## Preparación Neon DB01

27/11/2026 · DB01 · CAM-2026-012. Base separada kora_dev creada en la misma rama Neon, sin alterar tablas de neondb. PostgreSQL 18.7/PostGIS 3.6.4, revisión 0001_api_base, seis tablas vacías y comprobación Alembic sin deriva. Conexiones locales separadas: pooler con rol de ejecución nuevo y directo con propietario para migraciones. TLS cliente verificado; credenciales solo en .env ignorado. /health/ready responde 200 desde comprobación HTTP en proceso; registro sigue deshabilitado y POST devuelve 503. No se ejecutó la suite destructiva contra Neon ni se desplegó API o conectó la APK. La suite completa anterior sigue limitada a PostgreSQL 16 de CI. Rotación de contraseña propietaria, revisión de John, consentimiento/contactos y revisión visual Word pendientes. Guía en NEON_DESARROLLO.md y evidencia saneada en DB01_EVIDENCIA_NEON.json. No se cierra fase ni se cambian presupuesto, fechas o capacidad.

## Verificación tras actualización de credencial

27/11/2026 · Seguimiento DB01/CAM-2026-012. Julian informa actualización de la contraseña propietaria en el .env local. Se verificó conexión directa a kora_dev con neondb_owner, TLS cliente y revisión 0001_api_base; la credencial separada de ejecución sigue preparada. No se consultó con la contraseña anterior, por lo que su revocación no se presenta como prueba independiente. Sustituye el pendiente de actualización local de contraseña indicado anteriormente. Registro y datos reales siguen deshabilitados; revisión de John y Word pendientes.

## Alta de pruebas API02

27/11/2026 · API02 · CAM-2026-013. Alta transaccional v2 implementada para pruebas sintéticas en PostgreSQL local kora_test_*, con validaciones, Argon2id, rol pasajera, consentimiento aprobado de prueba, contactos únicos y reintento HMAC/UUID. Respuesta 201 solo después de confirmar la transacción; clave en curso/conflictiva/vencida controlada y reproducción antes de política nueva. Sin cambio de esquema o datos Neon; aplicación y entornos no sintéticos mantienen registro cerrado. 51 pruebas locales aprobadas y 32 PostgreSQL previstas (31 omitidas en ejecución local anterior; un caso de bloqueo añadido después); CI pendiente. Incidentes saneados en bandeja local independiente de base, aviso real pendiente de canal. No hay sesiones, APK conectada, aprobación funcional o cierre de RF01/F2. Implementación asistida para Julian; revisión de John pendiente. Guía REGISTRO_BACKEND.md. Word candidatos locales pendientes de render; PERF01, consentimiento/contactos y entrega administrativa siguen pendientes.

## Evidencia de API02 confirmada

La [ejecución 46085546369](https://github.com/0kamiTori/Kora/actions/runs/46085546369), commit 3144c0cf42850ab6b0951cb87b734103e4d13398, aprobó sincronización del lock, Ruff y **83 pruebas sin omisiones**: 51 sin PostgreSQL y 32 de PostgreSQL/PostGIS. De estas últimas, 17 verifican el alta, incluyendo REG01–REG11 y los doce escenarios SYN. Foundation 46085546378 también aprobó. [Evidencia](API02_EVIDENCIA_CI.json).

Comprobación posterior con la configuración local de Neon: seis tablas conservadas, cero cuentas, preparación 200, política cerrada y POST 503; no se escribieron datos de prueba. La evidencia funcional de alta corresponde al contenedor de CI, no a un registro habilitado en Neon o a una APK conectada. No hay envío administrativo real: la bandeja sigue pendiente de canal. Revisión de John, consentimiento/contactos y Word pendientes. Los Word CAM013 se prepararon localmente, pero el renderizador confirmó que falta LibreOffice; se conservan los vigentes sin publicar candidatos. No se cierra fase.

## Integración móvil APP03

27/11/2026 · APP03 · CAM-2026-014. Android 0.3.0+3 conecta política y alta v2 mediante Dio 5.11.1, con consentimiento explícito del servidor, errores saneados, doble pulsación controlada y envío incierto conservado solo en memoria para reintentar con igual clave. Cuenta creada únicamente tras 201 válido. Se conserva premium/color y no se concede sesión o aprobación de conductora. Configuración y preparador local separan kora_test_mobile de Neon y requieren los controles sintéticos de API02; sin cambios al contrato o esquema. Guía INTEGRACION_MOVIL.md. Pruebas locales: 33 Flutter aprobadas y dos capturas omitidas; backend 57 aprobadas y 32 PostgreSQL omitidas. CI de HTTP real, backend y APK pendiente. No hay prueba física nueva o cierre de fase. Implementación asistida para Julian; revisión de John pendiente. Word candidatos sujetos a render; PERF01, consentimiento real y entrega de incidentes siguen pendientes.

Primera CI de APP03: backend y Foundation aprobaron, pero la APK falló por conflicto de etiqueta del manifiesto y la comunicación HTTP no completó el flujo. Se añade reemplazo explícito de etiqueta y se retira FOR SHARE de la lectura del catálogo, que exigía UPDATE al rol de ejecución de solo lectura. La aprobación se valida en servidor y en el trigger de aceptación; no se afirma bloqueo de retiros concurrentes. Se vuelve a ejecutar CI antes de aceptar.

El trigger de API01 también usaba FOR SHARE con privilegios del invocador. APP03 incorpora 0002_consent_guard para preservar ese bloqueo bajo función definidora estrecha y search_path fijo, sin conceder escritura del catálogo a runtime. CI debe verificar migración y flujo con rol limitado. La revisión vigente pasa a 0002 y Neon requiere el upgrade no destructivo después de validar CI; no se insertará consentimiento o cuentas de prueba allí.

## Evidencia confirmada y límite local de APP03

La [compilación Android 46096349372](https://github.com/0kamiTori/Kora/actions/runs/46096349372) del cliente e8751da93874ca9fd29ec9a12bc433650eed1a7d aprobó análisis, 33 pruebas y APK debug, con dos capturas opcionales omitidas. Artefacto 15243721476 descargado y SHA256 del ZIP verificado contra GitHub; manifiesto compilado comprobado: dev.kora.kora_mobile.integration, versión 0.3.0-integration código 3, Köra pruebas, actividad correcta, Internet y HTTP global deshabilitado. Archivo en Descargas/Kora_Pruebas_0.3.0.

La [integración HTTP 46097071717](https://github.com/0kamiTori/Kora/actions/runs/46097071717) y [backend 46097071773](https://github.com/0kamiTori/Kora/actions/runs/46097071773), código 0aee48be6890cdd5835b2e6a8b34adc845ce721c, aprobaron comunicación Dart/Dio con FastAPI y PostgreSQL real usando rol limitado y 89 pruebas sin omisiones. El alta confirmó, el reintento recuperó el mismo UUID y contactos duplicados fueron rechazados. El cliente Dart no cambia respecto de la APK citada; la corrección posterior afecta el trigger del servidor. Foundation 46097071723 aprobó.

Neon se actualizó de forma no destructiva a 0002_consent_guard y pasó check sin deriva. Conserva cero cuentas y registro cerrado (política false, POST 503, salud preparada 200). Se verificaron función definidora con search_path fijo y EXECUTE concedido al rol existente, sin UPDATE del catálogo. No se insertaron políticas o cuentas ficticias en Neon. Los textos previos sobre revisión 0001 o migración pendiente son antecedentes de esta corrección.

En Windows se instaló Platform Tools 37.0.3 y se verificó adb; no hay teléfono conectado. Docker 4.100.1 se descargó, comprobó SHA256 y pasó WinVerifyTrust (0), pero su instalación por usuario terminó con código 1 porque VirtualMachinePlatform está deshabilitada. WSL rechazó la instalación sin administrador y las elevaciones desde Codex no iniciaron el proceso. Se necesita ejecutar el preparador en una terminal administradora y reiniciar si Windows lo requiere; no se reinició el equipo. El entorno no está ejecutándose localmente y no hay prueba física nueva.

Tres capturas de widgets con dobles sintéticos se revisaron visualmente; no son capturas del Redmi ni cuentas de participantes. La prueba física, revisión de John, consentimiento/contactos finales, canal administrativo y PERF01 siguen pendientes. No se cierra RF01/F2. Evidencias en APP03_EVIDENCIA_INTEGRACION.json y APP03_APK_PROCEDENCIA.json. Word CAM014 candidatos locales sin publicación hasta render e inspección.

## Entorno local verificado el 28 de noviembre

28/11/2026 · CAM-2026-015 · Seguimiento local de APP03. WSL 3.0.5 y VirtualMachinePlatform ya están habilitados, con hipervisor activo. Se reinstaló Docker Desktop 4.100.1 por usuario con código 0 y se verificó motor Linux 29.9.3. La sesión anterior no encontraba docker-credential-desktop; Find-Docker ahora añade el directorio del ejecutable al PATH de su propio proceso, sin cambiar PATH global.

scripts/integration.ps1 Start creó el entorno local, aplicó 0001/0002 y comprobó ausencia de deriva. API en 127.0.0.1:8000 y base kora_test_mobile listas, con credencial limitada y consentimiento test-mobile-account-v1. El transporte Dart/Dio ejecutó HTTP real en Windows: alta sintética, mismo UUID al reintentar y rechazo del contacto duplicado. Se conserva una cuenta ficticia y un recibo, solo rol pasajera y catálogo de consentimiento sin UPDATE. No se usó Neon para esta comprobación.

La instalación y ejecución local ya no están pendientes. ADB no detectó teléfono: falta conectar/autorizar el Redmi y probar la APK física. La guía usa ahora +57 3115550100, válido y libre al comprobar, porque +57 3015550100 quedó utilizado por el smoke local. No enviar SMS ni usar datos reales. El registro real, inicio de sesión, aprobación, canal administrativo y PERF01 continúan pendientes. No se cierra fase ni se atribuye revisión de John. Evidencia: APP03_EVIDENCIA_LOCAL_2026-11-28.json.

Registro Word CAM015 preparado en .qa/local-app03/03_Registro_control_cambios-CAM015-pendiente-revision.docx. El renderizador sigue sin LibreOffice, por lo que se conserva el Word publicado anterior hasta inspeccionar el candidato. Este pendiente documental no invalida la prueba local de Docker/API, y no se declara sincronización Word completada.

28/11/2026 · Seguimiento CAM-2026-015: teléfono autorizado por ADB, redirección USB tcp:8000 configurada y APK dev.kora.kora_mobile.integration 0.3.0-integration iniciada con proceso activo. Android 16, código de modelo 25100RA69G; no se guarda número de serie. API local responde 200 preparada. Falta comprobar la carga del consentimiento y el registro desde la interfaz del teléfono; no se atribuye todavía prueba física del alta completa.

## Alta válida reportada desde Redmi

28/11/2026 · Seguimiento CAM-2026-015. El usuario confirma que el Redmi mostró Cuenta creada al registrar los datos sintéticos indicados. Una consulta de solo lectura a kora_test_mobile verificó una cuenta coincidente, credencial con hash Argon2id, únicamente rol pasajera, aceptación positiva de test-mobile-account-v1 y un recibo de idempotencia. Teléfono normalizado coincidente. No se publican hash, contraseña o identificador de cuenta.

La carga del consentimiento y el alta válida desde el teléfono quedan comprobadas mediante reporte del usuario más persistencia verificada; no se presenta como automatización de UI Android. Duplicados, desconexión/reintento y cambio de consentimiento en teléfono siguen pendientes, aunque cuenten con pruebas automatizadas separadas. No acredita sesión, habilitación de conductora, datos reales o cierre de fase. Evidencia: APP03_REGISTRO_FISICO_2026-11-28.json.

28/11/2026 · El usuario confirma rechazo de contactos repetidos con el mensaje literal Este correo o número no está disponible. Se verificó que la base local conserva dos cuentas en total (smoke y prueba física) y una sola con el teléfono original. No aumentó el número de cuentas. El caso repitió correo y celular juntos; aún no demuestra cada unicidad por separado. Se prepara la siguiente prueba con el mismo correo original y el teléfono ficticio +57 3205550100, válido por biblioteca y libre al comprobar. Sin datos reales o cierre de fase.

28/11/2026 · Prueba física de correo único aislado: el usuario confirma el mensaje de contacto no disponible al conservar su correo registrado y cambiar el celular a uno válido y libre. La consulta local mantiene dos cuentas; el celular alternativo sigue sin cuenta asociada. Queda comprobado este caso por reporte del usuario y consulta de persistencia. Siguiente caso: correo nuevo registro02@kora.example.invalid (libre al comprobar) y teléfono original. Recuperación por desconexión y cambio de consentimiento físicos pendientes; sin cierre de fase.

## Recuperación física tras respuesta perdida

28/11/2026 · APP03 / CAM-2026-015. Julian confirma corrección dinámica de errores de nombre, contraseña, correo, celular/código y consentimiento; límites de 100 caracteres, solo espacios, fechas futuras/imposibles y edad exacta, contraseña válida de 12 caracteres y categorías faltantes separadas. Son reportes manuales en Redmi de la APK del commit 28b1ba6, sin atribuir consultas de persistencia a cada validación.

Prueba controlada de respuesta perdida: un intermediario temporal en loopback, limitado a integración sintética local, recibió 201 del POST y cortó la primera respuesta. El teléfono mostró advertencia de resultado incierto y Reintentar el mismo envío. Julian confirmó Cuenta creada al reintentar. El intermediario verificó igual clave/cuerpo y misma respuesta 201, incluida la cuenta. Consulta de solo lectura: cuentas totales de 2 a 3, exactamente una cuenta coincidente con una credencial, un consentimiento y un recibo, únicamente rol pasajera. No hubo cuenta adicional por el reintento. El intermediario terminó y restauró USB tcp:8000 a API 8000; no se usó Neon ni se registraron cuerpos, claves o contraseña.

No confundir con la desconexión anterior: falló el GET previo de política, antes de preparar el POST, por lo que los campos editables y el botón original eran esperables. La prueba física actual acredita respuesta perdida y recuperación; Julian confirmó posteriormente que los campos quedaron bloqueados durante el envío incierto. Cambio de versión de consentimiento, revisión humana y pendientes operativos continúan. No se cierra RF01/F2 ni se acredita sesión, aprobación o datos reales. Evidencia en APP03_REGISTRO_FISICO_2026-11-28.json; consolidación Word e inspección visual siguen pendientes.

## Portal web, API del portal y base única

28/11/2026 · CAM-2026-017. Implementación asistida para John; revisión de Julian pendiente. Rama codex/base-compartida-web-movil, que fusiona codex/consentimiento-cuenta-neon.

**Portal y su API.** apps/admin-web contiene el portal (sesión, panel, conductoras, viajes, alertas, parámetros, auditoría, solicitudes de datos y seguimiento público). services/admin-api es la API que lo atiende: FastAPI con psycopg y scripts SQL en services/admin-api/db, tablas en el esquema public. No sigue los contratos de Documentación/Contratos y es distinta de services/api; conviven como dos servicios sobre una misma base hasta decidir su convergencia (P12).

**Dato compartido entre app y web.** La pantalla Cuentas de la app lee kora.accounts, las cuentas que crea el alta v2. Permiso accounts:view: administración general ve todas con correo y celular enmascarados; verificación ve solo quienes indicaron que quieren conducir; operación ve todas sin contacto; auditoría no tiene acceso. Reparto propuesto, sin respaldo del SRS.

**Bases Neon.** Había dos proyectos Neon distintos: el que aloja kora_dev (DB01) y el que usa el portal desde el 24/11 (base neondb, 26 tablas en public, cuatro usuarios administrativos sintéticos). Por indicación de John se aplicaron 0001_api_base y 0002_consent_guard en la base del portal: esquema kora con seis tablas vacías, PostGIS y kora_alembic_version; migrate check sin deriva. También 003_cuentas_app.sql. No se insertaron cuentas ni versiones de consentimiento. John rotó la contraseña propietaria e informa que Julian ya apunta su configuración a esta base; esto último no se verificó desde este equipo. kora_dev no se tocó.

**Comprobado con esa base.** services/api: preparación 200, política con registro deshabilitado y POST de cuentas 503. services/admin-api: inicio de sesión administrativo y GET /app-accounts 200 con lista vacía. Ambas en proceso y con el rol propietario; no hay rol de ejecución separado en esa base. services/api se ejecutó con Python 3.11, fuera de su versión soportada 3.12.

**Lo que sigue sin existir.** Ninguna cuenta puede crearse desde la app en Neon: el alta solo funciona en modo sintético local, y la aprobación del contenido del consentimiento (CAM-2026-016) no la habilita. Por eso la pantalla nueva está vacía con datos remotos; se verificó con datos sintéticos en una base desechable y con el adaptador simulado del portal. Sin inicio de sesión móvil, solicitud de conductora, viajes ni alertas desde la app. Usar esta base para un piloto requiere la historia de alta remota descrita en CONSENTIMIENTO_NEON_PREPARACION.md.

**Compatibilidad con el registro v2.** Julian revisó la rama y señaló tres diferencias; se corrigen en services/admin-api conservando el registro v2 como fuente única. Las rutas /api/v1/mobile solo se montan con APP_ENV=test: fuera de las pruebas el servicio no crea cuentas y public.accounts permanece vacía. La regla de contraseña es la de v2, 12 caracteres con mayúscula, minúscula, número y carácter especial, para usuarios administrativos nuevos y para el doble. El doble ya no exige consentir ubicación ni biometría al crear la cuenta; la referencia biométrica y el enlace compartido conservan su comprobación propia. Once pruebas locales de admin-api aprobadas en PostgreSQL 18 desechable; arranque comprobado con APP_ENV=local sin rutas móviles. Consecuencia: conductoras, viajes y alertas del portal solo reciben datos del doble de prueba hasta que esas historias existan en services/api. Los cuatro usuarios administrativos sintéticos de la base Neon conservan una contraseña anterior a la regla y deben sustituirse.

## Traspaso de desarrollo a Claude Code

30/11/2026. Preparado el traspaso documental sobre la rama de integración con el portal en cc6925c. Incluye la guía de continuidad, RAID, arranque del CLI y procedencia del APK local. El punto de partida conserva los estados de implementación y las fechas de planificación.

## WEB01: alta v2 visible en el portal por rol

01/12/2026 · WEB01. Implementación asistida para John en la rama codex/web01-alta-visible-portal; revisión de Julian pendiente. Atiende la primera historia propuesta en TRASPASO_CLAUDE.md y el supuesto A3 del RAID.

**Qué cambió.** La prueba de services/admin-api ya no escribe a mano el esquema kora. Ejecuta, con el intérprete de services/api y sin leer ningún .env, las migraciones 0001 y 0002, publica un consentimiento sintético test-web01-account-v1 y crea las cuentas con POST /api/v2/accounts en modo synthetic_test. Después consulta GET /api/v1/app-accounts con los cuatro roles. services/api no se modificó. La lectura queda auditada con accounts.viewed (script 004) y se propone el rol kora_portal_lectura (db/permisos/kora_lectura.sql).

**Comprobado en este equipo**, en PostgreSQL 16 con PostGIS 3.7 de Docker, base local desechable kora_test_admin: 12 pruebas de admin-api aprobadas en dos pasadas consecutivas sobre la misma base. Un envío produce una cuenta; el reintento con la misma clave devuelve el mismo identificador. Administración ve todas con contacto enmascarado, verificación solo intención de conducir, operación sin contacto, auditoría 403. Ninguna respuesta ni la bitácora contienen el correo o el celular completos. public.accounts no cambia. El rol de lectura ejecuta la consulta del portal y recibe permiso denegado al insertar, actualizar o borrar en kora y al leer credenciales o el catálogo de consentimiento. Además: 89 pruebas de services/api sin omisiones con Python 3.12.16; portal con typecheck, lint, 23 unitarias y 24 E2E; Flutter 3.50.1 con análisis limpio y 34 pruebas.

**Lo que no acredita.** La pantalla se probó con el adaptador simulado, no con las dos API levantadas por HTTP. No hubo prueba desde Android en este equipo. El rol de lectura se verificó con SET ROLE; services/admin-api sigue conectándose con un único rol y no se cambió ningún permiso en Neon. El workflow admin.yml aprobó en GitHub la ejecución 46695330301 del commit 901802b, con los jobs admin-api y admin-web; Foundation 46695330194 también aprobó. El reparto de accounts:view por rol sigue siendo propuesta sin respaldo del SRS. No se usó Neon ni datos reales; el alta real sigue cerrada; no se cierra RF01, F2 ni ninguna fase. Word no actualizados.

**Entorno.** uv 0.13.10, Python 3.12.16, Docker 29.10.1, Flutter 3.50.1 con Dart 3.14.0, Android SDK 36 con herramientas de línea de comandos, licencias aceptadas por indicación de John, NDK 28.2.13676358 y CMake 3.22.1. flutter build apk --debug con la configuración sintética local compiló app-debug.apk en este equipo; no se instaló en ningún teléfono. scripts/integration.ps1 depende de rtk, que no está instalado aquí; se ejecutan los comandos subyacentes.

## WEB01 aplicado en la base compartida y usuarios administrativos

01/12/2026. John confirmó la revisión de WEB01 (prueba cruzada, reparto por rol y rol de lectura) y autorizó unir a main y cambiar los usuarios administrativos.

**Qué cambió.** En la base compartida de Neon se aplicaron 004_auditoria_cuentas_app.sql (python -m app.cli init-db) y db/permisos/kora_lectura.sql. Se añadió el comando retire-pilot y seed-pilot quedó limitado a bases locales. En Neon se crearon cuatro personas administradoras con create-admin (administración, operación, verificación y auditoría, dominio kora.internal) y se retiraron los cuatro usuarios @piloto.test. Las contraseñas nuevas se entregaron a John fuera del repositorio.

**Comprobado.** Consulta posterior a la base: schema_migrations con 001 a 004; rol kora_portal_lectura sin inicio de sesión, con SELECT únicamente sobre kora.accounts y kora.account_roles. Con la aplicación en proceso contra Neon: 401 para el usuario de prueba retirado, inicio de sesión de los cuatro usuarios nuevos, GET /api/v1/app-accounts 200 para administración, operación y verificación (lista vacía) y 403 para auditoría, y entradas accounts.viewed en la bitácora. En PostGIS local desechable: 13 pruebas de admin-api aprobadas, incluida la del retiro.

**Lo que no acredita.** services/admin-api sigue conectándose a Neon con el rol propietario: el rol de lectura existe pero aún no limita esa conexión. No se probó con servidor HTTP ni con el portal en navegador contra Neon. kora.accounts está vacía porque el alta remota sigue cerrada; abrirla es la siguiente historia, a cargo de John. Los usuarios @piloto.test siguen existiendo en el adaptador simulado del portal y en las bases locales de prueba, que es su único uso. Ninguna fase cerrada; Word no actualizados.

## REM01: modo de alta de piloto cerrado con invitaciones

01/12/2026 · REM01. John asumió el alta remota y eligió la lista de correos invitados. Implementación asistida en main; revisión de Julian pendiente. Atiende los pasos 3 y 4 de CONSENTIMIENTO_NEON_PREPARACION.md solo en su parte de código.

**Qué cambió.** services/api admite REGISTRATION_MODE=pilot. RegistrationService.mode devuelve synthetic_test, pilot o nada según guardas separadas; main usa enabled. Migración 0003_pilot_invitations y modelo RegistrationInvitation. En modo pilot el alta busca la huella HMAC del correo con bloqueo de fila, exige invitación vigente y sin usar, y la marca consumida en la misma transacción de la cuenta. La política informa registration-v2-pilot. Comando kora_api.invitations para cargar invitaciones.

**Comprobado en este equipo**, en PostgreSQL 16 con PostGIS 3.7 de Docker, base local desechable: uv run --frozen pytest con 95 aprobadas y ruff sin hallazgos. Cubre cada guarda del modo pilot por separado, las combinaciones cruzadas con el modo sintético, alta con invitación, recuperación por idempotencia, rechazo de invitación usada, ausente o vencida, rechazo de correos reservados y el comando de invitaciones. Las 13 pruebas de admin-api siguen aprobando con la migración nueva.

**Lo que no acredita.** Ninguna alta real ni remota: el modo pilot no se ha ejecutado contra una base remota y en las pruebas de base se fuerza el modo. Neon sigue en 0002_consent_guard, sin invitaciones, sin versión real de consentimiento y con el alta cerrada; no se modificó. No hay rol de ejecución definido para la tabla nueva (necesita SELECT y UPDATE, sin INSERT ni DELETE). El límite de intentos sigue siendo por proceso y, detrás de un proxy, vería una sola dirección. No hay despliegue HTTPS ni política publicada. La respuesta a una persona no invitada es deliberadamente la de contacto no disponible; falta que Julian confirme ese mensaje en Android. Rotar REGISTRATION_HMAC_KEY anula las invitaciones pendientes.

## Migración 0003 y roles de ejecución en la base compartida

01/12/2026. Autorizado por John tras desplegar services/api y services/admin-api en Render (despliegue hecho por John; no verificado desde este equipo).

**Qué cambió.** Neon pasó de 0002_consent_guard a 0003_pilot_invitations. Se crearon los roles de inicio de sesión kora_api_app y kora_portal_app y se les aplicaron los scripts de permisos del repositorio. Las cadenas de conexión se escribieron en services/api/.env.render y services/admin-api/.env.render, fuera de Git.

**Comprobado.** migrate current y check; preparación lista con el rol nuevo de la API; el portal en proceso inicia, renueva y cierra sesión y lee sus módulos con el rol nuevo. Las operaciones fuera de permiso probadas devuelven permiso denegado. El listado de concesiones de ambos roles coincide con los scripts.

**Lo que no acredita.** Los servicios de Render no usan todavía estos roles. No se probaron escrituras operativas del portal con el rol nuevo en Neon, ni un alta con kora_api_app en remoto; ese flujo solo está probado en local con el propietario de la base desechable. Tras cada migración o script que cree tablas hay que repetir los scripts de permisos. init-db, create-admin, retire-pilot, las migraciones y la carga de invitaciones siguen requiriendo el propietario.

## Preparación del alta remota desde la app

02/12/2026. John pidió conectar la app con la base de Neon para crear cuentas visibles en el portal.

**Qué hay.** services/api está desplegada por John en Render con HTTPS, conectada a Neon con kora_api_app y en revisión 0003; comprobado desde este equipo con /health/ready y la política, que informa registro cerrado. El portal lee kora.accounts de la misma base. La app se compila contra esa API con KORA_API_BASE_URL. Existen los comandos para registrar la versión de consentimiento y cargar invitaciones.

**Qué falta para crear una cuenta desde el teléfono.** Autorización de Julian, responsable del tratamiento, para habilitar el registro; texto final del consentimiento con proveedores y región confirmados, y política publicada en una dirección accesible; registrar account-consent-v1 con el comando y el rol propietario; definir en Render APP_ENV=pilot, REGISTRATION_MODE=pilot, REGISTRATION_CONSENT_VERSION y REGISTRATION_HMAC_KEY; cargar las invitaciones con la misma clave; instalar la APK y probar primero con participantes ficticias. Nada de esto incluye biometría, que John dejó para después.

**Lo que no acredita.** Ninguna cuenta creada en Neon. La APK no se probó en un teléfono contra Render. El modo pilot no se ha ejecutado en remoto.

## Consentimiento account-consent-v1 registrado en Neon

02/12/2026. John informa la autorización de Julian para el registro del piloto, indica que Render está en Oregón y confirma los tres ajustes del texto.

**Qué cambió.** Consentimiento y política actualizados en el repositorio. Versión account-consent-v1 registrada en kora.consent_versions como aprobada e inmutable; huella 6b5e4240586d9a18e768910399dcf70fd01c056e91629fec71df4d30e99da427.

**Comprobado.** Consulta posterior a Neon: una versión, estado approved, 3733 caracteres, texto idéntico al del documento. 97 pruebas de services/api siguen aprobadas en local desde el cambio anterior; el código no cambió.

**Lo que no acredita.** El alta no está habilitada: REGISTRATION_MODE en Render sigue en disabled y no hay invitaciones. La región de Render no se comprobó desde este equipo. La autorización y las confirmaciones constan por indicación de John; falta la confirmación escrita de Julian y la actualización de su evidencia. El procedimiento de supresión manual, el canal de derechos y el de incidentes no se han ensayado. No existe entorno de piloto separado: el piloto usará la base compartida de desarrollo. Un cambio del texto exige publicar una versión nueva.
