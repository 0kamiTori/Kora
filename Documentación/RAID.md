# RAID de Köra

Registro de riesgos, supuestos, incidencias y dependencias al 30/11/2026. Responsables indicados para seguimiento. La resolución de decisiones se formaliza en [DECISIONES.md](DECISIONES.md).

| ID | Riesgo | Impacto y medida | Responsable / estado |
| --- | --- | --- | --- |
| R1 | Desviación de contratos entre portal y API compartida | Alto. Comparar estados, eventos e idempotencia antes de conectar flujos. Acordar P12 y mantener una fuente de cuentas. | Julian y John / abierto |
| R2 | Tratamiento prematuro de datos personales | Alto. Habilitación condicionada a roles limitados, consentimiento publicado, HTTPS, derechos, borrado, respaldos e incidentes. Usar datos ficticios en desarrollo. | Julian y backend / abierto |
| R3 | Señal GPS, falsos positivos y distracción | Alto. Probar calidad de señal, pérdidas y eventos repetidos. Biometría interactiva con el vehículo detenido. | Julian y backend / abierto |
| R4 | Calendario de sustentación anterior a la evidencia de cierre | Alto. Priorizar entregas verificables y acordar el corte académico con el director. | Julian y John / abierto |

| ID | Supuesto | Cómo verificar | Responsable / estado |
| --- | --- | --- | --- |
| A1 | 30 h por persona por semana y entrega tentativa 14/01/2027 | Revisar capacidad y fecha con el equipo y la institución. Backend incluido dentro de esas horas. | Julian y John / provisional |
| A2 | Piloto académico cerrado en Colombia con automóviles | Confirmar protocolo, población, autorización y entorno antes de participantes reales. | Julian y director / condicionado |
| A3 | La base compartida para pruebas puede reproducirse localmente | Arrancar ambos servicios sobre una base aislada y comprobar el flujo alta v2 → portal. | Ambos / comprobado en pruebas automatizadas el 01/12/2026 (WEB01, ver ESTADO.md); falta con ambas API por HTTP y desde Android |

| ID | Incidencia o brecha actual | Criterio para resolver | Responsable / estado |
| --- | --- | --- | --- |
| I1 | Portal tiene flujos que aún consumen dobles de prueba | Vincular datos canónicos e integrar permisos y estados según la decisión de arquitectura. | John y backend / abierto |
| I2 | Alta real cerrada y la base del portal fue verificada con rol propietario | Preparar rol mínimo, comprobar privilegios y pasar las puertas operativas de consentimiento sin tocar datos reales. | Ambos / abierto. 01/12/2026: roles kora_api_app y kora_portal_app creados en Neon con permisos mínimos; falta que los servicios desplegados los usen |
| I3 | Tirones Android PERF01 | Medir en dispositivo físico en modo profile, registrar causa, corrección y comparación. | Julian / abierto |
| I4 | Guías y Word con cortes distintos | Sincronizar con evidencia, mantener antecedentes y renderizar los Word actualizados. | Ambos / abierto |
| I5 | No hay sesión móvil, aprobación integral, biometría ni alertas desde Android | Historias independientes con pruebas de backend, cliente y escenario realista en entorno de prueba. | Ambos / abierto |

| ID | Dependencia | Condición | Responsable / estado |
| --- | --- | --- | --- |
| D1 | Windows, Flutter, Android SDK, ADB, Docker/WSL, Python y Node | Verificar versiones contra guías y usar base local aislada. Condicionar pruebas físicas a un Android autorizado. | Julian y John / verificar por equipo |
| D2 | Revisión cruzada y acuerdos de identidad, permisos y contratos | Revisión del otro integrante y evidencia en trazabilidad antes de cerrar historias compartidas. | Ambos / abierta |
| D3 | Autorización institucional para sustentación y evaluación con participantes | Confirmar procedimiento, avales y protocolo antes de comprometer fechas o iniciar piloto. | Equipo y director / abierta |

Al cambiar una entrada, registrar fecha, evidencia y próximo paso. Los supuestos siguen provisionales hasta su verificación.
