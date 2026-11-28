# Integración del registro móvil con la API

27/11/2026 · APP03 · CAM-2026-014 · Android 0.3.0+3. Implementación asistida para Julian; revisión de John pendiente. Esta historia conecta el formulario al backend compartido para pruebas sintéticas. No incluye inicio de sesión, aprobación, viajes, datos reales o cierre de fase.

## Qué cambia en el teléfono

La app consulta GET /api/v2/registration-policy, muestra el consentimiento recibido y mantiene la casilla desmarcada. El formulario envía POST /api/v2/accounts con fecha civil, código internacional, intención de perfil y consentimiento versionado. Solo un 201 con confirmación válida muestra Cuenta creada. No emite o guarda una sesión, ni habilita automáticamente a la conductora.

Dio 5.11.1 está fijado en pubspec y lock, sin registro de cuerpos ni redirecciones automáticas. Se traducen códigos y errores por campo a textos conocidos; no se muestra el mensaje arbitrario del servidor o una excepción HTTP con formulario. La cuenta, el consentimiento y las decisiones siguen perteneciendo al backend.

La doble pulsación no duplica operaciones. Un resultado incierto conserva UUID y cuerpo exactos en memoria y bloquea la edición; el reintento usa esa misma clave antes de volver a consultar políticas. Se respeta Retry-After. Si cambia el consentimiento se muestra su nuevo texto y se desmarca la aceptación. Un error de validación permite corregir el formulario y crear otro envío lógico; un conflicto de idempotencia no genera automáticamente otra clave.

Los campos y el envío pendiente no se guardan en disco. La contraseña se limpia al confirmar y el controlador se destruye al salir. Si se abandona la pantalla o muere el proceso antes de confirmar, se pierde la posibilidad de reanudar ese envío desde el teléfono; esto no prueba que la cuenta no exista. La interfaz advierte de ese límite y no inventa un fracaso o éxito. Acceso y recuperación siguen pendientes.

## Entorno aislado

El archivo local de integración es services/api/.local/integration/connection.env, generado por kora_api.integration init con contraseñas aleatorias y HMAC estable entre arranques. No sustituye services/api/.env de Neon. Los archivos de configuración, incidentes y logs locales quedan excluidos de Git y de entregas.

| Componente | Configuración |
|---|---|
| Base local | PostgreSQL 16/PostGIS 3.7, contenedor con digest ya fijado en el proyecto; kora_test_mobile, puerto 55433 solo en 127.0.0.1. |
| Migraciones | kora_test_mobile_operator; conexión local validada antes de aplicar DDL. |
| API | Credencial separada kora_test_mobile_app, sin CREATE o privilegios elevados; catálogo de consentimiento y revisión Alembic de solo lectura. |
| Política | test-mobile-account-v1, texto explícitamente ficticio insertado solo por el preparador aislado. No se crean cuentas de arranque. |
| HTTP | API nativa en 127.0.0.1:8000; el teléfono accede mediante adb reverse por USB. |
| Volumen | Persistencia local de datos sintéticos; Stop conserva volumen y configuración. No hay borrado o downgrade automático. |

El preparador rechaza otra base, host, puerto, roles, entorno o versión de consentimiento antes de migrar. La configuración explícita tiene prioridad sobre variables de Neon del proceso. El modo API02 exige APP_ENV=test, PostgreSQL local kora_test_* y correos .invalid. No se debilita esa guarda para conectar Neon o desplegar un piloto.

## Preparar Windows

Actualización del 28/11/2026: Windows 11 Home ya tiene WSL 3.0.5, VirtualMachinePlatform, hipervisor y Docker Desktop 4.100.1 operativos. ADB 37.0.3 está instalado. La base local, la API y la comunicación HTTP del cliente Dart fueron verificadas; falta conectar y autorizar el Redmi por USB para probar la APK física.

Con las herramientas instaladas, usa los comandos siguientes para iniciar y comprobar el entorno después de apagarlo. El registro se mantiene limitado a datos ficticios; consentimiento y contactos para participantes siguen pendientes.

Desde la raíz del repositorio, en PowerShell:

```powershell
rtk proxy powershell -NoProfile -ExecutionPolicy Bypass -File scripts/integration.ps1 -Action Init
rtk proxy powershell -NoProfile -ExecutionPolicy Bypass -File scripts/integration.ps1 -Action Start
```

La opción de ejecución se limita al proceso que ejecuta este script local; no modifica la política global de Windows. Init genera o conserva configuración; Start inicia la base, migra, prepara el consentimiento de prueba y arranca la API en segundo plano. No detiene un proceso ajeno si el puerto 8000 está ocupado. Su PID y hora de inicio se conservan para detener únicamente el proceso creado por el script.

Comprobaciones:

```powershell
rtk proxy powershell -NoProfile -ExecutionPolicy Bypass -File scripts/integration.ps1 -Action Status
```

Status comprueba la base configurada; verificar además que http://127.0.0.1:8000/health/ready responde ready y que /api/v2/registration-policy ofrece test-mobile-account-v1. No copiar el archivo de conexiones a capturas, ZIP o chat.

## Conectar el Redmi por USB

1. Instala la APK Köra pruebas. Su identificador debug es dev.kora.kora_mobile.integration, distinto del de entregas anteriores: puede coexistir con ellas y no migra su color local. Se genera con certificado debug, no con firma de distribución estable.
2. Activa opciones de desarrollador y depuración USB en el Redmi, conecta un cable de datos y acepta en el teléfono la autorización de este computador. La aceptación en el teléfono requiere tu intervención.
3. Con adb disponible en PATH, ejecuta:

```powershell
rtk proxy adb devices
rtk proxy powershell -NoProfile -ExecutionPolicy Bypass -File scripts/integration.ps1 -Action Usb
```

4. Mantén abierto Docker Desktop, la API y el cable conectado. En Köra pruebas abre Perfil → Crear mi cuenta. El registro habilitado debe mostrar el texto ficticio completo del servidor.
5. Usa, por ejemplo, registro01@kora.example.invalid, PruebaMovil2026!, María Prueba, 01/01/2000, +57 y 3115550100. Son valores sintéticos: no enviar SMS o llamadas y no usar esa contraseña en cuentas reales. Acepta explícitamente el texto y envía.
6. Comprueba Cuenta creada; volver a usar los mismos contactos con otra clave debe indicar que no están disponibles. Cambia correo y número válido para crear otra cuenta. Elegir Quiero conducir no debe conceder aprobación.
7. Para probar desconexión, interrumpe el enlace o detén la API durante un envío. Debe mostrar estado incierto y permitir el mismo envío al restablecerse, sin una segunda cuenta. No cambiar datos o clave durante ese reintento. Anota pantalla, versión y resultado sin datos reales.

Un teléfono que aparece unauthorized en adb necesita autorizarse en su pantalla. Si hay varios dispositivos, elegir explícitamente el destino con adb -s antes de configurar la conexión. No abrir puertos de la LAN para suplir un cable o una autorización ausentes.

## Construcción y parada

Desde apps/mobile, con Flutter 3.50.1 y SDK Android:

```powershell
rtk proxy flutter pub get --enforce-lockfile
rtk proxy flutter build apk --debug --dart-define=KORA_API_BASE_URL=http://127.0.0.1:8000/api/v2 --dart-define=KORA_SYNTHETIC_INTEGRATION=true
```

La APK debug permite HTTP exclusivamente a localhost/127.0.0.1. El código rechaza credenciales, query o fragmento en la URL, HTTP remoto y modo sintético en release. Fuera del debug de integración se exige HTTPS; sin URL configurada, el formulario permanece cerrado. Las conexiones PostgreSQL nunca se incluyen en la APK.

Desde la raíz, para parar:

```powershell
rtk proxy powershell -NoProfile -ExecutionPolicy Bypass -File scripts/integration.ps1 -Action Stop
```

No usar down --volumes ni borrar connection.env como paso habitual: se perderían cuentas sintéticas o credenciales de la base existente. Cualquier limpieza se debe decidir separadamente sobre el entorno local identificado.

## Evidencia y pendientes

Pruebas locales: 33 funcionales Flutter aprobadas, con dos capturas opcionales omitidas; análisis inicial sin incidencias. Backend: 57 aprobadas y 32 PostgreSQL omitidas por falta de servidor local. CI debe comprobar las 89, la compilación Android y la comunicación real del transporte Dart/Dio con FastAPI y PostgreSQL. Esas evidencias se registrarán después de ejecutarse, separadas de prueba física en Redmi.

El workflow Mobile API integration usa el mismo preparador/Compose y ejecuta tool/registration_http_smoke.dart sobre HTTP real: alta, mismo UUID en reintento y contacto duplicado rechazado. No sustituye la APK física, prueba de red Android o aceptación del usuario. Neon permanece cerrado, sin cuentas sintéticas importadas. PERF01, acceso, aprobación, canal real de incidentes y consentimiento definitivo siguen pendientes. Word CAM014 preparados localmente, sujetos al render e inspección ya requeridos.

Referencias: [Dio](https://pub.dev/packages/dio/versions/5.11.1), [ADB y servidor local](https://developer.android.com/develop/ui/views/layout/webapps/access-local-server), [seguridad de red Android](https://developer.android.com/privacy-and-security/security-config), [Docker en Windows](https://docs.docker.com/desktop/setup/install/windows-install/), [instalar WSL](https://learn.microsoft.com/en-us/windows/wsl/install).

## Corrección del trigger de consentimiento

La integración con rol limitado detectó que el trigger de API01 exigía UPDATE por su FOR SHARE. La migración 0002_consent_guard conserva la comprobación y el bloqueo dentro del trigger mediante SECURITY DEFINER, búsqueda fija pg_catalog,pg_temp y referencia plenamente calificada. Se revoca EXECUTE público y se concede explícitamente al rol de ejecución; la API sigue sin escritura de catálogo. GET de política usa SELECT ordinario. Esta corrección cambia la revisión de esquema requerida a 0002; no cambia las seis tablas o el contrato. Neon requiere upgrade no destructivo tras validar CI, sin cargar texto o cuentas sintéticos.

Platform Tools 37.0.3 se descargó del repositorio oficial de Google, verificó su checksum y extrajo en AppData/Local/Android/platform-tools, sin alterar PATH. El script Usb reconoce esa ubicación. No se detectó teléfono conectado en adb. Las elevaciones de WSL desde Codex no iniciaron el instalador; se preparó Instalar_WSL_Kora.ps1 en Descargas/Kora_Herramientas para ejecutar desde una terminal administradora, sin reinicio automático. Docker sigue en instalación pendiente de verificación.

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

28/11/2026 · Seguimiento CAM-2026-015: teléfono autorizado por ADB, redirección USB tcp:8000 configurada y APK dev.kora.kora_mobile.integration 0.3.0-integration iniciada con proceso activo. Android 16, código de modelo 25100RA69G; no se guarda número de serie. API local responde 200 preparada. Falta comprobar la carga del consentimiento y el registro desde la interfaz del teléfono; no se atribuye todavía prueba física del alta completa.

## Alta válida reportada desde Redmi

28/11/2026 · Seguimiento CAM-2026-015. El usuario confirma que el Redmi mostró Cuenta creada al registrar los datos sintéticos indicados. Una consulta de solo lectura a kora_test_mobile verificó una cuenta coincidente, credencial con hash Argon2id, únicamente rol pasajera, aceptación positiva de test-mobile-account-v1 y un recibo de idempotencia. Teléfono normalizado coincidente. No se publican hash, contraseña o identificador de cuenta.

La carga del consentimiento y el alta válida desde el teléfono quedan comprobadas mediante reporte del usuario más persistencia verificada; no se presenta como automatización de UI Android. Duplicados, desconexión/reintento y cambio de consentimiento en teléfono siguen pendientes, aunque cuenten con pruebas automatizadas separadas. No acredita sesión, habilitación de conductora, datos reales o cierre de fase. Evidencia: APP03_REGISTRO_FISICO_2026-11-28.json.

28/11/2026 · El usuario confirma rechazo de contactos repetidos con el mensaje literal Este correo o número no está disponible. Se verificó que la base local conserva dos cuentas en total (smoke y prueba física) y una sola con el teléfono original. No aumentó el número de cuentas. El caso repitió correo y celular juntos; aún no demuestra cada unicidad por separado. Se prepara la siguiente prueba con el mismo correo original y el teléfono ficticio +57 3205550100, válido por biblioteca y libre al comprobar. Sin datos reales o cierre de fase.

28/11/2026 · Prueba física de correo único aislado: el usuario confirma el mensaje de contacto no disponible al conservar su correo registrado y cambiar el celular a uno válido y libre. La consulta local mantiene dos cuentas; el celular alternativo sigue sin cuenta asociada. Queda comprobado este caso por reporte del usuario y consulta de persistencia. Siguiente caso: correo nuevo registro02@kora.example.invalid (libre al comprobar) y teléfono original. Recuperación por desconexión y cambio de consentimiento físicos pendientes; sin cierre de fase.

## Recuperación física tras respuesta perdida

28/11/2026 · APP03 / CAM-2026-015. Julian confirma corrección dinámica de errores de nombre, contraseña, correo, celular/código y consentimiento; límites de 100 caracteres, solo espacios, fechas futuras/imposibles y edad exacta, contraseña válida de 12 caracteres y categorías faltantes separadas. Son reportes manuales en Redmi de la APK del commit 28b1ba6, sin atribuir consultas de persistencia a cada validación.

Prueba controlada de respuesta perdida: un intermediario temporal en loopback, limitado a integración sintética local, recibió 201 del POST y cortó la primera respuesta. El teléfono mostró advertencia de resultado incierto y Reintentar el mismo envío. Julian confirmó Cuenta creada al reintentar. El intermediario verificó igual clave/cuerpo y misma respuesta 201, incluida la cuenta. Consulta de solo lectura: cuentas totales de 2 a 3, exactamente una cuenta coincidente con una credencial, un consentimiento y un recibo, únicamente rol pasajera. No hubo cuenta adicional por el reintento. El intermediario terminó y restauró USB tcp:8000 a API 8000; no se usó Neon ni se registraron cuerpos, claves o contraseña.

No confundir con la desconexión anterior: falló el GET previo de política, antes de preparar el POST, por lo que los campos editables y el botón original eran esperables. La prueba física actual acredita respuesta perdida y recuperación; el bloqueo efectivo de edición durante el envío incierto no fue confirmado explícitamente por el usuario. Cambio de versión de consentimiento, revisión humana y pendientes operativos continúan. No se cierra RF01/F2 ni se acredita sesión, aprobación o datos reales. Evidencia en APP03_REGISTRO_FISICO_2026-11-28.json; consolidación Word e inspección visual siguen pendientes.
