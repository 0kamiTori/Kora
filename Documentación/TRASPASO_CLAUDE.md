# Traspaso de Köra a Claude Code

## Punto de partida

Base recomendada para desarrollar en conjunto: `origin/codex/base-compartida-web-movil` en `cc6925cea8fa5ab7a43a9759afb0b349de7acde9`, verificada contra GitHub el 30/11/2026. Incluye la rama de consentimiento `925f6f1` y la integración del portal. Si GitHub avanzó, compara commits y cambios antes de elegir una nueva base. La fecha del 14/01/2027 y la disponibilidad aproximada de 30 h semanales por persona son de planificación. Julian lleva Android, John lleva web y ambos realizan backend, pruebas y revisión cruzada dentro de esas horas.

| Componente | Evidencia y límites |
| --- | --- |
| Android | Flutter con APP01/APP02 y APP03. Registro de pasajera integrado por HTTP v2 solo con datos ficticios. APP03 tuvo 33 pruebas Flutter y 89 backend en CI, más una prueba de HTTP real. Hay evidencias posteriores de alta, duplicados y recuperación por el mismo envío en Redmi. Los ajustes posteriores de nombre tienen evidencia propia. Inicio de sesión móvil, solicitud y aprobación funcionales pendientes. |
| API compartida | `services/api`, FastAPI con PostgreSQL/PostGIS y Alembic, alta transaccional sintética. Mantener el catálogo de consentimiento sin escritura desde el rol de ejecución y conservar el trigger de 0002. El alta real permanece cerrada. |
| Portal | React/TypeScript en `apps/admin-web`, con módulos de administración y seguimiento. `services/admin-api` atiende el portal y lee las cuentas de `kora.accounts`. `cc6925c` limita `/api/v1/mobile` a `APP_ENV=test`; el doble usa `public.accounts`. Los módulos que consumen ese doble requieren integración real con la API compartida. Se registraron 11 pruebas de admin-api en PostgreSQL 18 desechable. |
| Infraestructura | Distinguir `kora_dev` (DB01), la base Neon del portal y la base local desechable. La base del portal tiene ambos esquemas y la integración documentada se comprobó con cuentas de app vacías. Falta acreditar un rol limitado allí y resolver los pendientes operativos antes de datos reales. Nunca ejecutar pruebas de escritura o destructivas en Neon. |

## Orden de lectura por tarea

1. Leer desde la raíz `AGENTS.md`, `README.md` y [ESTADO.md](ESTADO.md). Para discrepancias, comprobar el último cambio específico y su evidencia contra el código de la rama. El apartado final del portal prevalece sobre “web sin inicializar”; la [evidencia física](APP03_REGISTRO_FISICO_2026-11-28.json) precisa el alcance de la prueba USB.
2. Usar [visión](VISION.md), [plan](PLAN_MOVIL.md), [plan estructurado](project-plan.json), [arquitectura](ARQUITECTURA.md), [sincronización](SINCRONIZACION.md), [trazabilidad](TRAZABILIDAD.md), [pendientes](PENDIENTES.md) y [RAID](RAID.md) para elegir una historia. Historial es antecedente.
3. Para cuentas, leer [RF01](RF01_REGISTRO.md), [pantallas](PANTALLAS_REGISTRO.md), [contrato](CONTRATO_REGISTRO.md), [OpenAPI v2](Contratos/registration-v2.openapi.json), [backend](REGISTRO_BACKEND.md) e [integración móvil](INTEGRACION_MOVIL.md). Para la convergencia de web, leer [portal](../apps/admin-web/README.md), [API del portal](../services/admin-api/README.md), [solicitudes de contrato](../apps/admin-web/docs/api-contract-requests.md) y [decisiones](DECISIONES.md). Los contratos [v1](Contratos/openapi.json) y [eventos](Contratos/events.schema.json) son diseños; comprobar brechas antes de implementar.

## Secuencia de desarrollo y aceptación

| Orden | Trabajo | Evidencia de salida |
| --- | --- | --- |
| F0–F1 | Revisar requisitos, responsables y rutas normales/de error. Conciliar contratos del portal y del sistema en una decisión conjunta. | Matriz RF01–RF13 revisada y criterios de aceptación por historia. |
| F2 | Reproducir APP03, arrancar portal y ambas API sobre una base sintética aislada y validar el alta v2 visible en el panel. Evaluar GPS, biometría y licencias en historias separadas. | Cuenta persistida en `kora.accounts`, lectura por roles, controles de aislamiento y evidencia del entorno. |
| F3 | Completar acceso móvil y permisos por recurso, solicitud/revisión de conductoras, historial y apelaciones. Implementar estados de viaje y verificación genuina de identidad y prueba de vida. | Dos apelaciones como máximo según la regla vigente y plazo de 30 días para volver a solicitar tras rechazo definitivo, calculado en servidor. Transición `ready` condicionada a identidad y prueba de vida vigentes. |
| F4 | Implementar GPS Android, ruta de referencia, cola con reintentos, detección de desvíos/paradas e índice explicable. | Pruebas en teléfono de señal débil, permisos, pantalla apagada, duplicados y reconexión. Interacción biométrica únicamente con vehículo detenido. |
| F5 | Persistir eventos con secuencia por viaje, recuperación REST, alertas, estados de atención y enlace revocable. Integrar el portal con servicios definitivos. | Reproducción de eventos después de caída, permisos y revocación. La entrega por FCM o WebSocket se distingue del acuse humano. |
| F6 | Validación técnica y corrección de defectos. Si se autoriza el piloto, ejecutar protocolo, consentimiento y métricas aprobadas. | Métricas y limitaciones registradas, defectos críticos tratados y aceptación explícita. |
| F7 | APK de entrega, web, API, manuales y sustentación. | Instalación reproducible por el otro integrante, restauración comprobada, evidencias y revisión académica real. |

### Primera historia propuesta

Verificar en una base local desechable que una cuenta sintética creada por Android o su cliente HTTP v2 aparece en el portal con los permisos acordados. Revisar primero las pruebas existentes y la propuesta de roles. Una cuenta por envío, vista a través de `GET /api/v1/app-accounts`, contactos enmascarados u omitidos según el rol y acceso denegado a un rol sin permiso. Registrar qué se observó por CI, HTTP y pantalla. Si la evidencia existente cubre todo, proponer la primera brecha verificable de RF01. Mantener deshabilitada la alta real y conservar la separación de servicios mientras se decide P12.

### Cómo ejecutar y documentar cada historia

1. Confirmar rama limpia y crear rama `codex/<historia>` desde la base de integración. Definir RF, caso normal, errores y resultado observable.
2. Verificar herramientas y variantes fijadas en el repositorio. Usar [integración móvil](INTEGRACION_MOVIL.md) para Docker/WSL, `scripts/integration.ps1` (Init, Start, Status, Usb y Stop), Flutter y ADB; comprobar destino local antes de ejecutar. Si pruebas portal y API móvil a la vez, configurar puertos distintos según sus guías y mantener ambos servicios sobre la misma base **de prueba**. Instalar web mediante `npm ci`; usar sus scripts npm y las instrucciones de pruebas de cada API. Mantener los archivos de bloqueo.
3. Implementar en capas y contratos según [arquitectura](ARQUITECTURA.md). Ejecutar validación estática y pruebas de los componentes tocados. Los verificadores `scripts/validate_foundation.py` y `scripts/validate_registration_contract.py` cubren documentación y estructura. Probar por separado persistencia/HTTP, frontend y dispositivo cuando proceda. Distinguir aprobadas, omitidas y pendientes.
4. Actualizar `CHANGELOG.md` y `Documentación/ESTADO.md` con fecha, historia, commit/APK, entorno, comando, resultado y verificación pendiente. Actualizar RAID y trazabilidad cuando corresponda. Si cambia alcance, calendario, costo, requisitos o arquitectura, registrar decisión en `DECISIONES.md` y actualizar y renderizar los Word correspondientes, incluido el registro de cambios. Mantener resultados académicos alineados al corte y no inventar revisión, métricas ni firmas.
5. Revisar el diff y compartir con el otro integrante. Cerrar una fase al comprobar su puerta de salida. Registrar por separado cualquier fecha institucional confirmada.

## Arranque en Windows

En este equipo se preparó una carpeta de trabajo con `CLAUDE.md` y esta guía:

```powershell
Set-Location -LiteralPath 'C:\Users\julia\RestauracionChatGPT\Respaldo\Proyectos\ChatGPT\Kora-Claude'
git status --short --branch
git log -1 --oneline
claude --version
claude --permission-mode plan
```

En otra copia con GitHub ya configurado, verifica que la rama esté limpia, trae la base con `git fetch origin`, crea una rama desde `origin/codex/base-compartida-web-movil` y coloca el contenido del ZIP en la raíz respetando las rutas. Si hay cambios preexistentes en los archivos del paquete, compara y aplica las diferencias antes de reemplazarlos. En la sesión escribe `/memory` y comprueba que figure `CLAUDE.md`. Si el import local de RTK abre un aviso, verifica la ruta antes de aprobar. Si trabajas desde otro equipo, usa RTK si está instalado o ejecuta el comando subyacente directamente.

Primer mensaje para pegar en Claude:

> Lee CLAUDE.md, AGENTS.md, Documentación/TRASPASO_CLAUDE.md y Documentación/RAID.md. Confirma rama y commit y contrasta el estado de Android, services/api, portal y services/admin-api con el código. Localiza la evidencia de alta física y la razón de que /api/v1/mobile sea solo de prueba. Propón una única historia con criterios, archivos y pruebas. Mantente en modo de lectura para esta revisión y usa solo datos sintéticos en el plan.

## Material externo

- El informe académico F-DC 125 anterior al traspaso está en Descargas. Tiene datos de identificación en portada y sirve de base para revisión académica. Actualiza su descripción del portal si se usa para un corte posterior. Para entregárselo a Claude, copia únicamente una versión aprobada para ese uso a una carpeta privada específica o proporciona el resumen pertinente. Evita permitir acceso a toda la carpeta Descargas. Si necesitas compartir una carpeta acotada, usa `claude --add-dir <ruta-privada>` y solicita el archivo por nombre.
- La APK de integración que quedó fuera de Git está en `Descargas/Kora_Pruebas_0.3.0`; el ZIP de entrega se verificó contra `Procedencia.json`. Corresponde al commit móvil `28b1ba6`. Es opcional para repetir la prueba física de esa versión. Para código nuevo compila desde su commit y documenta procedencia. `ANEXO_LOCAL_CLAUDE.md` recoge la referencia sin credenciales.
- Recrear configuración desde `.env.example`, el preparador local y las guías de cada servicio. Mantener fuera del paquete `.env`, `services/api/.local`, `local.properties`, cachés, SDK, dependencias y datos de participantes. Los Word técnicos versionados, las capturas y las evidencias ya están en GitHub en la rama de integración.

Fuentes sobre el CLI: [memoria e imports](https://code.claude.com/docs/en/memory) y [referencia de opciones](https://code.claude.com/docs/en/cli-reference).
