# Decisiones pendientes y recomendaciones

## Aprobación del texto y diez puntos de conductora CON01 R2

04/12/2026 · CON01-R2. Julian declara «Apruebo el texto y confirmo los diez puntos». Quedan aprobados el texto de autorización separado para conductora y los diez puntos con las aclaraciones finales: revisores Julian/John con números completos, conservación aceptada, B1/B2/B3/C1/C2/C3 y licencias vigentes, automóviles desde 1990, sin un año de antigüedad o experiencia; máximo dos apelaciones y espera de 30 días tras rechazo definitivo. Autoriza la migración y las rutas de solicitud. Fuente, revisión y huella en AUTORIZACION_CONDUCTORA_APROBACION.json; SHA256 del texto aprobado 4273957f791f609c12c7c4e37ac4b1afd8c6c24a54499d8aa8449f46711908d2.

La revisión de contenido del responsable queda cerrada para esa versión; no se repite sin cambios materiales. Quedan pendientes publicación técnica del texto en kora.driver_authorization_versions, ampliación de política para datos de solicitud, permisos/migraciones/configuración y pruebas del flujo, incluida correspondencia de la espera tras rechazo definitivo. Este cambio no ejecuta esas operaciones ni acredita autorización individual de participantes o aprobación institucional. Sin escrituras remotas, cambios de account-consent-v1, APK nueva, viajes o cierre de fase. La aprobación documental se distingue de una versión ya operativa en Neon; Word sigue pendiente de actualización verificada.


## Año modelo mínimo de 1990 CON01 R1

04/12/2026 · CON01-R1. Decisión definitiva de Julian: automóviles modelo 1990 en adelante, licencias B1/B2/B3/C1/C2/C3 vigentes y ninguna exigencia de un año de experiencia o antigüedad. Reemplaza las dos interpretaciones anteriores del año mínimo. API y formulario ya cumplen el límite inferior 1990; se retiró el cambio experimental que limitaba al año actual menos uno. Solo se añade una prueba de regresión del límite y se actualiza documentación; sin cambios de código de producto, contratos, migraciones, Neon o despliegues.

Se registran revisión por Julian o John con números completos y aceptación de la conservación propuesta. No se infiere confirmación de los diez puntos ni aprobación del texto final de autorización. El envío continúa sujeto a autorización propia aprobada/configurada. Sin APK nueva, datos reales, cambios de presupuesto/fechas o cierre de fase. Evidencia: CONDUCTORA_DECISIONES_2026-12-04.json. Word del registro sigue pendiente de actualización y revisión visual.


## Respaldo del responsable y operación del piloto DOC26

02/12/2026 · DOC26. Actualización del respaldo y preparación operativa del piloto. Los seis puntos pedidos a Julian (apertura de cuenta por invitación, texto final, condiciones de Neon/Render, atención/supresión manual, base de desarrollo compartida y respuesta genérica a no invitadas) quedan como solicitud pendiente en CONFIRMACION_RESPONSABLE_PILOTO.md y CONSENTIMIENTO_APROBACION.json. No se sustituye la aprobación del 28/11 ni se inventa una respuesta nueva de Julian. La confirmación es respaldo documental, no una bandera o nueva guarda técnica.

El código de REM01 y la respuesta CONTACT_NOT_AVAILABLE ya existen en main. OPERACION_PILOTO_CERRADO.md separa cuatro bloques: Render para registro/invitaciones, Render para portal, Vercel y APK/prueba física. Son tareas por verificar o ejecutar, no resultados de esta actualización. Se conservó el cuerpo de account-consent-v1 con SHA256 6b5e4240586d9a18e768910399dcf70fd01c056e91629fec71df4d30e99da427; no se reescribió el consentimiento inmutable ni se accedió a Neon, Render, Vercel o al teléfono. La documentación declara la base compartida como situación actual y pide respaldo para usarla en piloto; no crea aislamiento ni informa una aceptación ya recibida. Sin datos reales, cambios de contratos, código de producto, presupuesto, calendario o cierre de fase. Word del registro de cambios continúa pendiente de actualización verificada.


28/11/2026 · CAM-2026-016. Julian confirmó domicilio en Bucaramanga, Santander, Colombia. Identificación/contacto del responsable completos, correo y teléfono autorizados para publicación, conservación propuesta aceptada y piloto académico cerrado confirmado; no volver a preguntarlos. Contenido de consentimiento y política aprobado expresamente por Julian, sujeto a completar pendientes técnicos antes de datos reales; no volver a solicitar la misma aprobación salvo cambios materiales. Evidencia en CONSENTIMIENTO_APROBACION.json y ruta técnica en CONSENTIMIENTO_NEON_PREPARACION.md. Falta además confirmar proveedores/países, condiciones del tratamiento internacional, atención de derechos, borrado y copias. No se ha habilitado registro remoto ni publicado consentimiento definitivo. Ver el estado vigente de APP03 en ESTADO.md; los pendientes históricos siguientes no sustituyen las evidencias posteriores.
24/11/2026. Los responsables de coordinación son Julian y John; donde se requiere director, institución o responsable de datos, se debe obtener su revisión real.

| ID | Decisión | Recomendación y evidencia | Momento límite |
|---|---|---|---|
| P01 | Fecha académica oficial | Conservar 14/01/2027 como tentativa; adjuntar comunicación institucional si se confirma. Ambos coordinan con director. | Antes de comprometer entrega oficial |
| P02 | Viabilidad y ausencias | Estimar historias RF01–RF13 y comparar con 352 h de equipo; confirmar vacaciones, festivos y dispositivos. | F1 y revisión semanal |
| P03 | Contratos completos | Completar SRS y brechas de API; responsable y revisor por historia. | Antes de cada implementación dependiente |
| P04 | Detección de vida | Ensayar solución real, licencias, ataques, latencia y costo; OpenCV es candidato de comparación, no solución de vida aprobada. | Puerta F2 antes de aceptar RF04 |
| P05 | Identidad y datos | Definir responsable de tratamiento, consentimiento, retención por dato, retiro, eliminación y acceso administrativo; revisión institucional correspondiente. | Antes de captar datos personales o biométricos |
| P06 | Alertas y atención | Nombrar destinatario, horarios de pruebas, acuse, escalamiento y alternativa sin red; no prometer vigilancia permanente. | Antes de probar alertas con participantes |
| P07 | Protocolo de evaluación | Acordar muestras, ataques, recorridos, métricas, intervalos y autorización del piloto. Sin suficientes casos no certificar FAR/FRR. | Antes de F6 y capturas de evaluación |
| P08 | Infraestructura | Medir recursos y confirmar región, cuotas, recuperación y cobertura de presupuesto antes de activar Render u otro proveedor. | Antes del primer despliegue |
| P09 | Conciliación del presupuesto | Revisar diferencia de 20.000 COP con fuente; conservar montos declarados hasta tramitar corrección. | Antes de aprobación financiera |
| P10 | Distribución Android | Elegir applicationId, Android mínimo y dispositivos soportados; custodiar firma fuera de Git. | F2 y antes de firmar entrega |
| P11 | Validación visual en Android | Premium y color configurable elegidos por el usuario. Revisar la base Órbita, probar contraste, TalkBack y persistencia en teléfono; ampliar los flujos faltantes. Julian y John revisan. | Antes de aceptar interfaz final y distribución |

Estos puntos permiten iniciar análisis y base técnica con datos sintéticos. No equivalen a autorización para recopilar datos reales o realizar el piloto.

## Pendientes del registro y aprobación

26/11/2026 · CAM-2026-008. Confirmados: correo y contraseña, campos compartidos, 18 años cumplidos, nombre no único con tildes/ñ/números/espacios, correo y teléfono internacional únicos y mensajes de RF01. No volver a tratarlos como decisiones abiertas.

Resolver los detalles listados en [RF01_REGISTRO.md](RF01_REGISTRO.md), en especial solicitud/documentos de conductora, revisión administrativa, creación controlada de administradores, consentimiento, canal de incidentes y contrato. La biometría pasa a segunda entrega; P04 sigue pendiente antes de aceptar RF04 y no se autoriza captura real por este acuerdo. La prueba general Android reportada por el usuario no cierra P11 sin sus comprobaciones específicas.

## Actualización de pendientes APP02

Confirmados: Colombia, automóviles, campos documentales obligatorios con integración posterior, estados de revisión, dos apelaciones con motivos y una pendiente, nueva solicitud tras 30 días de rechazo definitivo. Pendientes: contrato y aplicación del plazo en backend, historial, administración y evidencia de entrega. Definir criterios documentales y política de elegibilidad sin inferencia facial de género. El reloj local no autoriza el reingreso. Validación física de APP02 y sincronización Word aún pendientes.

## Contrato y reporte físico CAM 2026 010

El contrato de alta v2 y la política están preparados y se comprueban con 49 ejemplos de esquema. Falta revisión de autores, texto de consentimiento aprobado/responsable/contacto y ejecución de los casos REG01–REG11 en backend y base de pruebas. Las decisiones técnicas de normalización y reintentos están en [CONTRATO_REGISTRO.md](CONTRATO_REGISTRO.md); v1 no se altera ni se presume implementado.

PERF01: el usuario reporta APP02 correcto con tirones. Registrar acción y pantalla, medir en dispositivo físico y modo profile, diagnosticar y volver a probar. No se asume corrección automática al finalizar funciones. Checklist de accesibilidad y persistencia sigue pendiente. El bloqueo conocido de render Word continúa sin cambio externo informado.

## Consentimiento tras declaración del responsable

Responsable declarado: Julian Hernando Perez Villamizar, por indicación del usuario; no volver a pedir su nombre como si no estuviera definido. Completar contacto del proyecto, conservación y eliminación, proveedores/regiones y canal de derechos; revisar y aprobar el borrador antes de personas reales. Los 12 escenarios de datos sintéticos ya están preparados y su ejecución funcional sigue pendiente de backend. [Borrador](CONSENTIMIENTO_CUENTA_BORRADOR.md) y [guía de pruebas](DATOS_PRUEBA_REGISTRO.md).

## API01 y siguiente integración

FastAPI y migraciones ya están inicializados; no volver a proponer crearlos como si no existieran. Revisar la evidencia PostgreSQL de CI y continuar con alta transaccional REG01–REG11. La APK y web siguen sin consumir cuentas reales. Para Neon, preparar rama/base de desarrollo, contraseña regenerada y rol de ejecución con permisos mínimos; no usar pruebas destructivas de la suite contra Neon. Falta consentimiento final y contactos, configuración operativa de incidentes y revisión de John. [BASE_API.md](BASE_API.md).

## Actualización de Neon DB01

Ya están creados kora_dev, PostGIS, migración y rol de ejecución separado; no pedir que se vuelvan a crear. Falta rotar la contraseña propietaria expuesta y actualizar MIGRATION_DATABASE_URL localmente, revisar con John, ampliar evidencia de compatibilidad PostgreSQL 18 si cambia la configuración de CI y preparar respaldo/restauración antes de datos reales. No hay alta funcional ni despliegue. Ver NEON_DESARROLLO.md.

## Verificación tras actualización de credencial

27/11/2026 · Seguimiento DB01/CAM-2026-012. Julian informa actualización de la contraseña propietaria en el .env local. Se verificó conexión directa a kora_dev con neondb_owner, TLS cliente y revisión 0001_api_base; la credencial separada de ejecución sigue preparada. No se consultó con la contraseña anterior, por lo que su revocación no se presenta como prueba independiente. Sustituye el pendiente de actualización local de contraseña indicado anteriormente. Registro y datos reales siguen deshabilitados; revisión de John y Word pendientes.

## Registro transaccional API02

La implementación del alta y los casos REG01–REG11 ya existen para pruebas sintéticas aisladas; las 83 pruebas pasaron en CI (46085546369) y falta revisión cruzada. No volver a proponer crearlos desde cero. La actualización local de credencial propietaria ya fue verificada. Antes de datos reales siguen pendientes texto de consentimiento aprobado y contactos, canal/destinatario/retención de incidentes y endurecimiento operativo. Bandeja local de incidencias no equivale a entrega. Integración de APK y web, sesiones, aprobación y PERF01 pendientes. Ver REGISTRO_BACKEND.md.

## Integración móvil APP03

Cliente HTTP v2, controlador de registro y preparador local ya implementados. Falta verificar workflows de HTTP real/Android, completar Docker Desktop/WSL en este Windows y autorizar el Redmi por USB para la prueba física. No sustituir base local por Neon para evitar esos requisitos. La variante debug Köra pruebas usa applicationId dev.kora.kora_mobile.integration y puede coexistir con la anterior. Confirmación de registro no equivale a sesión. Seguimiento y pasos en INTEGRACION_MOVIL.md.

APP03 verificado: CI HTTP real, Android y 89 pruebas backend aprobados; Neon migrado a 0002 y cerrado. Ya no falta implementar o verificar esos workflows. Falta habilitar VirtualMachinePlatform/WSL como administrador, completar Docker y autorizar el Redmi por USB. ADB está instalado; scripts/integration.ps1 Init se ejecutó correctamente preservando configuración. Instalador verificado y guía en Descargas/Kora_Herramientas.

## Entorno local verificado el 28 de noviembre

28/11/2026 · CAM-2026-015 · Seguimiento local de APP03. WSL 3.0.5 y VirtualMachinePlatform ya están habilitados, con hipervisor activo. Se reinstaló Docker Desktop 4.100.1 por usuario con código 0 y se verificó motor Linux 29.9.3. La sesión anterior no encontraba docker-credential-desktop; Find-Docker ahora añade el directorio del ejecutable al PATH de su propio proceso, sin cambiar PATH global.

scripts/integration.ps1 Start creó el entorno local, aplicó 0001/0002 y comprobó ausencia de deriva. API en 127.0.0.1:8000 y base kora_test_mobile listas, con credencial limitada y consentimiento test-mobile-account-v1. El transporte Dart/Dio ejecutó HTTP real en Windows: alta sintética, mismo UUID al reintentar y rechazo del contacto duplicado. Se conserva una cuenta ficticia y un recibo, solo rol pasajera y catálogo de consentimiento sin UPDATE. No se usó Neon para esta comprobación.

La instalación y ejecución local ya no están pendientes. ADB no detectó teléfono: falta conectar/autorizar el Redmi y probar la APK física. La guía usa ahora +57 3115550100, válido y libre al comprobar, porque +57 3015550100 quedó utilizado por el smoke local. No enviar SMS ni usar datos reales. El registro real, inicio de sesión, aprobación, canal administrativo y PERF01 continúan pendientes. No se cierra fase ni se atribuye revisión de John. Evidencia: APP03_EVIDENCIA_LOCAL_2026-11-28.json.

## Alta válida reportada desde Redmi

28/11/2026 · Seguimiento CAM-2026-015. El usuario confirma que el Redmi mostró Cuenta creada al registrar los datos sintéticos indicados. Una consulta de solo lectura a kora_test_mobile verificó una cuenta coincidente, credencial con hash Argon2id, únicamente rol pasajera, aceptación positiva de test-mobile-account-v1 y un recibo de idempotencia. Teléfono normalizado coincidente. No se publican hash, contraseña o identificador de cuenta.

La carga del consentimiento y el alta válida desde el teléfono quedan comprobadas mediante reporte del usuario más persistencia verificada; no se presenta como automatización de UI Android. Duplicados, desconexión/reintento y cambio de consentimiento en teléfono siguen pendientes, aunque cuenten con pruebas automatizadas separadas. No acredita sesión, habilitación de conductora, datos reales o cierre de fase. Evidencia: APP03_REGISTRO_FISICO_2026-11-28.json.

## Base única y convergencia de APIs

28/11/2026 · CAM-2026-017. P12, por acordar entre Julian y John:

- Confirmar por escrito que la base del portal es la compartida de desarrollo y qué ocurre con kora_dev. Verificar desde el equipo de Julian migrate current en 0002. No es un entorno de piloto: sigue vigente separar entorno y secretos antes de personas reales.
- Crear en esa base un rol de ejecución con permisos mínimos como en DB01; hoy ambas APIs usan el propietario.
- Convergencia de services/admin-api hacia services/api o permanencia como servicio separado; estados de viaje y alerta, eventos e idempotencia siguen sin conciliar. /api/v1/mobile ya solo existe en pruebas; retirarlo al implementar solicitud de conductora y viajes en services/api, enlazando drivers y trips con kora.accounts.
- Identidad administrativa: el portal usa admin_users en public; kora.account_roles ya prevé el rol admin. Sustituir los cuatro usuarios sintéticos antes de cualquier despliegue.
- Reparto de accounts:view por rol y resto de permisos del portal, sin respaldo del SRS.
- CI para apps/admin-web y services/admin-api; el verificador local falla si existe apps/admin-web/node_modules porque recorre sus README. Actualizar Word.

## Seguimiento de WEB01

01/12/2026. Tras WEB01 quedan, además de P12:

- Repetir el flujo con ambas API por HTTP (puertos 8000 y 8001) y el portal sin adaptador simulado, y con el alta hecha desde Android por Julian.
- Roles de ejecución kora_api_app y kora_portal_app creados en la base compartida el 01/12/2026. Falta que los servicios desplegados los usen (DATABASE_URL en Render) y probar con ellos las escrituras del portal y un alta remota.
- Alta remota contra Neon, a cargo de John desde el 01/12/2026. REM01 dejó el modo pilot con invitaciones probado en local. 0003 aplicada en Neon y rol kora_api_app creado el 01/12/2026; API desplegada en Render y APK compilable contra ella el 02/12/2026. John informa el 02/12/2026 que Julian autoriza habilitar el registro; account-consent-v1 quedó registrado en Neon ese día. Falta la confirmación escrita de Julian, las variables de piloto en Render, las invitaciones, y ensayar la supresión manual y el canal de derechos. Además: límite de intentos compartido y consciente del proxy, despliegue HTTPS de services/api, política publicada, versión real account-consent-v1 registrada por quien migra, prueba remota con participantes ficticias y revisión de Julian del mensaje para no invitadas.
- El verificador documental local también falla si existen los .venv de services, por la misma causa que node_modules; en CI no ocurre.
