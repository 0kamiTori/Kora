# Köra instrucciones para Codex CLI

## Contexto y corte de continuidad

Aplicación Android de movilidad segura para mujeres, portal administrativo y servicios sobre PostgreSQL/PostGIS. Responsables: Julian Hernando Perez Villamizar en móvil, John Ortiz en web y ambos en backend. Capacidad aproximada 30 h por persona/semana, sin sumar backend aparte. Entrega tentativa del sistema académico completo: 14/01/2027; no es aprobación institucional ni garantía.

Continuidad del 17/12/2026. El PR #9 quedó integrado en b6f2017. DT02 se publicó en la rama codex/apelaciones-rechazo-definitivo. Verificar status, fetch y la última entrada de la bitácora al retomar. No tocar el segundo worktree Kora-Claude sin tarea explícita. Para trabajar desde otro equipo, leer Documentación/CONTINUIDAD_GITHUB.md.

## Índice de recuperación RAG Router

Leer este índice y solo los dominios necesarios; ampliar a fuentes primarias cuando cambie un contrato o exista discrepancia.

| Tarea | Documento inicial | Fuente primaria adicional |
|---|---|---|
| API, arquitectura, datos o identidad | `docs/rag/01_arquitectura_y_modulos.md` | services/api/src/kora_api, services/admin-api/app, Documentación/ARQUITECTURA.md y SINCRONIZACION.md |
| Fallos, build, dependencias, entorno o sincronización | `docs/rag/02_estado_git_y_deuda_tecnica.md` | .github/workflows, manifests/locks y resultado real de comandos |
| Features, alcance, aceptación o prioridades | `docs/rag/03_fases_y_requerimientos.md` | Documentación/VISION.md, PLAN_MOVIL.md, TRAZABILIDAD.md, RF01_REGISTRO.md y contratos |
| Retomar o finalizar sesión | `docs/rag/04_bitacora_sesiones.md` | git status/log actual, CHANGELOG.md y Documentación/ESTADO.md |
| Consentimiento, piloto o conductoras | 01 y 03, solo el apartado pertinente | Documentación/CONSENTIMIENTO_APROBACION.json, AUTORIZACION_CONDUCTORA_APROBACION.json, SOLICITUD_CONDUCTORA.md y SESIONES.md |
| Android y pruebas físicas | 01 y 02 | apps/mobile, Documentación/INTEGRACION_MOVIL.md y APP03_REGISTRO_FISICO_2026-11-28.json |

`Documentación/` conserva fuentes académicas, técnicas, contratos y Word. `docs/rag/` es la excepción expresamente solicitada para recuperación modular; solo admite Markdown de recuperación, sin trasladar fuentes ni duplicar contratos allí. Historial es antecedente. El verificador admite únicamente esa excepción y excluye dependencias generadas al comprobar enlaces; DT09 corregida el 16/12/2026.

## Stack y límites del producto

- `services/api` (kora-api): Python 3.12, FastAPI, SQLAlchemy, Alembic, Psycopg; uv.lock. Alta v2, invitaciones pilot, sesiones y solicitud de conductora.
- `services/admin-api`: segundo servicio FastAPI/Psycopg/PyJWT con requirements propios, SQL en db y API del portal. No mezclar dependencias con kora-api. Lee la identidad común kora; su ruta móvil antigua existe solo en test.
- `apps/mobile`: Flutter 3.50.1/Dart, Riverpod, GoRouter, Dio y almacenamiento protegido de sesión. SharedPreferences solo para apariencia.
- `apps/admin-web`: React/TypeScript/Vite, npm y package-lock, React Query; Node >=20.19.
- PostgreSQL/PostGIS es la fuente de verdad. Web y móvil comparten cuentas e identificadores, no bases de usuarios paralelas.

Hay código y pruebas de registro, sesión y solicitud/revisión escrita. Aprobar una solicitud no habilita viajes. GPS Android, viajes reales, identidad facial/vida y alertas integrales siguen pendientes. Vistas del portal o dobles de prueba no acreditan esas funciones. El historial WebSocket actual en memoria no satisface persistencia tras reinicio.

## Reglas de trabajo y arquitectura

1. Leer README y los apartados pertinentes de visión, plan, arquitectura, sincronización, estado, trazabilidad y pendientes. Contrastar las narrativas históricas con código/commit y evidencia reciente; no reabrir aprobaciones ya recibidas.
2. Una historia verificable a la vez. Revisar status/diff/stage; preservar trabajo ajeno. En desarrollo autorizado crear codex/<tema>, salvo auditoría de solo lectura que deba conservar la rama. Conflictos de integración requieren informar y esperar verificación; no resolverlos silenciosamente.
3. En móvil priorizar apps/mobile; en web apps/admin-web. Cambiar API/contratos solo cuando lo requiera la integración y describir impacto. Capas de presentación/datos, repositorios/modelos y estado/rutas fuera de widgets. Permisos, identidad, transiciones y alertas se deciden en servidor.
4. Versiones fijadas y locks conservados; no actualizar SDK o librerías para ocultar fallos. Separar entornos Python. Cambio incompatible de API exige versión y migración. No duplicar cuentas o viajes para hacer pasar una demo.
5. Mantener identidades/eventos comunes, secuencia por viaje, idempotencia, reintentos, recuperación REST y persistencia transaccional. WebSocket/push no son almacenamiento ni confirmación de atención humana.
6. Pruebas adecuadas al cambio; informar entorno, commit, aprobadas/fallidas/omitidas. CI, pruebas locales, despliegue y teléfono son evidencias distintas. No declarar fases cerradas sin criterios y revisión.

## Datos seguridad y reglas confirmadas

- No activar datos reales ni ejecutar pruebas destructivas en Neon durante auditorías. Respetar las autorizaciones concretas de la sesión sin inventar nuevos bloqueos o repetir permisos concedidos. La fixture PostgreSQL hace downgrade: solo APP_ENV=test y base local desechable kora_test_*, nunca Neon ni el volumen persistente de pruebas móviles.
- Preservar 0002_consent_guard: GET de política sin FOR SHARE; trigger SECURITY DEFINER con search_path fijo y EXECUTE explícito; runtime sin escritura en consent_versions. No dar propietario a los servicios.
- No importar consentimientos test a Neon. Account-consent-v1 y autorización de conductora son distintos e inmutables al publicarse; aceptación individual separada. Julian ya aprobó el texto y diez puntos de conductora el 04/12. Publicación remota registrada después no demuestra configuración de Render ni prueba en teléfono.
- Colombia, solo automóviles modelo 1990 en adelante, B1/B2/B3/C1/C2/C3 vigentes. No exigir un año de antigüedad o experiencia. Julian/John revisan con números completos; acceso mínimo y registro de actor. Una credencial compartida no identifica a la persona humana.
- Máximo dos apelaciones, una pendiente y motivo obligatorio. Solo el rechazo de la segunda apelación inicia los 30 días de espera. El servidor decide cuándo puede presentarse una nueva solicitud. Falta validar el recorrido desplegado en teléfono y portal.
- Fotografías/documentos y biometría no pertenecen al avance de solicitudes escritas. No inferir género de un rostro. Elegibilidad y verificación de identidad/vida requieren diseño y autorizaciones propios. No aprobar viajes con simulaciones ni pedir interacción biométrica en movimiento.
- Nunca imprimir secretos, URLs con contraseñas, cuerpos de registro, tokens, rostros o ubicaciones reales en Git/logs/artefactos. .env queda privado; informes solo con nombres de claves y metadatos saneados. No enviar mensajes a terceros sin instrucción explícita.
- Presupuesto: usar la fuente principal de Documentación/PRESUPUESTO.md; no inventar tarifas o compromisos. No publicar confidencias de planificación del usuario.

## Protocolo obligatorio de continuidad

Desde el 17/12/2026, por petición del usuario, registrar cada cambio propio del proyecto en un commit descriptivo y subirlo a la rama de trabajo en GitHub al terminar cada cambio coherente. Revisar antes el diff, las pruebas y las rutas preparadas. Excluir secretos, archivos personales, trabajo ajeno y artefactos locales. Verificar que el SHA remoto coincida con el local, abrir o actualizar el PR hacia main e informar el enlace y el estado de las comprobaciones. Si falla la publicación, conservar el commit, informar qué falta y no forzar la rama. Seguir [la guía de publicación y recuperación](Documentación/CONTINUIDAD_GITHUB.md). La publicación de la rama y la integración en main son pasos separados.

Al terminar cada futura sesión de desarrollo, actualizar **`docs/rag/04_bitacora_sesiones.md`** con rama/HEAD, objetivo, cambios, pruebas reales, decisiones, bloqueadores, estado Git y Top 3 siguiente. Actualizar CHANGELOG.md y Documentación/ESTADO.md. Si cambian alcance, requisitos, arquitectura, costos o fechas, actualizar DECISIONES y Word correspondientes, especialmente 03_Registro_control_cambios.docx; renderizar e inspeccionar antes de entregar. No generar cambios de código si la tarea solo autoriza auditoría/documentación.

## RTK y prompting

Leer `C:/Users/julia/.codex/RTK.md`. Prefijar comandos con `rtk`; usar `rtk proxy` para los no soportados. No eludir restricciones de Windows o cambiar políticas globales para ejecutar RTK.

Si el usuario incluye `$P`, convertir su solicitud en Contexto y Rol; Consulta/Tarea; Especificaciones; Criterios de Calidad; Cómo debe ser la respuesta; Verificación. Usar el contexto compartido y preguntar solo cuando falte información imprescindible.
