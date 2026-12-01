# Köra en Claude Code

Lee estas reglas junto con las instrucciones del proyecto.

@AGENTS.md

Antes de editar, ejecuta git status --short --branch y git log -1 --oneline. Lee Documentación/TRASPASO_CLAUDE.md y Documentación/RAID.md. Para el estado, verifica el código y las evidencias del commit activo. Algunos resúmenes de README.md y AGENTS.md son anteriores a la prueba física y a la integración del portal. Usa el final de ESTADO.md y las evidencias enlazadas para esos hechos.

Trabaja una historia verificable por vez. Las cuentas de la app tienen una sola fuente, services/api y kora.accounts. Conserva la integración sintética aislada y los permisos de la migración 0002. Las rutas móviles de services/admin-api son dobles de prueba. Conserva la separación entre consentimiento de cuenta y autorizaciones posteriores de biometría y ubicación. Nunca leas ni copies valores de .env, conexiones Neon, credenciales, sesiones o datos personales para reconstruir contexto.

La primera sesión es de lectura y diagnóstico. Presenta la rama, el avance comprobado, las brechas y una historia propuesta con criterios de aceptación antes de editar. Registra cambios y evidencias conforme a AGENTS.md.
