# Continuar Köra desde GitHub

Guía compartida para Julian y John, 16/12/2026. Repositorio: [0kamiTori/Kora](https://github.com/0kamiTori/Kora). Los documentos y el código versionados son la fuente común; las conversaciones y los archivos privados de otro equipo no son dependencias para recuperar contexto.

## Recuperar contexto

1. Leer [AGENTS.md](../AGENTS.md): contiene el router de tareas y las reglas del proyecto.
2. Abrir el dominio necesario de [docs/rag](../docs/rag/): arquitectura, Git/deuda, fases/requerimientos o bitácora. Leer primero la entrada más reciente; las auditorías antiguas conservan sus fechas.
3. Ampliar a las fuentes de [Documentación](README.md) y al código actual. RAG es un índice de archivos Markdown, no un servicio externo ni una base vectorial que deba instalarse.
4. Elegir una historia con aceptación concreta y comunicar qué carpetas y contrato se van a editar antes de trabajar en paralelo. Tras la corrección de AUD-RF02, sigue la validación de la misma cuenta y solicitud desde el teléfono y el portal (AUD-RF01).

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

## Publicación y recuperación desde el 17/12/2026

Registrar cada cambio coherente en un commit y subirlo a la rama de trabajo al terminarlo. Comprobar el destino antes de publicar. Este repositorio es público. Seleccionar las rutas de la historia de forma explícita y mantener fuera los archivos privados, las claves de firma, las bases y los resultados locales. Si la rama ya tiene un PR abierto, el siguiente push actualiza ese PR.

Después del commit, desde la rama de la historia, verificar la referencia publicada en GitHub.

```powershell
$rama = rtk proxy git branch --show-current
if ($rama -notlike 'codex/*') { throw 'Revisa la rama de trabajo' }
rtk proxy git push --set-upstream origin "refs/heads/${rama}:refs/heads/$rama"
if ($LASTEXITCODE -ne 0) { throw 'El push no se completó' }
$local = rtk proxy git rev-parse HEAD
$remoto = rtk proxy git ls-remote --heads origin "refs/heads/$rama"
if (!$remoto -or ($remoto -split '\s+')[0] -ne $local) { throw 'Verifica el commit remoto' }
Write-Output "Commit disponible en https://github.com/0kamiTori/Kora/commit/$local"
```

Guardar el enlace del commit para recuperar esa versión exacta aunque la rama avance. Mientras el PR esté abierto, el cambio está en su rama. El estado de GitHub Actions, la integración en main y el despliegue se comprueban por separado.

### Crear y comprobar una copia independiente

El siguiente ejemplo guarda el historial alcanzable desde la rama verificada. Ejecutarlo en la misma sesión de PowerShell, después de comprobar el SHA. La carpeta de destino debe ser privada y estar fuera del repositorio. Conservar una copia en otro dispositivo para poder recuperarla si se pierde el equipo.

```powershell
$archivo = Join-Path $HOME "Kora-$local.bundle"
if (Test-Path -LiteralPath $archivo) { throw 'Ya existe una copia de este commit' }
rtk proxy git bundle create "$archivo" HEAD "refs/heads/$rama"
if ($LASTEXITCODE -ne 0) { throw 'No se pudo crear la copia' }
rtk proxy git bundle verify "$archivo"
if ($LASTEXITCODE -ne 0) { throw 'Fallo de integridad de la copia' }
Get-FileHash -Algorithm SHA256 -LiteralPath $archivo
```

Para restaurar sin tocar el proyecto activo, abrir el archivo en una carpeta nueva mediante Git. En otro equipo, sustituir las variables por la ruta del archivo, la rama y el SHA guardados. Revisar que el SHA256 del archivo coincida con el de la copia original.

```powershell
$destino = Join-Path $HOME "Kora-restaurado-$local"
if (Test-Path -LiteralPath $destino) { throw 'Elige una carpeta nueva' }
rtk proxy git clone --branch "$rama" "$archivo" "$destino"
if ($LASTEXITCODE -ne 0) { throw 'No se pudo restaurar la rama' }
if ((rtk proxy git -C "$destino" rev-parse HEAD) -ne $local) { throw 'El commit no coincide' }
rtk proxy git -C "$destino" fsck --full
rtk proxy git -C "$destino" status --short --branch
```

El clon restaurado usa el archivo como origen. Para continuar trabajando con GitHub, revisar el destino antes de cambiar el remoto. Esta copia contiene código, documentación e historial versionados. La base de datos, credenciales, configuración privada, otras ramas sin integrar y elementos propios de GitHub como PR y artefactos de CI requieren respaldo aparte.

## Encargo reutilizable para Codex

> Lee AGENTS.md y la entrada más reciente de docs/rag/04_bitacora_sesiones.md. Revisa status, fetch y diferencia con origin/main preservando trabajo ajeno. Trabaja solo en la historia [ID y criterio] en una rama codex/[tema]. Consulta el dominio del router y sus fuentes primarias. Coordina cambios de API con el otro integrante, conserva cuentas e IDs comunes, ejecuta pruebas apropiadas y actualiza la continuidad. Registra cada cambio propio, publícalo en GitHub y verifica su SHA y su PR. Si hay conflictos, informa y espera verificación. No publiques secretos ni declares completada una fase sin evidencia.

## Antecedente del 16/12/2026

El pull local del 16/12 incorporó a21b623 sin conflictos y habilitó la documentación RAG en el verificador. No se cambiaron reglas de producto, presupuesto, fecha de entrega o contratos de las API. No se generó APK, ni se ejecutaron migraciones o despliegues. Los Word académicos anteriores se preservan; su conciliación con los avances históricos sigue pendiente, sin atribuirles actualización visual en esta sesión.
