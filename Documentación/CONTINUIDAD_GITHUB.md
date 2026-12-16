# Continuar Köra desde GitHub

Guía compartida para Julian y John, 16/12/2026. Repositorio: [0kamiTori/Kora](https://github.com/0kamiTori/Kora). Los documentos y el código versionados son la fuente común; las conversaciones y los archivos privados de otro equipo no son dependencias para recuperar contexto.

## Recuperar contexto

1. Leer [AGENTS.md](../AGENTS.md): contiene el router de tareas y las reglas del proyecto.
2. Abrir el dominio necesario de [docs/rag](../docs/rag/): arquitectura, Git/deuda, fases/requerimientos o bitácora. Leer primero la entrada más reciente; las auditorías antiguas conservan sus fechas.
3. Ampliar a las fuentes de [Documentación](README.md) y al código actual. RAG es un índice de archivos Markdown, no un servicio externo ni una base vectorial que deba instalarse.
4. Elegir una historia con aceptación concreta y comunicar qué carpetas y contrato se van a editar antes de trabajar en paralelo. El siguiente defecto de producto recomendado es AUD-RF02: espera solo desde rechazo definitivo tras dos apelaciones. Aún está pendiente.

## Sincronizar sin perder trabajo

En cada equipo, desde la raíz del clon:

```powershell
rtk git status --short --branch
rtk git diff
rtk git diff --cached
rtk git fetch --all --prune
rtk git log --oneline HEAD..origin/main
rtk proxy git rev-list --left-right --count HEAD...origin/main
```

Revisar primero archivos sin confirmar y sin rastrear; añadir únicamente los de la historia. Si la rama local es ancestro de main y no hay cambios pendientes que se solapen, se puede actualizar con `rtk git pull --ff-only origin main`. Si hay divergencia o cambios solapados, conservarlos y revisar la integración. Si aparece un conflicto, detenerse e informar a Julian para verificación. No reset --hard, clean, force push ni stash global.

Crear una rama propia `codex/<historia>` desde la base revisada. No reutilizar una rama histórica suponiendo que está actualizada por tener su upstream al día. El otro integrante no tiene que copiar carpetas o ZIP: descarga los commits publicados. Para usar una rama aún no integrada en main, hacer fetch y crear una rama local que siga esa referencia, después de revisar el estado de trabajo.

## Coordinar móvil, web y backend

- Julian: `apps/mobile`. John: `apps/admin-web`; puede colaborar en móvil mediante una rama y PR acotados. Ambos: backend, con un único responsable de edición por contrato/historia.
- La app usa `services/api`; el portal usa `services/admin-api`. Sus entornos Python son distintos; cuentas e identificadores de PostgreSQL son comunes.
- Mantener Flutter 3.50.1, Python 3.12 y los locks existentes. Las rutas de SDK varían entre equipos: usar la instalación de cada uno. No copiar `.env`, credenciales, tokens o volúmenes de base entre clones.
- La API autoriza los roles y las transiciones. No habilitar un perfil de conductora o un viaje desde un cambio visual en Flutter. No conectar funciones reales a las rutas móviles test-only del portal.

## Verificar y publicar una historia

Comprobaciones de documentación (Python 3.12; dependencias documentales en un entorno separado):

```powershell
rtk proxy python -m unittest discover -s scripts -p test_validate_foundation.py
rtk proxy python scripts/validate_foundation.py
rtk proxy python -m pip install --only-binary=:all: -r scripts/requirements-contracts.txt
rtk proxy python scripts/validate_registration_contract.py
rtk git diff --check
```

Las pruebas del módulo se añaden según la historia: guías [móvil](MOVIL_APARIENCIA.md), [integración móvil](INTEGRACION_MOVIL.md), [sesiones](SESIONES.md) y [conductora](SOLICITUD_CONDUCTORA.md). Nunca ejecutar fixtures destructivas contra Neon ni contra la base persistente del teléfono. Una validación documental no acredita una APK o un despliegue.

Antes de confirmar, revisar el diff y el stage. Actualizar [bitácora](../docs/rag/04_bitacora_sesiones.md), [ESTADO](ESTADO.md) y [CHANGELOG](../CHANGELOG.md); decisiones/contratos/Word solo según el impacto y con la revisión exigida. Publicar la rama y abrir PR hacia main, indicando criterios, pruebas reales y pendientes. John o Julian puede revisar el PR sin depender de este chat. No integrar conflictos sin verificación.

## Encargo reutilizable para Codex

> Lee AGENTS.md y la entrada más reciente de docs/rag/04_bitacora_sesiones.md. Revisa status, fetch y diferencia con origin/main preservando trabajo ajeno. Trabaja solo en la historia [ID y criterio] en una rama codex/[tema]. Consulta el dominio del router y sus fuentes primarias. Coordina cambios de API con el otro integrante, conserva cuentas e IDs comunes, ejecuta pruebas apropiadas y actualiza la continuidad. Si hay conflictos, informa y espera verificación. No publiques secretos ni declares completada una fase sin evidencia.

## Alcance de esta actualización

El pull local del 16/12 incorporó a21b623 sin conflictos y habilitó la documentación RAG en el verificador. No se cambiaron reglas de producto, presupuesto, fecha de entrega o contratos de las API. No se generó APK, ni se ejecutaron migraciones o despliegues. Los Word académicos anteriores se preservan; su conciliación con los avances históricos sigue pendiente, sin atribuirles actualización visual en esta sesión.
