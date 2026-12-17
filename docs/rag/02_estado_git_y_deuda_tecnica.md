# Estado Git builds y deuda técnica

## Actualización del 17/12/2026

La base b6f2017 incorpora el PR #9. DT02 corregida, probada y publicada en la rama `codex/apelaciones-rechazo-definitivo`. Se conservan el esquema 0005 y los campos de respuesta. Queda validar el despliegue y el recorrido en teléfono y portal. DT03 a DT08 siguen abiertas. Evidencia y límites en [bitácora](04_bitacora_sesiones.md).

## Continuidad vigente 2026-12-16

- Se creó `codex/continuidad-documentacion` conservando AGENTS.md y los cuatro archivos RAG locales. El archivo untracked ajeno permanece fuera del stage y de la publicación; el segundo worktree no se modificó.
- Fetch confirmó `origin/main` en `a21b6231c7d576db96d7e16c9126a4851e847de3`, con 0 commits locales exclusivos y 3 remotos. Los archivos cambiados remotamente no se solapaban con los documentos pendientes.
- `rtk proxy git -c credential.interactive=false -c core.askPass=false pull --ff-only origin main` incorporó esos tres commits sin conflictos. DT01 resuelta: comando de publicación de autorización disponible en esta copia. No se ejecutó contra Neon.
- DT09 resuelta: `validate_foundation.py` admite solo Markdown dentro de `docs/rag`; sigue rechazando `Documentacion`, `contracts`, otros contenidos de `docs` y carpetas/contratos dentro de RAG. Cuatro pruebas de regresión incluidas en Foundation. El barrido de enlaces excluye entornos, dependencias y salidas generadas.
- Pruebas locales aprobadas: cuatro del verificador y validación Foundation; contrato v2 con 49 fixtures y forma de 12 escenarios, sin ejecutar escenarios contra servicios; dos pruebas del comando incorporado por pull (una PostgreSQL excluida).
- La primera comprobación de contratos con la .venv del API falló por PyYAML ausente. Se creó `.qa/contracts-venv` ignorado con las siete versiones exactas de `scripts/requirements-contracts.txt`; comprobación posterior correcta, sin mezclar dependencias con las API.
- Sin migraciones, despliegues, pruebas con datos reales, cambios de contratos de producto, APK o verificación física. DT02 y DT03–DT08 siguen pendientes; el contenido histórico inferior no describe el Git actual.
- Entrada de trabajo compartido: [CONTINUIDAD_GITHUB](../../Documentación/CONTINUIDAD_GITHUB.md). La publicación y referencias finales se registran en 04; no inferirlas de esta instantánea previa al commit.

## Auditoría histórica 2026-12-14

Auditoría de solo lectura del 2026-12-14. No se hizo pull, merge, checkout, stash, commit, push, instalación de dependencias, migración o despliegue. Las escrituras de esta ejecución son documentación. No se tocaron archivos de aplicación.

## Contraste antes de generar documentos

| Referencia | Estado observado |
|---|---|
| HEAD local | `fc01f30471843a30200a68b613e3ad92835c69df` |
| Rama activa | `codex/aprobacion-autorizacion-conductora` |
| Upstream propio | origin/codex/aprobacion-autorizacion-conductora, mismo commit, 0 adelantados / 0 atrasados |
| origin/main tras fetch | `a21b6231c7d576db96d7e16c9126a4851e847de3` |
| HEAD contra main | 0 commits exclusivos locales, 3 exclusivos remotos; no divergencia |
| Cambios tracked sin stage | Ninguno: `git diff` vacío |
| Stage | Ninguno: `git diff --cached` vacío |
| Archivo untracked previo | `Saludo a Camila - 1000 repeticiones.txt`; preservado, contenido no inspeccionado |
| Segundo worktree | Kora-Claude, rama codex/traspaso-claude en cc6925c; no se modificó |

Se ejecutaron `git fetch --all --prune`, status -sb, branch -vv, log gráfico -n 25, logs en ambos sentidos y rev-list --left-right --count. Los tres commits ausentes localmente son:

1. `704ca69`: merge del PR #8, aprobación final de conductora. Su contenido ya estaba en HEAD; falta el commit de integración en la historia local.
2. `2f6da1a`: comando de publicación de autorización y política v1.1. Añade `services/api/src/kora_api/driver_authorization.py` y su prueba, ausentes en esta copia local.
3. `a21b623`: constancia documental de publicación en Neon.

Diff HEAD→main: cinco archivos, 225 inserciones y 7 eliminaciones: CHANGELOG, política, guía de conductora y los dos archivos Python anteriores. Los manifiestos/locks de ambos servicios, web y móvil no difieren entre HEAD y main. No hay pom.xml pertinente: los módulos reales son Python, npm y Flutter/Gradle.

### Ramas locales

Además de la activa, mantienen el mismo tip de sus upstreams: base-api-postgresql (2f0a3fe), condiciones-piloto-cerrado (2a479e5), consentimiento-cuenta-neon (925f6f1), contrato-registro-v2 (3f2385e), entorno-local-app03 (ebefc98), entrega-diciembre (5137c02), integracion-registro-movil (47765c2), mensaje-nombre-registro (befdf69), mobile-premium-apariencia (4f5e464), pantallas-registro-apelaciones (25a9afc), preparacion-neon (e3e8fb5), propuestas-diseno-movil (de026c1), registro-transaccional (02e012b), requisitos-conductora-antiguedad (db04484), vision-sistema-completo (a5d7424). `codex/base-movil` en a75c424 sigue origin/main y está 77 commits detrás. `codex/requisitos-registro-rf01` en 4f5e464 no muestra upstream. `codex/traspaso-claude` sigue origin/codex/base-compartida-web-movil en cc6925c y está ocupada por el segundo worktree. Estar a la par de una rama histórica no implica estar al día con main; no borrar o fusionar por esa razón automáticamente.

PR #8 figura integrado el 04/12; #7 y #6 también están integrados. No se atribuyen PR nuevos a commits directos sin evidencia.

## Entorno sin secretos

Solo se compararon nombres de variables y existencia de archivos; no se exportaron valores. `services/api/.env` existe; faltan allí las claves activas REGISTRATION_MODE e INCIDENT_DIRECTORY presentes en el ejemplo local. Su ausencia usa defaults; no demuestra un fallo ni autoriza habilitar pilot. No se hallaron .env, .env.local o .env.render en las rutas auditadas de services/admin-api ni apps/admin-web. No asumir que los secretos de otro equipo o Render estén en este equipo.

Existen `services/api/.local/integration/connection.env`, la .venv del API y Flutter en `C:/Users/julia/develop/flutter/bin/flutter.bat`. uv, Node/npm, Docker y adb son resolubles en esta sesión; Flutter no aparece en PATH, pero su archivo existe. No se comprobó daemon Docker activo, SDK/NDK completo ni dispositivo conectado. El inventario combinado devolvió código 1 por comandos opcionales no encontrados; sí produjo los resultados citados. No equivale a un build fallido.

## CI remoto y evidencia de compilación

Fuente: GitHub Actions consultado el 14/12; último cambio de main registrado el 04/12. No hay fallo confirmado en las últimas ejecuciones obtenidas:

| Workflow | Revisión / ejecución | Resultado y alcance |
|---|---|---|
| Foundation | a21b623 / 47359409671 | success; documentación y contratos, no producto |
| API PostgreSQL | 2f6da1a / 47359048868 | success; Ruff y pytest con PostGIS desechable |
| Mobile API integration | 2f6da1a / 47359048742 | success; transporte Dart→API local sintética, no teléfono remoto |
| Portal/admin API | 2f6da1a / 47359048800 | success; pruebas de ambas API, typecheck/lint/unitarias/Playwright |
| Android | workflow inspeccionado; referencia previa f183d6b / 47273281850 | La revisión anterior del repositorio acreditó éxito; la consulta específica por workflow no fue admitida por el conector en esta auditoría. No se presenta como un nuevo build local |

Las rutas on.push/pull_request filtran componentes: a21b623 es documental y no disparó todas las compilaciones. Android usa Flutter 3.50.1, Java 21 y genera APK debug con URL sintética loopback. Esa APK no acredita una entrega remota de piloto ni firma estable. Portal CI no ejecuta explícitamente `npm run build`: typecheck y navegador sobre desarrollo no sustituyen comprobar el paquete de producción de Vercel.

No se reconstruyeron aplicaciones ni se ejecutó pytest en este corte para evitar escritura en artefactos y bases durante la auditoría. Antes de crear docs/rag se ejecutó el verificador documental local con la .venv existente: aprobado. No se infieren resultados de pruebas a partir de la mera existencia de archivos.

## Deuda técnica priorizada

| ID | Hallazgo / evidencia | Acción futura, no aplicada |
|---|---|---|
| DT01 | Falta el comando driver_authorization en HEAD, presente en origin/main | Sincronizar en rama de continuidad conservando documentos nuevos |
| DT02 | `routers/admin.py` asigna next_application_at a cualquier rejected; `driver_applications.py::_can_submit` no exige rechazo definitivo | Ajustar semántica y probar dos apelaciones + espera desde decisión definitiva |
| DT03 | `admin-api/app/realtime.py` conserva _history en deque | Persistir eventos/secuencia y recuperación tras reinicio; outbox/reintentos |
| DT04 | Android Viajes es marcador; rutas móviles del portal son test-only | Implementar contrato común de viajes y enlazar IDs reales de kora |
| DT05 | Motor biométrico devuelve None fuera de simulación test | Evaluar e integrar identidad y vida reales, sin inferir género del rostro |
| DT06 | Limitadores por proceso; operación detrás de proxy pendiente de comprobar | Política de origen confiable y limitación compartida con pruebas de abuso |
| DT07 | Word/visión/estado contienen antecedentes tratados como presentes | Conciliar fuentes y renderizar Word antes de entregar; no pedir aprobaciones ya registradas |
| DT08 | .env.example de API conserva comentario de API01 anterior a sesiones/conductora | Revisar ejemplos y aprovisionamiento sin copiar secretos ni habilitar datos reales |
| DT09 | Nuevos docs/rag chocan con `scripts/validate_foundation.py:46`, que prohíbe ROOT/docs | Permitir explícitamente solo docs/rag sin descentralizar Documentación; código del verificador NO se modifica en esta tarea |

DT09 es una incompatibilidad introducida por la estructura documental explícitamente solicitada, no un fallo de CI anterior al stand by. Se debe resolver antes de subir estos documentos a una rama que deba pasar Foundation.

## Secuencia exacta para retomar sin perder trabajo

Estos son comandos propuestos, no ejecutados por esta auditoría:

1. Revisar `rtk git status -sb`, `rtk git diff` y `rtk git diff --cached`. No hacer reset --hard, clean o stash global. El texto untracked previo se conserva fuera del commit de auditoría o se respalda en una ubicación privada elegida por su autor; no publicar su contenido.
2. Tras revisar los documentos generados, crear rama `rtk git switch -c codex/retoma-auditoria` desde HEAD y añadir explícitamente solo AGENTS.md, docs/rag y los registros documentales modificados. Confirmar ese conjunto; no usar git add . con archivos ajenos.
3. Hacer fetch y simular unión antes de integrar origin/main; si hay conflicto, detenerse y pedir verificación. El README/estado/changelog compartidos pueden requerir revisión aunque la aplicación local fuera ancestro. No cambiar el segundo worktree. No usar pull a ciegas contra el upstream histórico.
4. En la siguiente historia, corregir DT09 y verificar enlaces excluyendo cachés .venv/node_modules; no resolverlo borrando dependencias o documentación.
5. Después de sincronizar: en services/api, `rtk proxy uv sync --frozen`, `rtk proxy uv run --frozen ruff check .`, `rtk proxy uv run --frozen pytest -m "not postgres"`. PostgreSQL completo SOLO con APP_ENV=test y KORA_TEST_DATABASE_URL de una base local desechable kora_test_*; la fixture hace downgrade. Nunca apuntar a Neon o a kora_test_mobile persistente.
6. Instalar admin-api en su entorno propio con requirements.txt; ejecutar pytest únicamente con TEST_DATABASE_URL local desechable y probar los roles. En web: `rtk proxy npm ci`, typecheck, lint, test, build y E2E con Chromium en entorno controlado. En móvil: Flutter 3.50.1, pub get --enforce-lockfile, analyze, test y build con la configuración revisada. Usar la ruta absoluta del SDK si Flutter sigue fuera del PATH. No atribuir esos resultados hasta ejecutarlos.
7. Validar Render/Vercel/teléfono en una tarea de integración autorizada, con roles limitados y sin pruebas destructivas. La aprobación del contenido no es evidencia de despliegue correcto.
