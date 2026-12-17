# Fases brechas y requerimientos

**17/12/2026 · F3 en curso.** AUD-RF02/DT02 implementada y verificada localmente. La primera negativa y el rechazo de la primera apelación permiten apelar. El rechazo de la segunda inicia la espera. El siguiente paso es AUD-RF01, comprobar el mismo expediente desde el teléfono y el portal desplegado. Los cortes anteriores se conservan como antecedente.

Actualización 2026-12-16: la base local ya incorpora `origin/main` a21b623; DT01 y DT09 de la auditoría están resueltas. El paso 1 del roadmap está realizado localmente y su publicación se registra en 04. La matriz y las puertas de aceptación de producto se conservan: esta sincronización no implementa viajes ni corrige todavía el rechazo definitivo. El corte inferior y sus 31 días corresponden al 14/12; al 16/12 restan 29 días calendario hasta la fecha tentativa, sin replanificación aprobada.

Corte 2026-12-14: remoto a21b623, local fc01f30. Must/Should/Could son prioridades propuestas para reactivación, no nuevos compromisos de plazo o autorización de datos. Implementado, probado en CI, desplegado y aceptado en teléfono son estados distintos. No hay evidencia suficiente para declarar completadas integralmente F0–F7.

## Unidades completadas con evidencia acotada

| Unidad | Evidencia | Límite de la conclusión |
|---|---|---|
| Apariencia Android APP01 | `apps/mobile/lib/features/appearance`, `core/appearance`, tests y entregas documentadas | No prueba movilidad, GPS ni accesibilidad integral |
| Alta v2 y REM01 | `services/api/src/kora_api/registration.py`, `registration_validation.py`, `invitations.py`, tests de piloto y CI API/integración | No verifica propiedad del buzón; protección por proceso; ensayo remoto completo pendiente de evidencia |
| Sesiones SES01 | `sessions.py`, `features/session`, `Contratos/sessions-v2.openapi.json`, migración 0004 | Sin recuperación/cambio de contraseña ni revocación global |
| Solicitud escrita CON01 | `driver_applications.py`, `features/driver`, `admin-api/app/routers/admin.py`, portal `features/driver-applications`, migración 0005 | Código y pruebas; publicación/configuración/flujo físico deben verificarse; discrepancia de espera definitiva |
| Respaldo del responsable | `AUTORIZACION_CONDUCTORA_APROBACION.json`, `CONDUCTORA_DECISIONES_2026-12-04.json`, consentimiento y política | Aprobación del texto y diez puntos ya recibida; no pedirla de nuevo sin cambio material |
| Publicación de autorización | `driver_authorization.py` remoto y `SOLICITUD_CONDUCTORA.md` paso 5 | Repo informa una fila en Neon del 04/12; esta auditoría no consultó Neon |

## Fases en progreso o incompletas

| Fase del plan | Situación real | Puerta de cierre que falta |
|---|---|---|
| F0 bases / F1 requisitos | Acuerdos, visión, contratos iniciales y aprobaciones; narrativas históricas contradictorias | Fuente vigente única, SRS/contratos por historia y matriz de evidencias revisados por Julian y John |
| F2 base y viabilidad | Dos API, portal y móvil con CI; Neon/Render/Vercel documentados | Entorno reproducible con roles limitados y flujo Android→API→Neon→portal; viabilidad de GPS/biometría y licencias técnicas |
| F3 identidad y viaje | Cuentas, sesión y solicitud; aprobación escrita no habilita viajes | Cerrar revisión y apelaciones correctas, identidad/vida genuinas, ciclo real de viaje con concurrencia/roles |
| F4 ubicación/rutas | Portal tiene mapa y cálculo/monitoring de prototipo; Android carece del recorrido real | Captura y cola GPS, rutas persistidas/versionadas, desviación/paradas/pérdida de señal evaluadas |
| F5 alertas/sincronización | Portal contiene vistas, WebSocket y enlace público; origen móvil legado solo test | Eventos persistidos, entrega/reintento/atención real, recuperación REST, enlace seguro integrado al viaje real |
| F6 evaluación | Baterías automáticas parciales y reportes físicos de registro | Pruebas integrales, seguridad, rendimiento, usabilidad y métricas del protocolo; defectos críticos cerrados |
| F7 entrega | Código, locks y APK debug anteriores | Firma estable, artefactos trazables, manuales y Word actuales, restauración e instalación por el otro integrante |

El plan de noviembre ubica F3 del 07 al 16/12 y entrega tentativa el 14/01/2027. Esas ventanas no demuestran avance ni una garantía; quedan 31 días calendario entre este corte y el objetivo. Mantener 30 h aproximadas por persona/semana y backend dentro de esa capacidad; reestimar historias y reservas antes de comprometer una entrega.

## Roadmap de reactivación y salida

1. Preservar y sincronizar: documentos de esta auditoría, archivo untracked ajeno y tres commits ausentes. Resolver la excepción docs/rag del verificador en tarea posterior.
2. Cerrar primera entrega: comprobar migraciones/permisos, publicación de autorización exacta y DRIVER_AUTHORIZATION_VERSION; corregir espera tras rechazo definitivo; instalar APK de fuente conocida y recorrer cuenta, sesión, solicitud, correcciones y dos apelaciones con portal real.
3. Diseñar y conectar viajes: conservar cuenta kora, asignación/matching, solicitudes concurrentes, cancelación e historial. No reutilizar `/api/v1/mobile` test-only como backend de producción.
4. Resolver identidad y vida antes de permitir inicio: evaluar proveedor/modelos, licencias y ataques, consentimientos propios, cifrado y borrado. La elegibilidad de usuarias necesita reglas humanas/documentales definidas; no inferir género mediante reconocimiento facial. La verificación de pasajeras también requiere definir necesidad y alcance, no asumir biometría por defecto.
5. Integrar GPS y análisis: permisos Android, segundo plano, precisión, cola durable, rutas/versiones, anomalías explicables y evaluación separada de calibración.
6. Integrar SOS, alertas y monitoreo: destinatarios, escalamiento, reintentos y acuse humano, enlace revocable y recuperación tras reinicio. No prometer atención de emergencias permanente o despacho automático.
7. Endurecer y evaluar: autenticación, abuso/proxy, permisos, privacidad, restauración, pruebas de carga y accesibilidad/rendimiento en el Redmi. Ejecutar el protocolo académico autorizado.
8. Entregar: APK firmada, web/API reproducibles, manuales y evidencia RF/RNF, revisión cruzada y acta académica real.

## Matriz priorizada propuesta

Los identificadores AUD son de esta auditoría; no renumeran RF01–RF13 ni RNF01–RNF08 originales. RSEG es una clasificación complementaria, no un contrato nuevo.

| ID | Tipo / prioridad | Pendiente y módulo | Aceptación verificable |
|---|---|---|---|
| AUD-RF01 | RF / Must | Cierre de alta, sesión y solicitud desplegadas; móvil/API/portal | Mismo ID y estado en teléfono y portal; prueba negativa por rol; reintento no duplica |
| AUD-RF02 | RF / Must | Rechazo definitivo y dos apelaciones; ambas API | Primera negativa permite apelación; segunda apelación negativa inicia exactamente 30 días de espera; reloj del móvil no habilita reenvío |
| AUD-RF03 | RF / Should | Recuperación/cambio de contraseña; API/móvil | Credencial recuperada mediante prueba de titularidad, token de un uso y expiración; se invalidan accesos según política |
| AUD-RF04 | RF / Must | Matching y ciclo de viaje real; API/móvil | Dos aceptaciones concurrentes asignan una sola conductora; viaje ajeno o transición inválida se rechaza; mismo ID en web |
| AUD-RF05 | RF / Must | Identidad uno a uno y detección de vida; trabajador/API | Foto/vídeo de reproducción, fallo y vencimiento bloquean ready; resultado registra modelo, fecha y umbral |
| AUD-RF06 | RF / Must | Verificación periódica segura; móvil/API | Ningún gesto/captura interactiva solicitado en movimiento; aplazamiento y vencimiento tienen estado explícito |
| AUD-RF07 | RF / Must | Ruta prevista y cambios; móvil/API/portal | Misma versión persistida en clientes; cambios autorizados dejan actor/motivo y conservan historial |
| AUD-RF08 | RF / Must | GPS en segundo plano y cola offline; Android/API | Pantalla apagada, pérdida de permiso y corte/reinicio recuperan posiciones sin duplicados ni fingir actualidad |
| AUD-RF09 | RF / Must | Desvíos/paradas/señal e índice; monitoring/API | Casos etiquetados reproducen factores/nivel; datos insuficientes son visibles y no una probabilidad de delito |
| AUD-RF10 | RF / Must | SOS/alertas y atención; móvil/portal/API | Pendiente sin red, envío, recepción y acuse humano separados; reintentos no duplican; escalamiento probado |
| AUD-RF11 | RF / Must | Seguimiento compartido; API/portal | Enlace opaco vencido, revocado o ajeno devuelve denegación; solo expone datos mínimos del viaje |
| AUD-RF12 | RF / Must | Retiro/eliminación y conservación; API/operación | Solicitud trazable elimina o retiene justificadamente cada dato/derivado/copia; respeta prueba mínima de autorización |
| AUD-RF13 | RF / Should | Avisos de cambios de solicitud; móvil/API | Decisión persistida se recupera aunque falle notificación; no usar push como fuente de estado |
| AUD-RNF01 | RNF / Must | Compilación reproducible; todos | Mismos locks y versiones en equipo limpio; npm build y APK firmada se generan con fuente/hashes registrados |
| AUD-RNF02 | RNF / Must | Eventos durables y REST de recuperación; API/portal | Tras reinicio se recuperan eventos ordenados por viaje sin pérdidas ni duplicados; no depende de deque |
| AUD-RNF03 | RNF / Must | Rendimiento y señal; móvil/API | Medir objetivos del plan: p95 GPS→evento <=5 s y dato desactualizado >30 s, con muestras/red declaradas |
| AUD-RNF04 | RNF / Must | Respaldo y recuperación; DB/operación | Restauración ensayada y eliminación reaplicada; RPO/RTO acordados y tiempos observados documentados |
| AUD-RNF05 | RNF / Should | Accesibilidad y PERF01; móvil/web | Tareas críticas con TalkBack/teclado/texto ampliado sin bloqueos; tirones medidos en profile y corregidos |
| AUD-RNF06 | RNF / Must | Evaluación académica; equipo | Protocolo, muestra y errores publicados; objetivos biométricos/rutas/usabilidad del plan contrastados sin inventar tasas |
| AUD-RSEG01 | RSEG / Must | Autorización por recurso; ambas API | Cuentas/roles ajenos no acceden a solicitudes, viajes, ubicaciones o documentos; casos negativos automatizados |
| AUD-RSEG02 | RSEG / Must | Secretos, TLS y permisos; despliegue | Clientes sin credenciales DB; runtime no propietario; catálogo inmutable y permisos comprobados |
| AUD-RSEG03 | RSEG / Must | Consentimientos separados; API/móvil | Texto/huella/versiones coinciden; casilla inicialmente desmarcada; nueva finalidad no reutiliza consentimiento viejo |
| AUD-RSEG04 | RSEG / Must | Identidad administrativa; portal | Acción sensible atribuible a persona nominativa; compartir verificacion@ no se presenta como trazabilidad personal |
| AUD-RSEG05 | RSEG / Must | Limitación distribuida y proxy; API | Origen no falsificable por X-Forwarded-For de cliente; límites coherentes con más de un worker |
| AUD-RSEG06 | RSEG / Must | Biometría/documentos y elegibilidad; API/operación | Necesidad, acceso, cifrado, conservación y autorización definidos antes de capturar; sin inferencia automática de género |
| AUD-RSEG07 | RSEG / Should | Titularidad del correo; API | Invitación por HMAC no se confunde con verificación; desafío de un uso/expiración acredita el buzón |
| AUD-RF14 | RF / Could | Pagos/tarifas comerciales, fuera de línea base | Solo si se aprueba ampliación: proveedor y sandbox, idempotencia, conciliación/reembolso y PCI según integración elegida |

## Alcance académico frente a producción comercial

`Documentación/VISION.md` excluye pagos reales, tarifas dinámicas, despacho masivo, operación comercial abierta, iOS, tiendas y enlace directo con autoridades. El ejemplo de pagos en la solicitud de auditoría no es aprobación de esa ampliación: se documenta como Could condicionado, no como Must para graduarse. Una eventual producción comercial necesita además revisar requisitos operativos y regulatorios aplicables en una tarea específica; esta auditoría no emite una habilitación jurídica.

No se reabren decisiones cerradas: Julian responsable, John web, Julian móvil y ambos backend; piloto Colombia/automóviles desde 1990, categorías B1–B3/C1–C3, licencia vigente, sin mínimo de experiencia o antigüedad. Primera entrega cuenta/aprobación; segunda incorpora biometría. La fase completa termina por evidencia de sus criterios, no por una fecha o un build verde.
