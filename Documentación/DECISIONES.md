# Decisiones vigentes

## Aprobación del texto y diez puntos de conductora CON01 R2

04/12/2026 · CON01-R2. Julian declara «Apruebo el texto y confirmo los diez puntos». Quedan aprobados el texto de autorización separado para conductora y los diez puntos con las aclaraciones finales: revisores Julian/John con números completos, conservación aceptada, B1/B2/B3/C1/C2/C3 y licencias vigentes, automóviles desde 1990, sin un año de antigüedad o experiencia; máximo dos apelaciones y espera de 30 días tras rechazo definitivo. Autoriza la migración y las rutas de solicitud. Fuente, revisión y huella en AUTORIZACION_CONDUCTORA_APROBACION.json; SHA256 del texto aprobado 4273957f791f609c12c7c4e37ac4b1afd8c6c24a54499d8aa8449f46711908d2.

La revisión de contenido del responsable queda cerrada para esa versión; no se repite sin cambios materiales. Quedan pendientes publicación técnica del texto en kora.driver_authorization_versions, ampliación de política para datos de solicitud, permisos/migraciones/configuración y pruebas del flujo, incluida correspondencia de la espera tras rechazo definitivo. Este cambio no ejecuta esas operaciones ni acredita autorización individual de participantes o aprobación institucional. Sin escrituras remotas, cambios de account-consent-v1, APK nueva, viajes o cierre de fase. La aprobación documental se distingue de una versión ya operativa en Neon; Word sigue pendiente de actualización verificada.


## Año modelo mínimo de 1990 CON01 R1

04/12/2026 · CON01-R1. Decisión definitiva de Julian: automóviles modelo 1990 en adelante, licencias B1/B2/B3/C1/C2/C3 vigentes y ninguna exigencia de un año de experiencia o antigüedad. Reemplaza las dos interpretaciones anteriores del año mínimo. API y formulario ya cumplen el límite inferior 1990; se retiró el cambio experimental que limitaba al año actual menos uno. Solo se añade una prueba de regresión del límite y se actualiza documentación; sin cambios de código de producto, contratos, migraciones, Neon o despliegues.

Se registran revisión por Julian o John con números completos y aceptación de la conservación propuesta. No se infiere confirmación de los diez puntos ni aprobación del texto final de autorización. El envío continúa sujeto a autorización propia aprobada/configurada. Sin APK nueva, datos reales, cambios de presupuesto/fechas o cierre de fase. Evidencia: CONDUCTORA_DECISIONES_2026-12-04.json. Word del registro sigue pendiente de actualización y revisión visual.


## DEC69 Respaldo documental y operación del piloto

02/12/2026 · DOC26. Actualización del respaldo y preparación operativa del piloto. Los seis puntos pedidos a Julian (apertura de cuenta por invitación, texto final, condiciones de Neon/Render, atención/supresión manual, base de desarrollo compartida y respuesta genérica a no invitadas) quedan como solicitud pendiente en CONFIRMACION_RESPONSABLE_PILOTO.md y CONSENTIMIENTO_APROBACION.json. No se sustituye la aprobación del 28/11 ni se inventa una respuesta nueva de Julian. La confirmación es respaldo documental, no una bandera o nueva guarda técnica.

El código de REM01 y la respuesta CONTACT_NOT_AVAILABLE ya existen en main. OPERACION_PILOTO_CERRADO.md separa cuatro bloques: Render para registro/invitaciones, Render para portal, Vercel y APK/prueba física. Son tareas por verificar o ejecutar, no resultados de esta actualización. Se conservó el cuerpo de account-consent-v1 con SHA256 6b5e4240586d9a18e768910399dcf70fd01c056e91629fec71df4d30e99da427; no se reescribió el consentimiento inmutable ni se accedió a Neon, Render, Vercel o al teléfono. La documentación declara la base compartida como situación actual y pide respaldo para usarla en piloto; no crea aislamiento ni informa una aceptación ya recibida. Sin datos reales, cambios de contratos, código de producto, presupuesto, calendario o cierre de fase. Word del registro de cambios continúa pendiente de actualización verificada.


## Consentimiento de cuenta CAM 2026 016

DEC65 · Julian solicita dejar preparado el consentimiento para un futuro registro con Neon. Se prepara política de datos de cuenta y ruta de publicación, conservando su responsabilidad declarada y excluyendo biometría/documentos/viajes. Julian autorizó publicar julianhernandoperezv@gmail.com y +57 3212632815, aceptó los plazos propuestos y confirmó piloto académico cerrado. Domicilio confirmado en Bucaramanga, Santander, Colombia; identificación/contacto completos y puesta en operación pendiente; Julian aprobó posteriormente y de forma expresa el contenido de consentimiento y política, condicionado a completar pendientes técnicos antes de datos reales; evidencia en CONSENTIMIENTO_APROBACION.json. No se atribuye aprobación institucional ni autorización de participantes. API y Neon mantienen sus guardas actuales. La activación remota requiere historia posterior, no una excepción al modo sintético. Fuentes y criterios en POLITICA_TRATAMIENTO_DATOS.md y CONSENTIMIENTO_NEON_PREPARACION.md. Fechas y presupuesto sin cambios.
24/11/2026 · CAM-2026-005. Los registros DEC01 a DEC18 anteriores se conservan íntegros en Historial/2026-11-18/docs/DECISIONES.md. Las decisiones siguientes prevalecen sobre fechas, capacidad, alcance de primera entrega y presupuestos alternativos de esos registros.

| ID | Decisión | Estado |
|---|---|---|
| DEC19 | Entrega tentativa 14/01/2027 y producto académico completo | Comunicado por el usuario; fecha institucional no acreditada. Sustituye DEC07, DEC14, DEC16 y la propuesta de alcance reducido DEC17. |
| DEC20 | Julian desarrolla Android, John web; ambos backend | Comunicado por el usuario. 30 h aproximadas por persona, 60 h de equipo; backend incluido. Actualiza DEC08 y DEC15. |
| DEC21 | Presupuesto del documento principal | Indicado por el usuario. Sustituye propuestas DEC11 y DEC18; diferencia aritmética de 20.000 COP por conciliar. |
| DEC22 | Toda la documentación técnica y planificadora en Documentación | Indicado por el usuario; Word, guías, decisiones, plan y contratos reunidos. README y AGENTS raíz sirven como entrada. |
| DEC23 | 220 h por persona, 176 previstas y 44 de reserva, fases F0 a F7 | Propuesta conservadora 24/11–14/01; esfuerzo por historias pendiente, no garantía de viabilidad. |
| DEC24 | Mantener Flutter, React, FastAPI y PostgreSQL/PostGIS, API única | Base técnica; versiones y compatibilidad se verifican al inicializar. Render recomendado, no contratado. |
| DEC25 | Cierre de fases con evidencia y revisión cruzada | Regla de trabajo; nunca sustituir vida o identidad por simulación para cumplir fecha. |

No se inventan aprobación del director, proveedores contratados, responsables institucionales de datos ni autorizaciones de piloto. Pendientes concretos en PENDIENTES.md.

## Exploración visual CAM 2026 006

| ID | Decisión | Estado |
|---|---|---|
| DEC26 | Cinco propuestas: dos premium, dos sencillas y una 3D; producir un estilo y después el siguiente | Distribución elegida por el usuario. Propuestas en Diseno; ninguna seleccionada como diseño final. |
| DEC27 | Prototipo visual local y guía con estados coherentes con la visión; movimiento opcional, sin decoración en marcha | Propuesta de interacción para revisión, no implementación de APK ni autorización simulada de viajes. No cambia los contratos ni añade motor 3D. |

Recomendación de diseño inicial: Sencilla Clara por su estructura directa, a contrastar con usuarias. No se presenta como evaluación de usabilidad ni aprobación de los autores. No cambian fecha, presupuesto o alcance funcional.

## Implementación móvil CAM 2026 007

| ID | Decisión | Estado |
|---|---|---|
| DEC28 | Estilo premium con apartado para cambiar el color de la aplicación móvil | Solicitado por el usuario. Se adapta Premium Órbita como composición de implementación; no se atribuye elección explícita de esa subvariante. Sustituye la selección abierta de DEC26. |
| DEC29 | Acento personal persistido localmente, superficies oscuras y estados semánticos fijos | APP01 implementa presets, RGB, cancelación, restauración y errores. SharedPreferencesAsync guarda solo color, sin sincronización web ni API nueva. |
| DEC30 | Flutter 3.50.1, Dart 3.14.0, Material UI oficial separado, versiones fijadas y Android API 24 mínimo | Base inicial verificable; dev.kora.kora_mobile es identificador de desarrollo, no identidad de tienda aprobada. El cierre de F2 sigue requiriendo web, API y viabilidad. |

No cambian fechas, capacidad o presupuesto. La apariencia complementa RF11 y RNF05. Registro, roles y controles de seguridad se implementarán mediante sus historias, sin datos fingidos en producción.

## Registro y entregas CAM 2026 008

26/11/2026. Decisiones comunicadas y confirmadas por el usuario durante la definición de RF01.

| ID | Decisión | Estado |
|---|---|---|
| DEC31 | Primera entrega oficial académica de registro y aprobación, sin viajes; biometría en segunda entrega | Acordado por el usuario. No elimina alcance final ni fija nuevas fechas. |
| DEC32 | Una cuenta admite pasajera y conductora; solicitud de conductora requiere revisión; administración en panel separado | Acordado. Pasajera sin aprobación rutinaria; administración sin alta pública. Procedimiento de creación administrativa y criterios pendientes. |
| DEC33 | Acceso por correo y contraseña y campos obligatorios comunes | Acordado. Edad mínima 18; contraseña de 12 caracteres con cuatro categorías; nombre repetible de hasta 100, letras con tildes y ñ, números y espacios. |
| DEC34 | Unicidad solo de correo y teléfono internacional normalizado, no de nombre de usuario | Acordado. Mismo número nacional con distinto código permitido solo si las combinaciones son válidas y distintas. |
| DEC35 | Mensajes literales y alerta administrativa por fallo interno de registro | Acordado; textos en RF01_REGISTRO.md. Canal y recuperación del aviso pendientes; diagnóstico sin secretos ni formulario completo. |
| DEC36 | Prueba física de la primera APK reportada como correcta por el usuario | Redmi Note 15 Pro con Android 16. No hay checklist, capturas ni evidencia específica de TalkBack, persistencia tras cierre o rendimiento; no se declara aceptación completa. |

Los contratos no se modifican en CAM-2026-008. El registro y el panel siguen sin implementar. La verificación biométrica se destina a identidad, no a inferir género; elegibilidad y tratamiento de datos quedan pendientes de revisión.

## Pantallas y apelaciones CAM 2026 009

26/11/2026.

| ID | Decisión | Estado |
|---|---|---|
| DEC37 | Primera entrega para Colombia y automóviles; campos documentales de conductora obligatorios con integración aplazada | Acordado por el usuario. APP02 muestra requisitos sin capturar documentos. |
| DEC38 | Dos apelaciones por solicitud, una pendiente, motivos obligatorios de solicitante y administración | Acordado. Correcciones separadas; historial y reintentos sin duplicados requieren backend. |
| DEC39 | Esperar 30 días para nueva solicitud después del rechazo definitivo | Acordado. Se aplica al cierre rechazado de la segunda apelación; 30 × 24 h UTC como propuesta técnica. La cuenta de pasajera se conserva; servidor confirma fecha y autorización. |
| DEC40 | Pantallas premium nativas de registro, solicitud, estado y apelaciones | Solicitadas por el usuario. APP02 implementa interfaz y validaciones locales, sin altas o decisiones ficticias; estados sintéticos solo en test. Contratos sin cambios. |

Se mantienen fecha tentativa final, horas y presupuesto. Las pantallas no acreditan RF01/RF02 completos ni cierre de fase. Los Word de CAM008 y CAM009 están preparados localmente pero siguen pendientes de render: incluso el documento de control de un párrafo no completa la exportación Word en este equipo.

## Contrato de registro CAM 2026 010

26/11/2026. Historia acotada de contrato RF01, sin implementar servicio.

| ID | Decisión | Estado |
|---|---|---|
| DEC41 | Registro v2 con política, datos completos y consentimiento explícito, conservando contrato inicial v1 | Decisión técnica por cambio incompatible de esquema; migración documentada. No hay API desplegada ni cuentas que migrar. |
| DEC42 | UUID común; alta con pasajera, requested_role como intención, sin sesión ni aprobación de conductora | Decisión técnica que preserva la revisión y una sola identidad. Backend y clientes HTTP pendientes. |
| DEC43 | Unicidad de correo normalizado y teléfono E.164; clave de idempotencia y recibo transaccional | Reglas técnicas para implementar y probar en base real. TTL de 24 h y cuerpo de 16 KiB propuestos; no atribuir nueva aprobación explícita del usuario. |
| DEC44 | Consentimiento vigente aprobado antes de habilitar registro real | Contenido, responsable y contacto pendientes; solo datos sintéticos para pruebas mientras se definen. No inventar consentimiento ni autorización institucional. |
| DEC45 | Usuario revisó APP02 y reporta pantallas correctas con tirones | Evidencia declarada en PRUEBA_APP02.md. PERF01 abierto, pendiente de diagnóstico en profile; no prometer que desaparezca al completar funciones. |

No cambian presupuesto, horas, entrega tentativa ni reglas de dos apelaciones/30 días. La verificación de esquemas no demuestra persistencia o registro funcional. Los Word de esta revisión se preparan localmente sobre los candidatos anteriores; el fallo de render ya documentado impide sustituirlos sin inspección.

## Responsable y datos de prueba de CAM 2026 010

DEC46. El usuario declara que Julian Hernando Perez Villamizar será responsable del tratamiento y solicita ayuda para preparar el contrato y datos sintéticos. Se registra como declaración del usuario, sin atribuir aval institucional. Contacto y texto final aprobado siguen pendientes. Borrador en CONSENTIMIENTO_CUENTA_BORRADOR.md; pruebas en DATOS_PRUEBA_REGISTRO.md. El registro real no se habilita por esta declaración.

Se preparan 12 escenarios sintéticos adicionales a los 49 ejemplos de esquema. No hay importación de cuentas, notificaciones externas o ejecución contra Neon. El workflow corrige el comando pip en YAML multilínea y el verificador comprueba la sintaxis para evitar repetir ese error; la primera ejecución fallida no se presenta como validación aprobada.

## Base API01 CAM 2026 011

27/11/2026. Implementación asistida para Julian; revisión cruzada de John pendiente, sin atribuir aprobación o cierre de fase.

| ID | Decisión | Estado |
|---|---|---|
| DEC47 | Inicializar FastAPI, PostgreSQL/PostGIS y Alembic como historia API01 | Solicitado por el usuario. Criterio: proceso activo, preparación real de base y migración reproducible, con registro cerrado. No incluye alta, sesión o aprobación funcional. |
| DEC48 | Python 3.12.16 y dependencias estables fijadas con uv 0.13.9 y uv.lock | Entorno backend aislado, creado con Python administrado por uv. Versiones en BASE_API.md. |
| DEC49 | Seis tablas en esquema kora y public.kora_alembic_version; sin cuentas o consentimiento aprobados al migrar | Cuenta única entre clientes, contactos únicos, nombre repetible y recibos protegidos. No se dan por implementados hash criptográfico, edad, numeración completa o idempotencia de negocio. |
| DEC50 | PostgreSQL 16/PostGIS 3.7 con digest fijado para pruebas desechables | Rama 16-3.7 vigente en proveedor; las anteriores 3.5/3.6 dejaron de actualizarse. Sin actualización de volúmenes existentes o de Neon. |
| DEC51 | Pruebas de persistencia en GitHub Actions por falta de Docker/PostgreSQL local | No se usa la credencial expuesta ni se conecta Neon. Las pruebas locales omiten integración con motivo; CI debe demostrarla antes de declararla validada. |

La política de API01 siempre está deshabilitada y el POST rechaza sin crear cuentas. No hay variable para abrirlo antes de implementar el alta y aprobar el tratamiento. Se mantienen dos apelaciones y 30 días bajo servidor para sus historias posteriores, además de presupuesto, horas y fecha final tentativa. Word candidatos preparados localmente; el bloqueo conocido de render sigue pendiente.

## Preparación Neon CAM 2026 012

| ID | Decisión | Estado |
|---|---|---|
| DEC52 | Crear kora_dev como base separada en la rama existente de Neon | Ejecutado por solicitud de preparar desarrollo. No es rama o proyecto separado; sin cambio de tablas en neondb ni contratación nueva. |
| DEC53 | Usar rol kora_app_dev por pooler y propietario por conexión directa para migraciones | Ejecutado, TLS cliente verificado. Rol nuevo sin privilegios elevados ni CREATE en kora; catálogo de consentimiento y revisión Alembic de solo lectura. Contraseña propietaria expuesta aún pendiente de rotación por Julian. |
| DEC54 | Conservar PostgreSQL 16/PostGIS 3.7 de CI y registrar PostgreSQL 18.7/PostGIS 3.6.4 de Neon | Migración, deriva y salud verificadas en Neon; no declarar la suite completa probada en PostgreSQL 18. Sin descenso ni limpieza destructiva en Neon. |

DB01_EVIDENCIA_NEON.json registra los resultados sin secretos. Registro real, fases, revisión humana y Word siguen pendientes según NEON_DESARROLLO.md. No se modifican contratos, fechas o presupuesto.

## Alta transaccional CAM 2026 013

| ID | Decisión | Estado |
|---|---|---|
| DEC55 | API02 implementa alta v2 y pruebas REG01–REG11 sobre tablas existentes | Solicitud del usuario. Implementación asistida para Julian, revisión de John pendiente. Sin nueva base o esquema, sesión o aprobación automática. |
| DEC56 | Activación exclusiva synthetic_test con APP_ENV=test, PostgreSQL local kora_test_*, correos .invalid, versión test-* aprobada y HMAC independiente | Implementado; Neon y modo normal permanecen cerrados. No existe bandera para registro público ni consentimiento ficticio de arranque. |
| DEC57 | Argon2id RFC_9106_LOW_MEMORY y HMAC-SHA256 con bloqueo transaccional de clave, TTL 24 h sin reutilización automática | Decisión técnica conforme al contrato existente. Dependencias fijadas; rendimiento y despliegue pendientes de medir. |
| DEC58 | Bandeja JSONL saneada fuera de PostgreSQL para fallos y protección inicial de diez intentos/origen/minuto por proceso | Implementado para desarrollo/pruebas. Entrega administrativa, canal, retención y limitación distribuida pendientes; no se atribuye aviso recibido. |

No cambian contratos v1/v2, reglas de conductoras, fechas o presupuesto. Las pruebas locales no acreditan integración PostgreSQL ni cierre de fase; evidencia remota se registra después de ejecutarla.

Seguimiento CAM-2026-013: CI 46085546369 del commit 3144c0cf42850ab6b0951cb87b734103e4d13398 aprobó 83 pruebas sin omisiones, incluidas 32 PostgreSQL. No sustituye la revisión de John o consentimiento aprobado.

## Integración móvil CAM 2026 014

| ID | Decisión | Estado |
|---|---|---|
| DEC59 | APP03 integra el formulario Flutter con política y alta de API02 sobre el mismo v2 | Solicitado por el usuario. Dio fijado, sin nueva identidad local, sesión o cambio de esquema/contrato. Julian implementa con asistencia; revisión de John pendiente. |
| DEC60 | Base kora_test_mobile y configuración aislada para integración por USB, sin modificar .env de Neon | Preparador explícito con guardas de host/puerto/base/roles y credenciales aleatorias separadas. Consentimiento ficticio solo en entorno test local. Docker/WSL y teléfono deben verificarse realmente antes de afirmar ejecución local. |
| DEC61 | APK debug Köra pruebas con sufijo .integration y HTTP permitido solo en localhost | Coexiste con entregas anteriores sin migración de preferencias. No firma estable de distribución; el modo sintético se rechaza en release. USB mediante adb reverse, sin abrir PostgreSQL o API a la LAN. |
| DEC62 | Envío pendiente con contraseña solo en memoria y clave UUID estable; borrar al confirmar o salir | No reenvío automático ni persistencia de credenciales. Salir o morir el proceso pierde reanudación, sin afirmar que no se creó la cuenta. Estado incierto y límite visibles. |
| DEC63 | Intentar instalar Docker Desktop/WSL desde fuentes oficiales | Autorizado explícitamente por el usuario. Windows exige elevación para WSL; no reiniciar automáticamente ni afirmar instalación por una descarga. Resultado se registra por separado. |

No se altera alcance final, presupuesto, disponibilidad o fecha tentativa. Neon mantiene registro cerrado y los permisos de viajes, conductoras y apelaciones no se amplían.

DEC64 · Corrección compartida necesaria para APP03: migración 0002_consent_guard limita la ejecución privilegiada al trigger ya existente de comprobación/bloqueo de consentimiento. SECURITY DEFINER con search_path fijo pg_catalog,pg_temp y función con relación plenamente calificada, sin SQL dinámico o escrituras del catálogo; EXECUTE público revocado y concesión al rol de ejecución explícita. La política GET usa SELECT ordinario; el trigger conserva FOR SHARE y verifica aprobación dentro del alta. El catálogo sigue sin permisos UPDATE/INSERT/DELETE para la API. Probar con rol limitado por HTTP real antes de aplicar la migración no destructiva al esquema compartido. Sin modificar 0001, tablas, contrato o textos aprobados.

Seguimiento DEC64: el flujo con rol limitado y las 89 pruebas pasaron. La migración 0002 se aplicó a kora_dev, sin cambios de filas, con EXECUTE explícito para kora_app_dev y catálogo sin UPDATE. Salud 200 y alta 503 comprobadas. DEC63 sigue incompleta en Windows por VirtualMachinePlatform/WSL y privilegios administrativos; instalador Docker íntegro y firmado, todavía no instalado.

## Portal, API del portal y base única de CAM 2026 017

28/11/2026. John incorpora el portal y su API, e indica que app y web usen la base Neon que ya usa el portal. Se registra como indicación de John; informa que Julian ya la adoptó en su configuración, sin verificación independiente. Contratos, arquitectura documentada, guardas de registro y DB01 no se modifican. Las migraciones aplicadas en esa base son aditivas y vacías. El registro remoto permanece cerrado. Sin cambios de fecha, horas, presupuesto o alcance.

## Alta de piloto por lista de correos invitados

01/12/2026 · DEC66. John asume el alta remota y elige validar el piloto cerrado con una lista de correos invitados en lugar de un código. Motivo: no cambia el contrato v2 ni la pantalla de Android y no guarda correos antes del consentimiento, solo su huella HMAC. Consecuencias: la respuesta a una persona no invitada coincide con la de contacto ocupado; las invitaciones dependen de REGISTRATION_HMAC_KEY. El modo pilot se añade junto a las guardas existentes, sin relajarlas. Pendiente la revisión de Julian.

## Autorización informada para el registro del piloto

02/12/2026 · DEC67. John informa que Julian, responsable declarado del tratamiento, autoriza comenzar el registro real del piloto cerrado. Se registra como indicación de John; conviene que Julian la confirme por escrito y que se actualice la evidencia de aprobación. No cubre biometría, que John dejó para después. Antes de publicar account-consent-v1 hay que cerrar el texto, que aún remite a proveedores y región por confirmar, y publicar la política.

## Texto final de account consent v1

02/12/2026 · DEC68. John confirma los ajustes al texto aprobado: proveedores y regiones reales, aceptación de las condiciones de Neon y Render para el piloto y supresión manual a solicitud por el responsable. Se registra la versión en Neon. La política declara de forma expresa los controles manuales o sin verificar en lugar de condicionar su publicación a ellos. Decisión informada por John; pendiente la confirmación escrita de Julian como responsable del tratamiento.
