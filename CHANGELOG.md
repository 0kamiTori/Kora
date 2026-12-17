# Historial de cambios

## 0.38 — 2026-12-17 — APK de pruebas de apelaciones

- Android pasa a 0.3.1+4 para distinguir la nueva entrega de pruebas con DT02. Se conservan dependencias, identificador debug y reglas de servidor.
- El workflow Android conserva la APK de integración local y genera además `kora-android-pilot-debug`, conectada a la API HTTPS registrada del piloto y con modo sintético desactivado. Ambas son compilaciones debug; no contienen credenciales PostgreSQL.
- Android 50136851491 aprobado sobre 6107550: 58 pruebas, dos capturas opcionales omitidas y dos APK compiladas. La variante HTTPS se descargó en Descargas/Kora_Apelaciones_0.3.1; ZIP verificado contra GitHub y APK/manifiesto/certificado inspeccionados. Huellas y límites en APK_APELACIONES_2026-12-17.md/json. Certificado distinto de la entrega 0.3.0 local; se adjunta guía de instalación condicional sin desinstalar desde Codex. Esta APK no despliega las dos API ni sustituye la comprobación integral con teléfono/portal.

## 2026-12-17 — Publicación y respaldo de cambios

- Se publicó DT02 en la rama `codex/apelaciones-rechazo-definitivo` y se corrigió el formato Dart que detectó GitHub Actions.
- AGENTS.md y la [guía de continuidad](Documentación/CONTINUIDAD_GITHUB.md) recogen cómo publicar cada cambio, comprobar el commit remoto y restaurar el historial de una rama en otra carpeta.

## 0.37 — 2026-12-17 — Apelaciones y rechazo definitivo

- El portal inicia la espera de 30 días únicamente al rechazar la segunda apelación. La API móvil bloquea reenvíos prematuros aunque exista una fecha antigua vencida y conserva el historial al crear otra solicitud.
- Android muestra el rechazo definitivo y la fecha en hora colombiana. El portal distingue las oportunidades restantes y advierte al resolver la última apelación. Al reabrir el detalle vuelve a consultar el estado.
- Pruebas locales de ambas API, Flutter y portal. Sin cambios de esquema, permisos, versiones de contrato ni despliegues.

## 0.36 — 2026-12-16 — Continuidad documental compartida

- Pull --ff-only desde main a21b623, sin conflictos, conservando los documentos de la auditoría y el archivo ajeno sin rastrear. Rama de trabajo codex/continuidad-documentacion.
- AGENTS y cuatro índices docs/rag publicados con corte histórico y actualización de continuidad; guía CONTINUIDAD_GITHUB para que ambos integrantes recuperen contexto y coordinen móvil/web/backend desde el repositorio. README, índice documental y guía de Codex distinguen los antecedentes del estado actual.
- Foundation admite únicamente Markdown de docs/rag fuera de la carpeta canónica y excluye dependencias/salidas generadas al revisar enlaces. Cuatro pruebas de regresión añadidas al workflow. DT01 y DT09 resueltas localmente.
- Verificación local: cuatro pruebas documentales, Foundation, 49 fixtures del contrato y forma de 12 escenarios aprobados; dos pruebas del comando de autorización incorporado por pull aprobadas, una PostgreSQL excluida. Dependencias de contratos instaladas en un entorno privado separado tras detectar PyYAML ausente en el entorno del API.
- Sin cambios de código de producto, reglas, contratos, migraciones ejecutadas, configuración remota o APK. DT02, operación remota y Word histórico siguen pendientes; no se declara cierre de fase.

## 0.35 — 2026-12-04 — Publicación de la autorización de conductora CON01 R3

- services/api: comando de operador `python -m kora_api.driver_authorization publish --version … --sha256 …`, que inserta el texto aprobado en kora.driver_authorization_versions solo si su huella coincide con la registrada en la aprobación; nunca reemplaza una versión. Prueba que compara el texto del documento con la huella de AUTORIZACION_CONDUCTORA_APROBACION.json.
- Política de tratamiento, actualización v1.1: nueva sección «Solicitud de conductora» y corrección de las frases sobre inicio de sesión. No cambia account-consent-v1. La redacción de la política queda a revisión de Julian.
- Neon: publicada driver-authorization-v1 con la huella aprobada (una fila; sin otros cambios). El envío sigue cerrado hasta configurar DRIVER_AUTHORIZATION_VERSION en Render.

## 0.34 — 2026-12-04 — Aprobación de autorización de conductora CON01 R2

- Julian aprueba expresamente el texto de autorización de conductora y confirma los diez puntos, con las aclaraciones finales. Evidencia de la declaración, revisión de origen y SHA256 del texto en AUTORIZACION_CONDUCTORA_APROBACION.json. Se conserva el cuerpo aprobado sin cambios.
- Actualizados estado, decisiones y pendientes para distinguir contenido aprobado de publicación técnica pendiente. Incluye autorización para migración/rutas; no se aplican operaciones remotas en esta actualización ni se modifica account-consent-v1. Word pendiente de actualización verificada.

## 0.33 — 2026-12-04 — Requisitos definitivos de conductora CON01 R1

- Confirmado el año modelo mínimo 1990, sin exigir un año de experiencia a la conductora ni un año mínimo de antigüedad al automóvil. Se conserva el código existente de API y Flutter y se añade una prueba del límite 1989/1990 y del modelo del año actual. El cambio experimental contrario se retiró antes de publicarlo.
- Documentadas las categorías B1/B2/B3/C1/C2/C3, licencia vigente, revisores Julian/John con números completos y conservación propuesta aceptada. No se presume confirmación de los diez puntos ni aprobación de la redacción final. Sin cambios de producto, contratos, migraciones, Neon, despliegue o APK. Word pendientes de revisión visual.

## 0.32 — 2026-12-03 — Solicitud de conductora con datos escritos (CON01)

- services/api: GET y PUT /api/v2/driver-application y POST /api/v2/driver-application/appeal, con sesión. Migración 0005_driver_applications (autorizaciones, solicitudes e historial). El envío exige una autorización propia, distinta del consentimiento de cuenta; sin una versión aprobada y configurada (DRIVER_AUTHORIZATION_VERSION) permanece cerrado. La API de la app no puede decidir solicitudes.
- services/admin-api: GET /driver-applications (documento enmascarado), GET /driver-applications/{id} (detalle auditado, solo quien decide) y POST /driver-applications/{id}/decision (aprobar, pedir correcciones o rechazar con motivo). Script 005 con las acciones nuevas de la bitácora y permisos por columna para kora_portal_app.
- apps/mobile: «Ser conductora» con formulario real y casilla de autorización, «Mi solicitud» con el estado confirmado por el servicio y «Apelación» conectada. Sin sesión, la app pide ingresar.
- apps/admin-web: sección «Solicitudes de conductora» con lista, detalle, historial y decisión.
- Documentación/SOLICITUD_CONDUCTORA.md y borrador de autorización en AUTORIZACION_CONDUCTORA_BORRADOR.md, pendiente de aprobación de Julian.
- Comprobado en local: 116 pruebas de services/api, 16 de services/admin-api, 56 de la app (2 omitidas), 23 unitarias y 27 de navegador del portal; analizadores sin hallazgos. Sin probar en teléfono ni contra Render. Solo datos escritos: sin fotografías, biometría ni viajes; aprobar no cambia el rol de la cuenta.

## 0.31 — 2026-12-03 — Inicio de sesión de la app (SES01)

- services/api: POST /api/v2/sessions, GET y DELETE /api/v2/sessions/current. Token opaco del que la base guarda solo el SHA-256, vigencia de 30 días, misma respuesta para correo desconocido y contraseña incorrecta, límite de intentos por origen y por correo. Migración 0004_account_sessions (tabla kora.account_sessions) y permiso SELECT, INSERT, UPDATE para kora_api_app, sin DELETE. La lectura estricta del cuerpo JSON se comparte con el registro, cuyo comportamiento no cambia.
- apps/mobile: pantalla «Ingresar» con el estilo del registro, perfil que saluda por el nombre y permite cerrar sesión, acceso a ingresar tras crear la cuenta. El token se guarda con flutter_secure_storage 11.2.0; la contraseña no se guarda.
- Contrato Documentación/Contratos/sessions-v2.openapi.json y guía Documentación/SESIONES.md. El contrato de registro no cambia.
- Comprobado en local: 106 pruebas de la API en PostgreSQL desechable (9 nuevas), ruff sin hallazgos; flutter analyze sin hallazgos y 45 pruebas de la app (11 nuevas), 2 omitidas; APK debug compilada. Sin probar en teléfono ni contra Render. Requiere aplicar la migración 0004 y los permisos en Neon antes de desplegar.
- Fuera de alcance: recuperación de contraseña, verificación del correo, conductoras, viajes, biometría y ubicación.

## 0.30 — 2026-12-03 — Portal en Vercel fuera del modo demostración

- El portal publicado seguía compilándose con datos simulados: el paquete desplegado no incluía VITE_USE_MOCKS (comprobado leyendo el paquete publicado), por lo que ningún ingreso llegaba a Neon y la cuenta registrada desde la app no aparecía. apps/admin-web/vercel.json fija ahora en el comando de compilación VITE_USE_MOCKS=false, VITE_API_BASE_URL=/api/v1 y VITE_WS_URL, que no son secretos. Las pruebas de extremo a extremo no cambian: siguen forzando el modo simulado.
- Primera alta remota comprobada el 03/12/2026: una cuenta creada desde el teléfono con la APK contra Render figura en kora.accounts con su consentimiento account-consent-v1 y la invitación consumida; el rol kora_portal_app la lee.

## 0.29 — 2026-12-03 — App: espera del primer arranque del servicio y textos de piloto

- John informa que la casilla de consentimiento aparecía bloqueada en el teléfono. La casilla solo se habilita cuando la app obtiene la política con el registro abierto; el servidor la entregaba abierta (comprobado). Causa probable, no confirmada en el dispositivo: la primera petición a Render tras un periodo sin uso supera los 8 y 15 segundos que esperaba la app.
- apps/mobile: espera de conexión 20 s y de respuesta 70 s; aviso mientras consulta; el encabezado indica piloto por invitación cuando el registro está abierto en lugar de «permanece cerrado»; el botón dice «Crear cuenta» fuera del modo sintético. El contrato v2 y la lógica de consentimiento no cambian: casilla desmarcada y aceptación expresa.
- flutter analyze sin hallazgos y 34 pruebas aprobadas, 2 omitidas; APK debug compilada contra la API de Render. Sin probar en teléfono.

## 0.28 — 2026-12-02 — Confirmación del responsable registrada

- John transmite el 02/12/2026 que Julian confirma los seis puntos de CONFIRMACION_RESPONSABLE_PILOTO.md, sin excepciones. Registrado en CONSENTIMIENTO_APROBACION.json como confirmado por transmisión de John; la respuesta original no está en el repositorio. No cambia el texto de account-consent-v1 ni la fila de Neon. La aprobación del 28/11 se conserva.

## 0.27 — 2026-12-02 — Apertura del alta del piloto y primera invitación

- Observado el 02/12/2026 con lecturas: la API de registro en Render responde registration_enabled true, política registration-v2-pilot y versión account-consent-v1; /health/ready 200. John configuró las variables de piloto.
- Cargada una invitación de ensayo (un correo de prueba aportado por John, vigencia de 14 días) con kora_api.invitations y la clave del piloto. Después: 1 invitación vigente sin usar y 0 cuentas en kora.accounts.
- Portal en Vercel (kora-ecru-tau.vercel.app): la página carga, una ruta interna responde 200, /api/v1 llega a la API del portal (401 sin sesión) y el paquete incluye la dirección WebSocket de Render. No se probó el inicio de sesión desde aquí.
- Sin acreditar: ningún alta remota todavía; que la clave HMAC de Render coincida con la usada para la invitación solo se sabrá con el primer registro. La confirmación directa de Julian sigue registrada como pendiente en CONSENTIMIENTO_APROBACION.json; John informa que la dio.

## 0.26 — 2026-12-02 — Respaldo y operación del piloto

- Preparada solicitud de seis confirmaciones del responsable y guía de cuatro bloques: API de registro/invitaciones en Render, API del portal en Render, Vercel y APK/teléfono. No se envió el mensaje ni se registró una respuesta nueva de Julian.
- Conservada la aprobación del 28/11 y el cuerpo inmutable de account-consent-v1 con su huella; seguimiento ampliado pendiente en CONSENTIMIENTO_APROBACION.json. Corregida la guía antigua que aún describía el modo pilot como no implementado.
- Sin cambios de código de producto, contratos, secretos, configuración remota, cuentas, invitaciones o datos Neon. No se cierra fase. Registro Word pendiente de actualización verificada.

## 0.25 — 2026-12-02 — Consentimiento account-consent-v1 registrado

- Registrada en la base compartida de Neon la versión account-consent-v1 como aprobada, con python -m kora_api.consent publish y el rol propietario. Huella SHA-256 del texto: 6b5e4240586d9a18e768910399dcf70fd01c056e91629fec71df4d30e99da427. Comprobado después: una sola versión en el catálogo, estado approved y texto idéntico al de CONSENTIMIENTO_CUENTA_BORRADOR.md.
- Texto ajustado respecto al aprobado por Julian el 28/11/2026, con confirmación de John el 02/12/2026: proveedores y regiones reales (Neon en us-east-2 de AWS, comprobado en el nombre del servidor; Render en Oregón, según indica John), aceptación de las condiciones de los proveedores, supresión manual a solicitud y dirección de la política. La política pasa a versión v1 publicada y declara lo que se opera de forma manual o no está verificado.
- El alta sigue cerrada: faltan las variables de piloto en Render y las invitaciones. Una clave HMAC nueva quedó en services/api/.env.render, fuera de Git. Julian no ha confirmado por escrito ni se actualizó CONSENTIMIENTO_APROBACION.json; no hubo revisión jurídica ni institucional. Ninguna fase cerrada; Word no actualizados.

## 0.24 — 2026-12-02 — Tablas y figuras para la sustentación

- apps/admin-web/Tablas_y_figuras_APA7.docx: 13 tablas y 17 figuras del desarrollo web con formato APA séptima edición (número en negrita, título en cursiva, tablas sin líneas verticales y nota al pie). Las tablas salen de archivos del repositorio; las capturas, del portal en modo simulado con datos ficticios; los tres diagramas son de elaboración propia. Revisado convirtiéndolo a PDF con Word: 33 páginas. No reemplaza ni actualiza los documentos Word del proyecto.
- John informa el 02/12/2026 que Julian autoriza habilitar el registro real del piloto. Se registra como indicación de John, sin verificación independiente ni cambio en CONSENTIMIENTO_APROBACION.json. No se publicó el consentimiento ni se abrió el alta: sigue faltando el texto final con proveedores y región confirmados y la política publicada.

## 0.23 — 2026-12-02 — Preparación del alta remota desde la app

- Comando de operación python -m kora_api.consent publish --version X: lee el texto aprobado de la entrada estándar y lo registra como versión aprobada e inmutable con su huella SHA-256. No reemplaza versiones existentes, rechaza versiones test fuera de APP_ENV=test y versiones reales dentro de pruebas, y no habilita el alta por sí solo. 97 pruebas de services/api aprobadas en PostGIS desechable.
- App Android: sin cambios de código. ApiConfig ya admite una API remota con HTTPS y ruta /api/v2 cuando no es integración sintética. flutter build apk --debug --dart-define=KORA_API_BASE_URL=https://kora-api-vpvv.onrender.com/api/v2 compiló en este equipo; no se instaló en ningún teléfono.
- No se publicó ningún consentimiento en Neon, no se cargaron invitaciones y el alta sigue cerrada en Render. La evidencia de aprobación de Julian no concede autorización para habilitar el registro real y condiciona los datos reales a completar pendientes; el texto aprobado aún remite a proveedores y región por confirmar. Abrir el alta requiere su autorización como responsable del tratamiento.

## 0.22 — 2026-12-02 — Portal en Vercel

- apps/admin-web/vercel.json: Vercel reenvía /api al servicio de services/admin-api desplegado por John en Render y sirve index.html en las demás rutas, para que la cookie de sesión sea del mismo sitio y las rutas internas no den 404 al recargar. El WebSocket se conecta directo a Render. Comprobado el 02/12/2026 desde este equipo: salud de ambos servicios de Render, preparación lista con 0003 y conexiones a Neon con kora_api_app y kora_portal_app. El inicio de sesión del portal desde Vercel no está verificado.

## 0.21 — 2026-12-01 — Migración 0003 y roles de ejecución en Neon

- Con autorización de John se aplicó 0003_pilot_invitations en la base compartida de Neon con python -m kora_api.migrate upgrade; current informa 0003 (head), check no detecta deriva y la comprobación de preparación responde lista. La tabla de invitaciones y kora.accounts quedan vacías; el alta sigue cerrada.
- Dos roles de ejecución con permisos mínimos, creados en Neon con contraseña generada fuera del repositorio. kora_api_app (services/api/permisos/kora_api_app.sql): lectura e inserción en las tablas del alta, solo lectura del catálogo de consentimiento, lectura y actualización de invitaciones, sin borrado. kora_portal_app (services/admin-api/db/permisos/kora_portal_app.sql): hereda kora_portal_lectura, lee las tablas del portal, inserta y actualiza las operativas, solo añade a la bitácora y a los historiales, no borra y no modifica personas administradoras ni el esquema.
- Comprobado contra Neon el 01/12/2026: con kora_api_app la API se reporta lista y se deniegan borrar o actualizar cuentas, borrar invitaciones, leer tablas del portal y crear tablas. Con kora_portal_app y la aplicación en proceso: inicio de sesión, renovación, cierre de sesión y lectura de cuentas de la app, conductoras, viajes, alertas, parámetros y bitácora responden bien; se deniegan leer credenciales o invitaciones, insertar en kora.accounts, borrar bitácora o viajes, modificar personas administradoras y crear tablas. Las escrituras operativas del portal (viajes, alertas, revisiones) no se ejercitaron en Neon porque no hay datos.
- Las conexiones nuevas quedaron en archivos .env.render locales, ignorados por Git. Los .env locales y los servicios desplegados siguen usando el propietario hasta que John cambie DATABASE_URL en Render. Ninguna fase cerrada; Word no actualizados.

## 0.20 — 2026-12-01 — REM01

- REM01, modo de alta de piloto cerrado en services/api, a cargo de John por acuerdo del 01/12/2026. REGISTRATION_MODE admite pilot además de disabled y synthetic_test. El modo solo queda activo con APP_ENV=pilot, base remota con TLS que no sea kora_test_*, clave HMAC de 32 bytes o más y versión de consentimiento sin prefijo test. Las guardas del modo sintético no cambian y ninguna combinación cruzada abre el alta.
- Invitaciones por correo: migración 0003_pilot_invitations crea kora.registration_invitations, que guarda una huella HMAC del correo invitado, vencimiento y consumo, nunca el correo. En modo pilot una cuenta exige invitación vigente y sin usar; quien no la tiene recibe CONTACT_NOT_AVAILABLE, la misma respuesta de un contacto ocupado. El reintento con la misma clave de idempotencia recupera la cuenta. El contrato v2 y la app no cambian. En modo pilot se aceptan dominios ordinarios y se rechazan los reservados (.invalid, .test, localhost).
- Comando de operación python -m kora_api.invitations add --days N: lee un correo por línea de la entrada estándar, guarda solo huellas y no imprime lo leído. Renueva invitaciones sin usar y no reabre las usadas.
- Pruebas locales del 01/12/2026 en PostGIS 16 desechable de Docker: 95 de services/api (89 anteriores y 6 nuevas) con ida y vuelta de migraciones y check sin deriva; 13 de admin-api. El flujo de invitaciones se probó con el modo forzado sobre la base local, porque la guarda real exige base remota con TLS.
- No se aplicó 0003 en Neon ni se activó el alta: /health/ready de una API en esta versión responderá not_ready contra Neon hasta migrar. Faltan rol de ejecución con permisos mínimos sobre la tabla nueva, límite de intentos apto para varios procesos y detrás de proxy, despliegue HTTPS, política publicada y versión real de consentimiento. Revisión de Julian pendiente; ninguna fase cerrada; Word no actualizados.

## 0.19 — 2026-12-01 — WEB01 en la base compartida

- John confirmó el 01/12/2026 la revisión de WEB01: uso correcto del alta v2 en la prueba cruzada, reparto de accounts:view por rol (solo administrativo) y aplicación del rol de lectura. Autorizó unir a main.
- Aplicados en la base compartida de Neon, con autorización de John: 004_auditoria_cuentas_app.sql mediante init-db y db/permisos/kora_lectura.sql. Comprobado después: schema_migrations con 001 a 004; kora_portal_lectura sin inicio de sesión y con SELECT solo sobre kora.accounts y kora.account_roles. services/admin-api sigue conectándose con el rol propietario; falta un rol de conexión propio que herede el de lectura.
- Usuarios administrativos: nuevo comando retire-pilot, que desactiva los cuatro usuarios de prueba, invalida su contraseña y revoca sus sesiones sin borrarlos; seed-pilot se niega fuera de una base local. En Neon se crearon cuatro personas administradoras con create-admin, una por rol y con contraseña generada que no está en el repositorio, y se retiraron los cuatro usuarios de prueba.
- Comprobado contra Neon con la aplicación en proceso (TestClient, sin servidor HTTP): el usuario de prueba recibe 401; los cuatro nuevos inician sesión; app-accounts responde 200 a administración, operación y verificación con lista vacía y 403 a auditoría; la bitácora registra accounts.viewed. Pruebas locales en PostGIS desechable: 13 de admin-api. No hay cuentas de la app en Neon: el alta remota sigue cerrada. Ninguna fase cerrada; Word no actualizados.

## 0.18 — 2026-12-01 — WEB01

- WEB01, alta v2 sintética visible en el portal por rol. La prueba de services/admin-api deja de recrear kora.accounts a mano: el esquema lo crean las migraciones 0001 y 0002 y las cuentas el POST /api/v2/accounts de services/api en modo sintético, ejecutado con su propio intérprete (tests/alta_v2.py). Comprueba una cuenta por envío y por reintento con la misma clave, alcance y enmascarado para administración, verificación y operación, 403 para auditoría y que public.accounts no recibe filas. services/api no se modifica.
- Cada consulta de Cuentas de la app queda en audit_log con la acción accounts.viewed: quién, cuándo, alcance y número de cuentas, sin datos de las cuentas. Script 004_auditoria_cuentas_app.sql; el portal muestra la acción en Auditoría.
- Permiso mínimo propuesto para el portal sobre el esquema de la app: db/permisos/kora_lectura.sql crea el rol de grupo kora_portal_lectura con SELECT solo sobre kora.accounts y kora.account_roles. Una prueba comprueba que alcanza para la consulta y que no puede escribir ni leer credenciales o el catálogo de consentimiento. No se aplicó en Neon; atiende parte de I2 y P12.
- Portal: prueba E2E app-accounts con los cuatro roles sobre el adaptador simulado; Playwright fija VITE_USE_MOCKS=true para que un .env.local no cambie el build de prueba. Workflow admin.yml para services/admin-api y apps/admin-web; ejecución 46695330301 aprobada en el commit 901802b.
- Pruebas locales del 01/12/2026 en PostGIS 16 desechable de Docker (misma imagen del CI): 12 de admin-api, dos pasadas; 89 de services/api sin omisiones; portal con typecheck, lint, 23 unitarias y 24 E2E; Flutter 34 aprobadas y dos capturas omitidas. Sin uso de Neon ni datos reales. No se probó con las dos API levantadas por HTTP ni desde el teléfono; revisión de Julian pendiente; ninguna fase cerrada.

## 0.17 — 2026-11-28 — CAM-2026-017

- Incorporado el portal administrativo de John en apps/admin-web (React, TypeScript y Vite) y su API en services/admin-api (FastAPI con SQL directo), separada de la API compartida de services/api para que ambas convivan. Fusiona codex/consentimiento-cuenta-neon.
- Nueva pantalla Cuentas de la app en el portal y GET /api/v1/app-accounts: lectura de kora.accounts con permiso accounts:view. Administración ve todo con contacto enmascarado, verificación solo quienes quieren conducir, operación sin contacto, auditoría sin acceso. Script 003_cuentas_app.sql.
- Base única propuesta por John: 0001 y 0002 de services/api aplicadas, vacías, en la base Neon que ya usa el portal (proyecto distinto del que aloja kora_dev). Sin cuentas ni versiones de consentimiento; registro cerrado (política false, POST 503). John informa que Julian ya apunta su configuración a esa base; no verificado desde este equipo. Ver P12.
- services/admin-api no implementa los contratos de Documentación/Contratos. Diferencias en services/admin-api/README.md.
- Corregidas tres incompatibilidades señaladas por Julian antes de unir a main: las rutas /api/v1/mobile pasan a ser doble de prueba montado solo con APP_ENV=test, de modo que el registro v2 y kora.accounts son la única fuente de cuentas; contraseñas administrativas y del doble con la regla acordada de 12 caracteres y cuatro tipos; el doble deja de exigir consentimiento de ubicación y biometría al crear la cuenta.
- Pruebas locales: 11 de admin-api en PostgreSQL 18 desechable; portal con typecheck, lint y 23 unitarias. No se ejecutaron las pruebas de services/api, Flutter ni E2E del portal. Sin CI para portal ni admin-api. Word no actualizados; ninguna fase cerrada.

## 0.16 — 2026-11-28 — CAM-2026-016

- Julian aprobó expresamente el contenido del consentimiento y la política para el piloto cerrado, sujeto a completar pendientes técnicos antes de datos reales. Evidencia con declaración, revisión de origen y hashes en CONSENTIMIENTO_APROBACION.json; actualizado el estado documental sin habilitar registro remoto ni modificar Neon.

- Completado el domicilio del responsable en consentimiento y política: Bucaramanga, Santander, Colombia. Identificación/contacto completos; preparación operativa, revisión y publicación pendientes, sin habilitar datos reales o modificar Neon.

- Política candidata de datos de cuenta y ruta de preparación para Neon: responsable, finalidades, derechos, atención, conservación propuesta y proveedores. Julian autorizó publicar correo/teléfono, aceptó plazos y confirmó piloto cerrado. Domicilio confirmado en Bucaramanga, Santander, Colombia; preparación operativa pendiente; no se declara vigente el texto.
- Se distingue consentimiento documental de habilitación remota: API sigue limitada a pruebas locales, sin cambios de código, contrato, datos o permisos de Neon. No se implementan todavía borrado, autenticación o registro remoto. Word y revisión pendientes.

## 0.15 — 2026-11-28 — CAM-2026-015

- Julian confirma bloqueo de campos durante el envío incierto en Redmi; evidencia y planificación actualizadas. Queda pendiente cambio de versión de consentimiento físico, sin cierre de RF01/F2.

- Prueba física controlada de respuesta 201 perdida y reintento: misma clave/cuerpo y respuesta, una cuenta/credencial/consentimiento/recibo verificados en base local; USB normal restaurado. Validaciones manuales de la APK corregida registradas, sin cierre de fase ni uso de Neon.

- Entrega local actualizada con APK del commit 28b1ba6, compilación Android 46176695557 aprobada e integración HTTP 46176695521 aprobada. ZIP y APK verificados; copia anterior preservada en Descargas/Kora_Pruebas_0.3.0/Anterior_e8751da. La firma debug difiere: instalar requiere desinstalar únicamente Köra pruebas; se pierden preferencias locales y envíos pendientes en memoria. Datos de servidor se conservan. Prueba física del arreglo pendiente.

- El formulario revalida los campos al editarlos después del primer intento, eliminando el error del nombre al corregirlo. Prueba de regresión reproduce el error persistente al editar antes del arreglo y comprueba corrección con tildes/ñ y consentimiento aún obligatorio. Pendiente nueva APK y validación en Redmi; no cambia el contrato ni se envía una cuenta al corregir.

- Aclarado el error de nombre de usuario: permite letras con tildes y ñ, números y espacios; prohíbe explícitamente símbolos y caracteres especiales. Sin cambios de validación, API o datos. Pendiente incorporar a una APK posterior y comprobar el texto en teléfono.
- Pruebas físicas adicionales reportadas por Julian: bloqueo de celular repetido con otro correo, falta de consentimiento/nombre, menor de edad, contraseña sin categorías o demasiado corta y contactos inválidos. Mensajes de contraseña y contactos confirmados; el texto de nombre con símbolos motivó la aclaración anterior. Son reportes manuales, no automatización ni cierre de fase.

- Correo repetido con celular distinto rechazado en Redmi; cuentas sin aumento y celular alternativo aún libre, verificados en base local.

- Duplicado combinado de correo/celular rechazado en Redmi, sin aumento de cuentas verificado. Casos de unicidad individuales y recuperación física pendientes.

- Alta válida en Redmi reportada como Cuenta creada y persistencia verificada: una cuenta, Argon2id, rol pasajera, consentimiento y recibo. Duplicados y desconexión físicos pendientes.

- Seguimiento USB: Redmi autorizado, puerto 8000 redirigido y APK 0.3.0 iniciada; registro desde la interfaz física pendiente.

- Docker Desktop 4.100.1 instalado con éxito; WSL 3.0.5/VirtualMachinePlatform e hipervisor activos, motor Linux 29.9.3 verificado.
- Corregida detección del auxiliar de credenciales tras instalación: PATH del proceso de integración incluye el directorio Docker, sin modificar PATH global.
- Base/API de integración iniciadas en Windows y smoke Dart por HTTP real aprobado: cuenta ficticia, reintento sin duplicar y contacto ocupado rechazado. Datos únicamente en kora_test_mobile; sin utilizar Neon.
- Evidencia local y guía actualizadas; falta teléfono autorizado por USB, revisión humana y funciones pendientes. Sin APK nueva, pruebas destructivas, cambios de alcance o cierre de fase.

## 0.14 — 2026-11-27 — CAM-2026-014

- APP03: formulario móvil conectado a política y alta v2, consentimiento recibido del servidor, respuesta confirmada, errores por campo y reintentos con igual clave/cuerpo en memoria.
- Migración 0002_consent_guard corrige el trigger bajo rol limitado mediante SECURITY DEFINER con search_path fijo, EXECUTE público revocado y función sin escrituras de catálogo. Neon actualizado y verificado en 0002, sin cuentas o consentimiento sintéticos.
- Corregidos conflicto de etiqueta debug del manifiesto y lectura de consentimiento que requería UPDATE por FOR SHARE; el catálogo conserva permisos de solo lectura y el trigger verifica aprobación. CI se repite.
- Dio 5.11.1 fijado; protección de URL y ausencia de logs de formulario. Android 0.3.0+3 debug Köra pruebas con identificador separado y HTTP solo en loopback.
- Configuración, Compose y preparador sintético local separados de Neon; credenciales de operador/ejecución distintas, consentimiento de prueba explícito y sin cuentas de arranque. Script Windows para iniciar/parar y conexión USB.
- CI Android 46096349372 aprobó 33 pruebas y APK; HTTP real 46097071717 aprobó alta/reintento/duplicado con rol limitado; backend 46097071773 aprobó 89 sin omisiones. APK descargada, ZIP y manifiesto verificados; capturas de widgets revisadas.
- Usuario autoriza instalación de Docker/WSL; elevación Windows requerida, sin reinicio automático. Documentación y Word candidatos preparados; revisión visual pendiente. Sin datos reales, sesión, aprobación, corrección de PERF01 o cierre de fase.

## 0.13 — 2026-11-27 — CAM-2026-013

- API02: registro transaccional v2 solo en pruebas sintéticas aisladas; validaciones, Argon2id, consentimiento, rol pasajera y contactos únicos.
- Reintentos con HMAC, bloqueo transaccional, TTL y reproducción de éxito anterior a nueva política; sin migración nueva o cambios en Neon.
- Errores de protocolo controlados, límite inicial por proceso y bandeja de incidentes fuera de base sin secretos. Canal de entrega administrativa pendiente.
- CI 46085546369 aprobó las 83 pruebas sin omisiones: 51 sin PostgreSQL y 32 de PostgreSQL, con REG01–REG11 y doce escenarios sintéticos. Foundation 46085546378 también aprobó. Neon conserva cero cuentas y registro cerrado.
- Estado, decisiones y guía actualizados; Word candidatos locales pendientes de render. Sin APK nueva, sesiones, datos reales o cierre de fase.

## 0.12 — 2026-11-27 — CAM-2026-012

- DB01: kora_dev creada en Neon, migración 0001_api_base y seis tablas vacías con PostGIS; neondb sin cambios de tablas.
- Rol de ejecución nuevo y conexiones de aplicación/migración separadas en .env ignorado; TLS cliente y permisos comprobados. Seguimiento: usuario informa rotación de propietario; conexión directa actual y ejecución separada verificadas. Revocación de credencial anterior no probada.
- Migración actual y sin deriva; salud preparada 200 y registro cerrado 503 en comprobaciones HTTP locales con Neon real. PostgreSQL 18.7/PostGIS 3.6.4 observados; no equivale a repetir las 28 pruebas de CI PostgreSQL 16.
- Guía, evidencia, decisiones, estado y plan actualizados. Word candidatos locales pendientes de render; sin cambios de APK, contratos o despliegue ni cierre de fase.

## 0.11 — 2026-11-27 — CAM-2026-011

- API01: base FastAPI con salud, preparación PostgreSQL/PostGIS y política/puerta de registro cerradas; sin alta o sesiones simuladas.
- Seis tablas compartidas en esquema kora y migración Alembic; unicidad de contactos, integridad y protección de versiones y recibos. Sin datos de arranque o aprobación sintética en aplicación.
- Python 3.12.16 y dependencias fijadas con uv.lock; entorno aislado y conexiones de servicio/migración sin secretos en Git.
- 13 pruebas locales aprobadas, 15 PostgreSQL omitidas por falta de servidor local. CI 46066007419 aprobó las 28 sin omisiones sobre PostGIS real, incluyendo ciclo de migración y restricciones. Compose desechable e imagen con digest fijado.
- Documentación, decisiones y estado actualizados; Word candidatos locales por fallo de render conocido. Sin cambios móviles, despliegue, conexión Neon o cierre de fase.

## 0.10 — 2026-11-26 — CAM-2026-010

- Preparado contrato v2 de política y registro con campos obligatorios, consentimiento explícito, roles seguros, errores, reintentos e idempotencia; v1 conservado con plan de migración.
- Añadidos 49 ejemplos y verificador JSON Schema 2020-12, herramientas fijadas y comprobación de CI separada del verificador inicial. No ejecutan backend ni pruebas de negocio.
- Registrada aceptación general de diseños APP02 por el usuario y tirones como PERF01 pendiente de medición; no se promete corrección automática.
- Julian se declara responsable del tratamiento; borrador de consentimiento y 12 escenarios sintéticos preparados, sin habilitar datos reales.
- Corregida sintaxis YAML del comando pip tras fallo inicial de CI; comprobación de sintaxis añadida al verificador. Ejecución 45941147338 aprobada con verificador inicial, 49 fixtures y forma de 12 escenarios, sin backend.
- Actualizados contexto, decisiones, estado y planificación. Sin cambios Flutter, SQL, conexión Neon o despliegue; consentimiento final y contactos pendientes; responsable declarado por el usuario.
- Word CAM010 preparados localmente; originales conservados hasta resolver el render e inspeccionar candidatos. Ninguna fase cerrada.

## 0.9 — 2026-11-26 — CAM-2026-009

- APP02: pantallas Flutter premium de registro, solicitud, estado y apelaciones, accesibles desde Perfil y con acento personal compartido. App 0.2.0+2.
- Validaciones locales y mensajes de RF01; motivos de apelación, dos oportunidades, una pendiente y fecha de nueva solicitud tras espera de 30 días de rechazo definitivo.
- Sin cuentas locales ficticias ni envío simulado. Estado distribuido no disponible; escenarios de revisión solo en test. Documentos y biometría sin captura, integración aplazada.
- Nueve pruebas nuevas, 20 funcionales locales y CI aprobadas; análisis limpio y APK debug 0.2.0+2 compilada en ejecución 45910392743. Descarga, estructura y hashes verificados; Android físico y backend pendientes.
- Registro documental de decisiones. Word preparados localmente, pero se preservan originales porque el render de Word no termina ni con un control de un párrafo. Contratos sin cambios y fases abiertas.

## 0.8 — 2026-11-26 — CAM-2026-008

- Documentados campos, validaciones, unicidad y mensajes acordados de RF01; teléfono normalizado con código de país y nombre visible no único.
- Primera entrega académica de registro y aprobación; biometría en segunda entrega, sin viajes operativos ni recorte del alcance final.
- Registrado reporte del usuario de funcionamiento general en Redmi Note 15 Pro con Android 16; checklist específico pendiente.
- Actualizados visión, plan, decisiones, trazabilidad, pendientes, estado y plan estructurado. Word 01/02/03 preparados localmente pero sin sustituir los vigentes: renderizador sin LibreOffice y exportación Word sin completar; inspección visual pendiente. Sin código funcional, cambios de contratos o nuevas fechas.

## 0.7 — 2026-11-24 — CAM-2026-007

- Inicializada aplicación Flutter Android, estilo premium oscuro con acento platino y navegación Inicio, Viajes y Perfil.
- Historia APP01: Apariencia con seis colores, selector RGB, vista previa, cancelación, restauración y preferencia local persistida; control de errores y escrituras serializadas.
- Separados tema, estado, repositorio y rutas. Colores semánticos fijos y ajuste de tonos oscuros para lectura.
- SDK y dependencias fijados, lock conservado y pipeline Android para análisis, pruebas y APK debug.
- Resolución directa de Material UI y formato refrescados con Dart 3.14 para reproducir las comprobaciones en Linux.
- GitHub Actions aprobó análisis, once pruebas y APK debug del commit 48033679; artefacto de desarrollo disponible, prueba física pendiente.
- Documentación y Word actualizados; sin cambios de backend o contratos. No se implementan ni simulan verificaciones, ubicación, solicitudes de viaje o alertas.

## 0.6 — 2026-11-24 — CAM-2026-006

- Creadas cinco direcciones visuales: Premium Platino, Premium Órbita, Sencilla Clara, Sencilla Paso a Paso y 3D Trayecto, según distribución elegida por el usuario.
- Añadidas cinco láminas, ilustración 3D original, prototipo navegable local, paletas, guía de interacción y prompts en Documentación/Diseno.
- Prototipo con ambos perfiles, estados de muestra, diálogos, desconexión y movimiento reducido; no implementa viajes, identidad ni alertas reales.
- Selección visual pendiente; se mantienen alcance, fechas, presupuesto y contratos. Registro Word actualizado; no se declara cerrada una fase.

## 0.5 — 2026-11-24 — CAM-2026-005

- Visión revisada para sistema completo y fecha tentativa 14/01/2027.
- Responsabilidad conjunta de backend, 30 h por persona y capacidad conservadora con reserva.
- Presupuesto de referencia del documento principal; discrepancia aritmética registrada.
- Documentación técnica, Word y contratos centralizados en Documentación; versiones anteriores archivadas sin alterar su contenido.
- Matriz de aceptación, pendientes y pasos Codex; contratos parciales sin cambios semánticos.
- No se implementan aplicaciones ni se declara una fase terminada.


## 0.4 — 2026-11-18 — CAM-2026-004

- Registrada entrega requerida antes de la segunda semana de diciembre, usuario en móvil y John Ortiz en web, aproximadamente 30 h semanales por persona.
- Propuestos objetivo interno 06/12/2026, capacidad conservadora, alcance demostrable y presupuesto operativo remoto de 300.000 COP con alternativas.
- Escenario anterior de 20 semanas conservado como antecedente; no se da por aprobado un recorte académico ni financiación.
- Actualizados plan estructurado, referencias de estado y decisiones y registro Word; añadido anexo de entrega de diciembre.

## Revisión F0 — 2026-11-18 — CAM-2026-003

- Revisión del punto de partida y clasificación de instrucciones vigentes, supuestos y pendientes en Documentación/Historial/2026-11-18/docs/DIAGNOSTICO_F0.md.
- Identificación de desactualizaciones, limitaciones del verificador y brechas del contrato para revisión posterior.
- Estado y registro de decisiones actualizados; evidencia añadida al Word de control de cambios.
- Fechas, disponibilidad, presupuesto, alcance, contratos y aplicaciones conservados. F0 no se declara terminada ni se atribuyen aprobaciones.

## 0.2 — 2026-11-18 — CAM-2026-002

- Reorientación de la planificación a Android con interfaces de pasajera y conductora, manteniendo la web administrativa paralela.
- Escenario de 20 semanas desde 23/11/2026 a 11/04/2027, disponibilidad y costos estimados, pendientes de confirmación real.
- Arquitectura, entornos y contrato de sincronización compartida; guía de tareas para Codex.
- Estructura monorepo, archivos de configuración de ejemplo y comprobación documental en CI.
- Actualización de Word de visión, plan y registro; nuevo anexo móvil.
- Köra como nombre provisional renombrable. Publicación registrada únicamente cuando se verifique GitHub.

## 0.1 — 2026-10-31 — CAM-2026-001

- Visión, plan general de 22 semanas y formato de registro de cambios iniciales.

## 30/11/2026

- Incorporada la guía de traspaso a Claude Code, el registro RAID y el inventario de material local sobre la base de integración cc6925c.
