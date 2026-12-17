# Bitácora de continuidad de Codex

## 2026-12-17 · Entrega verificada de APK 0.3.1

- Objetivo cumplido: APK HTTPS actualizada con el cliente de apelaciones en Descargas/Kora_Apelaciones_0.3.1, con guía y Procedencia.json. Rama `codex/apelaciones-rechazo-definitivo`; commit de fuente `61075506edf86c31e897e8e11e8c25394510f936`, publicado y comparado con su SHA remoto. Este cierre solo añade evidencia documental; HEAD se obtiene con git log -1 y se comunica al entregar.
- [Android 50136851491](https://github.com/0kamiTori/Kora/actions/runs/50136851491) aprobado: formato, análisis, 58 pruebas, dos capturas opcionales omitidas, APK sintética local y APK HTTPS. Foundation/API PostgreSQL/integración móvil/portal también aprobaron ese commit en GitHub. Local: pub get con lock, Foundation, contrato v2 y diff --check aprobados. Sin repetir pruebas destructivas o modificar Neon.
- Artefacto HTTPS 17155368952 descargado con el conector GitHub y materializado en Descargas. ZIP SHA256 65c90e7ff410460c3dcc934f726d0ef82641807980b37676642d54215bcfc9dc igual al digest remoto. APK SHA256 6f66f7bb9e3b4a7d0a1061a765efdbba4bd00e5cbce650d3d4705157fac5ff12. Manifiesto 0.3.1-integration/código 4, package esperado, minSdk 24/targetSdk 36, Internet y HTTP global deshabilitado; URI HTTPS encontrada en Dart compilado. [Procedencia](../../Documentación/APK_APELACIONES_2026-12-17.json).
- Certificado extraído distinto de la APK anterior guardada en este equipo; no se conoce la firma actualmente instalada en el teléfono. Guía explica conflicto de firma y pérdida de sesión/preferencias/envío local al desinstalar; no se ejecutó instalación/desinstalación. Sin verificación apksigner local por SDK ausente; comparación de certificado y digest no se describen como una comprobación criptográfica independiente.
- Servicios de salud móvil/administrativo respondieron 200; readiness móvil respondió 200 tras el timeout inicial. No se comprobó el commit desplegado ni se desplegaron las API o el portal. DT02 continúa en PR #10 abierto. La APK no sustituye esas operaciones ni la prueba física.
- Documentos: entrega/procedencia, ESTADO, CHANGELOG y esta bitácora actualizados. Sin cambios de alcance/requisitos/arquitectura/costos/fechas; Word conservado. Archivo personal untracked, configuraciones, scripts auxiliares y URLs temporales de descarga quedan fuera de Git. Segundo worktree intacto. Solo las rutas documentales propias se preparan para publicar este cierre y actualizar PR #10.

### Top 3 siguientes tareas

1. Instalar la APK en el Redmi y registrar resultado físico; conservar envíos pendientes antes de decidir reinstalar por firma.
2. Revisar e integrar PR #10 y comprobar despliegue/configuración de ambas API y portal antes de probar toda la regla de 30 días con una cuenta autorizada.
3. Recorrer las dos apelaciones y rechazo definitivo en teléfono/portal, separando evidencia física y de servidor de la compilación CI.

## 2026-12-17 · Preparación de APK de apelaciones

- Objetivo: entregar en Descargas una APK actualizada de DT02 para el Redmi con Android 16. Rama conservada `codex/apelaciones-rechazo-definitivo`, HEAD inicial `57248ed109c589b9fdfc3a7c6472bceb1726519c`. Tras fetch: tres commits propios frente a main b6f2017, sin commits remotos exclusivos; sin conflictos que integrar. El archivo personal untracked se conserva fuera de publicación.
- Cambio coherente: versión 0.3.1+4 y compilación adicional de CI contra la API HTTPS del piloto, conservando el artefacto de integración local. SDK Flutter fijado; sin actualizar dependencias, credenciales, reglas o contratos.
- Entorno: Flutter 3.50.1/Dart 3.14.0 presentes; faltan cmdline-tools y SDK Android de compilación. pub get --enforce-lockfile aprobado. Se usa GitHub Actions, cuya ejecución anterior sobre 57248ed aprobó Android/API/integración/portal/Foundation; no se presenta como prueba de este cambio nuevo.
- Servicios: liveness de API móvil y salud administrativa respondieron 200 tras un primer timeout de readiness. No acreditan revisión desplegada. PR #10 abierto; no se cambian despliegues o Neon para construir la APK.
- Compilación/artefacto/Descargas: pendientes de verificar en una entrada de cierre. Se actualizan CHANGELOG y ESTADO. Sin cambios de alcance, arquitectura, costos, fechas o requisitos que requieran Word.
- Estado Git: cambios propios acotados a versión, workflow y documentación; publicación de cada cambio en esta rama con comprobación SHA. Sin tocar segundo worktree, claves de firma ajenas ni archivos personales.

### Top 3 siguientes tareas

1. Verificar CI y artefacto HTTPS, descargar y comparar huella/manifiesto/firma, dejar la APK y guía en Descargas.
2. Comprobar despliegue de DT02 en ambas API y portal antes de validar el flujo real.
3. Probar instalación y recorrido de apelaciones en el Redmi, con evidencia física separada de CI.

## 2026-12-17 · Publicación de DT02 y respaldo en GitHub

- Bogotá. Rama `codex/apelaciones-rechazo-definitivo`, HEAD inicial `b6f2017` al día con origin/main tras fetch. Se publicaron [DT02](https://github.com/0kamiTori/Kora/commit/f70e097afea712f516e885350968686be1c3965f) en 22 rutas y [el ajuste de formato](https://github.com/0kamiTori/Kora/commit/0cb05314d44f053cf773d2acc54dc17afcc1bbf2) en tres archivos Dart. En cada push se comprobó la igualdad del SHA local y remoto. Se conservó fuera de Git el archivo personal sin rastrear.
- El primer push pasó Foundation, API PostgreSQL, integración móvil y portal. [Android](https://github.com/0kamiTori/Kora/actions/runs/50124503901) se detuvo en el formato. Se reprodujo el error y se aplicó el formateador del SDK fijado. Resultado local posterior de dart format, 35 archivos sin diferencias. Análisis de Flutter sin incidencias. Consultar [Android tras el ajuste](https://github.com/0kamiTori/Kora/actions/runs/50124982042) y los controles del PR para el resultado vigente.
- La preferencia del usuario queda en AGENTS.md y [CONTINUIDAD_GITHUB](../../Documentación/CONTINUIDAD_GITHUB.md). Cada cambio propio se registra, publica y verifica en su rama. La guía explica cómo guardar el historial de esa rama y recuperarlo en una carpeta nueva. El identificador de esta actualización documental se consulta con `rtk git log -1` en su revisión y se comunica al entregar.
- Sin cambios de producto adicionales, migraciones, despliegues manuales, datos reales ni prueba física. No cambian el alcance, los requisitos, la arquitectura, los costos ni las fechas. Se mantienen las evidencias locales de la entrada siguiente.

### Top 3 siguientes tareas

1. Revisar el PR y comprobar la integración de DT02 antes de preparar el despliegue.
2. Verificar configuración y permisos de las dos API y completar AUD-RF01 con teléfono y portal.
3. Preparar RF03 con identidad común, asignación única e historial persistente.

## 2026-12-17 · DT02 / AUD-RF02 · Apelaciones de conductora

- Bogotá. Base `b6f2017` con PR #9 integrado, sin diferencia frente a origin/main al retomar. Rama inicial `codex/continuidad-documentacion`. Rama de trabajo `codex/apelaciones-rechazo-definitivo`. Objetivo cumplido localmente según la regla aprobada el 04/12.
- La API administrativa guarda la fecha de nueva solicitud solo si rechaza la segunda apelación. La API móvil descarta fechas antiguas de rechazos apelables y vuelve a verificar la espera al recibir el PUT. Se conservan autorización, motivos, historial, roles y esquema 0005. Android distingue el rechazo definitivo y usa la habilitación del servidor. El portal actualiza el detalle al reabrirlo y avisa antes de decidir la última apelación.
- Python 3.12.16 con entornos separados y PostGIS 16-3.7 de CI en contenedores temporales locales, APP_ENV=test, bases kora_test_dt02 y kora_test_dt02_admin. Pasaron pytest de services/api (132) y services/admin-api (17, aviso de obsolescencia de AnyIO en Starlette), y Ruff de los archivos modificados de services/api. Los 23 y 4 casos específicos están incluidos en esos totales.
- Comprobación adicional con TestClient de ambas API, sesión sintética, una misma base local y reloj de prueba en el servicio de solicitudes. Alta, ingreso, tres decisiones, dos apelaciones, bloqueo de duplicados y de tercera apelación, historial, bloqueo un microsegundo antes del plazo y nueva solicitud al cumplirlo. El primer ensayo del guion local omitió la clave HMAC de prueba requerida para el ingreso. Se repitió correctamente con clave efímera. El guion auxiliar quedó fuera de Git.
- Flutter 3.50.1, análisis sin incidencias y 58 pruebas aprobadas. Dos capturas visuales opcionales omitidas. Dos pruebas nuevas inicialmente buscaron elementos sin desplazar la lista. Tras corregir el desplazamiento pasó la batería completa.
- Portal con Node 26.13.1, npm ci con lock, typecheck, lint, 25 pruebas Vitest y build de pruebas aprobados. Playwright de solicitudes en Chromium 1140 con datos sintéticos, 4 de 4. El instalador se bloqueó en la extracción y el primer intento no encontró el navegador. Se verificó el archivo descargado, se extrajo en .qa y se repitió correctamente con PLAYWRIGHT_BROWSERS_PATH. El instalador original se detuvo.
- Foundation, sus cuatro pruebas y git diff --check aprobados. El verificador de registro v2 validó 49 ejemplos de esquema y la estructura de 12 escenarios, sin ejecutarlos contra los servicios.
- Estado Git de trabajo con cambios locales sin stage ni commit. Se preservó el archivo de texto ajeno sin rastrear. No se modificó el segundo worktree. Sin despliegues, acceso a Neon, APK, prueba física ni nueva ejecución de CI. Se actualizan guía, RAG, ESTADO y CHANGELOG. Sin cambios de requisitos, alcance, arquitectura, presupuesto ni fechas que requieran modificar Word o DECISIONES.

### Top 3 siguientes tareas

1. Verificar en el entorno autorizado el despliegue de ambas API, los permisos, la versión de autorización y la procedencia de la APK.
2. Validar en teléfono y portal la misma cuenta, motivos, correcciones y apelaciones con evidencias separadas y revisión de Julian y John. No ejecutar fixtures de pruebas en Neon.
3. Preparar RF03 sobre la identidad común, con asignación única, permisos e historial persistente. El inicio operativo requiere identidad y prueba de vida vigentes.

## 2026-12-16 Sincronización y continuidad compartida

- Zona: America/Bogota. Objetivo: incorporar main y publicar el contexto RAG para trabajar desde GitHub; sin ampliar el alcance de producto.
- Rama inicial: codex/aprobacion-autorizacion-conductora, HEAD fc01f30471843a30200a68b613e3ad92835c69df. Rama nueva: codex/continuidad-documentacion. Base tras pull: a21b6231c7d576db96d7e16c9126a4851e847de3.
- Fetch y comparación: 0 commits locales exclusivos / 3 remotos; sin solapamiento con AGENTS y docs/rag pendientes. Pull --ff-only origin main aprobado sin conflictos. No hubo resolución de conflictos ni cambios en el segundo worktree.
- Preservado: documento de texto untracked ajeno, sin inspeccionar ni incluir en stage. Secretos y entornos locales no publicados.
- Cambios: router AGENTS y cuatro documentos de auditoría/continuidad; guía CONTINUIDAD_GITHUB, enlaces y entradas vigentes en README/índice/guía/ESTADO/CHANGELOG. Foundation acepta solo Markdown docs/rag y excluye dependencias generadas de enlaces; cuatro regresiones en workflow. DT01 y DT09 resueltas.
- Pruebas aprobadas: unittest del verificador (4); Foundation; contrato v2 (49 fixtures + forma de 12 escenarios, sin ejecutar escenarios); comando de autorización (2, 1 PostgreSQL excluida). Primer intento de contratos falló por PyYAML ausente; se resolvió en .qa/contracts-venv ignorado con requisitos exactos, sin mezclar dependencias con las API. Un intento inicial de pytest usó una ruta relativa incorrecta; corregida antes de obtener el resultado citado.
- Decisiones: respetar reglas y autorizaciones ya confirmadas; esta historia no cambia alcance, arquitectura de producto, contratos, costos o fechas. Se conserva Word sin actualizar: conciliación histórica sigue pendiente.
- Despliegue/dispositivo: no ejecutados. Sin acceso de escritura a Neon, migraciones, datos reales, APK o cambios de configuración remota. No se enviaron mensajes a terceros.
- Bloqueadores: DT02 aún abierta; falta comprobar operación remota y recorrido Android/portal. La funcionalidad de producto a abordar se consultó al usuario; esta entrega se limita a sincronización y continuidad documental.
- Publicación observada: commit `0607613dfceef57c009ce338a8202bbf878309b4` subido a origin/codex/continuidad-documentacion; [PR #9](https://github.com/0kamiTori/Kora/pull/9) abierto hacia main, sin conflictos según GitHub. [Foundation 49850699450](https://github.com/0kamiTori/Kora/actions/runs/49850699450) aprobó ese commit. Esta entrada se confirma en un commit documental posterior; la integración final se consulta en el PR, sin anticipar aquí su resultado.
- Estado Git de cierre documental: stage revisado por 14 rutas explícitas; el archivo untracked ajeno quedó fuera del commit. Los cambios propios están versionados en la rama de continuidad, cuyo HEAD exacto se obtiene con git log -1; la actualización de esta entrada no altera código ni contratos. La comprobación final de sincronía y la integración se informan al entregar.

### Top 3 siguientes tareas

1. Corregir AUD-RF02/DT02: dos apelaciones y espera de 30 días solo desde rechazo definitivo, con pruebas de servidor y cliente.
2. Verificar permisos, configuración y sesión real para el recorrido teléfono→API→Neon→portal, sin fixtures destructivas sobre la base remota; registrar fuente de APK y evidencia separada.
3. Acordar y construir la primera historia de viaje sobre identidad común; persistencia de eventos, GPS e identidad/vida se planifican por sus criterios y autorizaciones, no por vistas simuladas.

## 2026-12-14 Auditoría de reactivación

- Zona: America/Bogota. Rama conservada: `codex/aprobacion-autorizacion-conductora`.
- HEAD: `fc01f30471843a30200a68b613e3ad92835c69df`; origin/main auditado: `a21b6231c7d576db96d7e16c9126a4851e847de3`.
- Base de análisis: código remoto leído con git show y código local, manifests/locks, GitHub Actions, contratos y documentación por dominio.
- Sincronización: 0 commits locales exclusivos frente a main, 3 remotos; upstream propio a la par. Antes de documentar: diff y stage vacíos; un archivo de texto untracked ajeno preservado.
- Hallazgos: últimas ejecuciones consultadas verdes; comando driver_authorization ausente en local; publicación de driver-authorization-v1 documentada en remoto, configuración/prueba remota pendientes de verificar; espera de rechazo definitivo inconsistente; eventos WebSocket volátiles; viajes y biometría reales no integrados.
- Entorno: .env de API presente; se revisaron únicamente nombres de variables. Otros .env de módulos no hallados en rutas auditadas; Flutter existe fuera del PATH. No se comprobaron Docker activo, SDK completo o teléfono.
- Verificaciones: verificador documental aprobado antes de crear docs/rag. La guardia de carpeta canónica rechaza docs/ después: incompatibilidad conocida de la solicitud, registrada como DT09, sin alterar scripts. No se ejecutaron compilaciones de aplicación o pruebas de escritura en bases.
- Archivos generados: AGENTS.md y los cuatro documentos docs/rag. Por el límite expreso de esta auditoría solo se escriben los cinco archivos solicitados; CHANGELOG.md y Documentación/ESTADO.md se conservan intactos. No hay commit/push ni actualización automática de rama en esta tarea.
- No se alteraron .env, SDK, dependencias, locks, migraciones, contratos, despliegues, datos remotos o el segundo worktree. No se emitieron mensajes a terceros.
- Limitaciones: evidencia CI no equivale a operación real; no se auditaron los servicios en vivo. Algunas narrativas existentes están desactualizadas. Word sin actualizar en esta ejecución de archivos Markdown.

### Top 3 siguientes tareas

1. Preservar documentos nuevos y el untracked ajeno; crear rama de continuidad, sincronizar los tres commits remotos tras comprobar conflictos y habilitar en el verificador la excepción exclusiva docs/rag. No reset/clean ni pull a ciegas.
2. Corregir y probar la espera desde rechazo definitivo tras máximo dos apelaciones; cerrar el recorrido móvil→API→Neon→portal y verificar autorización/permisos antes de captura de solicitudes.
3. Definir la primera historia de viaje sobre la identidad común, con contrato, idempotencia y permisos; evaluar viabilidad biométrica/GPS en paralelo antes de autorizar inicio. Eventos durables son dependencia de seguimiento/alertas.

## Plantilla obligatoria para la próxima sesión

Copiar al inicio una entrada nueva, conservar las previas y completar solo hechos observados:

```text
Fecha y zona:
Objetivo / historia / RF-RNF-RSEG:
Rama y HEAD inicial:
Remoto comparado y fuente de evidencia:
Cambios previos preservados:
Implementado / archivos modificados:
Decisiones y aprobaciones existentes aplicadas:
Comandos y pruebas: aprobadas / fallidas / omitidas:
Entorno de pruebas y control de destino:
Despliegue / dispositivo realmente comprobados:
Limitaciones y bloqueadores activos:
Documentación y Word actualizados o pendientes:
Commits / PR / artefactos y hashes:
Estado final de git y cambios sin confirmar:
Top 3 de la siguiente sesión:
```

Cerrar cada futura sesión de desarrollo actualizando esta bitácora, CHANGELOG y ESTADO; actualizar arquitectura/requisitos solo si cambian. Nunca introducir secretos, datos de participantes, ubicación, rostros o conversaciones privadas. No inventar aceptación académica o atribuir una aprobación nueva a un texto de solicitud.
