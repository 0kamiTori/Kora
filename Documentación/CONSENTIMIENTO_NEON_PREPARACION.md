# Preparación del consentimiento para el registro remoto

28/11/2026 · CAM-2026-016. Preparación documental solicitada por Julian. No habilita cuentas reales, no modifica Neon, no cambia v2 ni los permisos del catálogo.

## Contenido aprobado y pendientes para publicar

La autorización de cuenta está en CONSENTIMIENTO_CUENTA_BORRADOR.md y su política completa en POLITICA_TRATAMIENTO_DATOS.md. La API ya tiene versiones de consentimiento, huella y constancia de aceptación. APP03 muestra el texto del servidor y no incorpora una política ficticia para aprobar personas reales.

Julian autorizó correo y teléfono para publicación, aceptó los plazos y eligió piloto cerrado por invitación. Confirmó domicilio en Bucaramanga, Santander, Colombia; el correo autorizado sirve como dirección electrónica. Los datos de identificación y contacto están completos. Julian aprobó expresamente el contenido de ambos documentos el 28/11/2026, sujeto a completar pendientes técnicos antes de datos reales; evidencia en CONSENTIMIENTO_APROBACION.json. Para publicar faltan además proveedor/país de API y respaldos, condiciones aplicables de Neon, canal de derechos probado y ejecución de conservación/eliminación. No inferir contactos de commits ni aprobación académica. La preparación Word queda sujeta a render e inspección visual; no afirmar actualización de los Word publicados.

## Ruta técnica para una historia posterior

1. Conservar la aprobación de contenido registrada; completar información operativa y de proveedores sin alterar silenciosamente el alcance aprobado. Revisar cualquier cambio material del texto. Publicar política en dirección estable accesible desde Android y web. Preparar Word de revisión con la misma redacción y registro de cambios.
2. La situación registrada el 02/12 es una base Neon de desarrollo compartida por ambas API, sin entorno de piloto separado. Solicitar el respaldo explícito del responsable sobre ese uso en CONFIRMACION_RESPONSABLE_PILOTO.md; no presentarlo como aislamiento técnico. Separar credenciales de operación/migración, registrar región y retención de copias, y mantener pruebas destructivas exclusivamente en bases locales desechables. No trasladar cuentas sintéticas al piloto ni asumir que kora_dev es la base desplegada.
3. REM01 ya implementa REGISTRATION_MODE=pilot con guardas propias e invitaciones. synthetic_test conserva su restricción local y correos .invalid. Añadir una política a Neon no habilita el registro: comprobar el despliegue y configurar deliberadamente el modo del piloto según OPERACION_PILOTO_CERRADO.md. No relajar las guardas sintéticas.
4. Implementar y probar una activación deliberada de piloto, con autorización de entorno, controles de abuso, despliegue HTTPS, acceso administrativo mínimo y atención de incidentes. Revisar cómo validar invitaciones si se escoge piloto cerrado. No inventar variables de activación todavía inexistentes.
5. Con el operador de migración, registrar una versión real nueva e inmutable (identificador candidato account-consent-v1, sin prefijo test), texto aprobado completo, huella y aprobación/fecha efectivas. Mantener al rol de API sin escritura de consent_versions; conservar el trigger 0002 con SECURITY DEFINER, search_path fijo y EXECUTE explícito. No modificar filas aprobadas anteriores ni insertar el texto de prueba en Neon.
6. Configurar la API para servir exactamente esa versión. Conectar la APK a la API HTTPS, nunca directamente al pooler PostgreSQL. HMAC, contraseña del rol y credencial propietaria permanecen fuera de APK/Git/documentos.
7. Probar primero en entorno remoto separado con participantes ficticias y controles equivalentes: política activa, consentimiento obligatorio, edad, rechazo de versión desactualizada, recuperación idempotente, duplicados, permisos y fallos. La suite destructiva existente no debe apuntar a Neon.
8. Verificar eliminación, prueba de autorización, atención de derechos, backups y restauración, y registro/entrega de incidentes. Si alguna promesa de la política no puede cumplirse, corregir su implementación o revisar el texto antes de habilitar personas reales.

## Avance de la ruta técnica

01/12/2026 · REM01. Los pasos 3 y 4 tienen código y pruebas locales: modo pilot con guardas propias e invitaciones por huella de correo (migración 0003). No hay activación: los pasos 1, 2 y 5 a 8 siguen pendientes, igual que el despliegue HTTPS, el control de abuso para varios procesos y el rol mínimo. Detalle en ESTADO.md.

02/12/2026. El paso 5 se ejecutó ese día: account-consent-v1 está registrado en Neon. Comandos de los pasos 5 y 4, ambos con la credencial de migración; el de invitaciones sigue sin ejecutar:

```
python -m kora_api.consent publish --version account-consent-v1 < texto_aprobado.txt
python -m kora_api.invitations add --days 14 < correos.txt
```

El primero exige el texto final completo; el segundo, la REGISTRATION_HMAC_KEY que usará el servicio desplegado.

## Criterios de aceptación documental

- Responsable y contactos completos autorizados para publicación; canal probado.
- Alcance, datos y finalidades coinciden con el producto entregado, sin incluir biometría, documentos o viajes por anticipado.
- Conservación elegida y procedimientos asignados; no se confunde idempotencia de 24 h con borrado automático.
- Proveedores, países y condiciones de tratamiento documentados; no afirmar cumplimiento colombiano por un certificado o DPA genérico.
- Texto íntegro y versión visibles, casilla desmarcada y aceptación persistida con fecha; historial conservado.
- Aprobación del contenido registrada por Julian. La publicación y el cumplimiento operativo siguen pendientes; no se confunde esa aprobación con autorización de participantes ni activación remota.

## Evidencia de prueba física de cambio de consentimiento

Julian afirma haber observado en el teléfono el nuevo texto, casilla desmarcada y solicitud de aceptar de nuevo. Ese reporte es distinto de la prueba controlada de respuesta perdida: aún no se ha correlacionado con una modificación de versión de servidor. No marcar ese caso como verificado de extremo a extremo por el reporte aislado.


## Seguimiento DOC26 del 02 de diciembre

La confirmación ampliada del responsable aporta respaldo escrito; no añade una variable o bloqueo de software. Solicitud y seis puntos en CONFIRMACION_RESPONSABLE_PILOTO.md. Las cuatro tareas operativas están en OPERACION_PILOTO_CERRADO.md. La aprobación original del 28/11 y los reportes de John se conservan; no se registró una respuesta nueva ni se operaron servicios remotos en esta tarea.
