# Cybertron AI Agent Lab

Estado: estructura documental creada en GitHub. No se han instalado, conectado ni ejecutado agentes.

## Objetivo
Evaluar agentes de escritorio gratuitos/open source y sus integraciones antes de incorporarlos a las operaciones de Cybertron.

## Carpetas del laboratorio

- 01-candidatos/: fichas de cada agente y enlaces a upstream.
- 02-evaluaciones/: resultados de revisión documental, licencia, mantenimiento, dependencias y seguridad.
- 03-pruebas-controladas/: casos de prueba con archivos sintéticos y sin credenciales.
- 04-resultados/: informes comparativos y evidencias reproducibles.
- 05-aprobados/: agentes que superen criterios mínimos y reciban aprobación del propietario.
- 06-descartados/: proyectos rechazados y motivo.

## Primera cohorte

1. OpenWork — https://github.com/different-ai/openwork
2. AionUi — https://github.com/iOfficeAI/AionUi
3. Goose — https://github.com/aaif-goose/goose

Referencias complementarias: Codex https://github.com/openai/codex y Kimi Code CLI https://github.com/MoonshotAI/kimi-code. No son equivalentes a Kimi Work ni a Claude Desktop.

## Protocolo de laboratorio

1. Revisar upstream, licencia, release, commits, SECURITY.md, dependencias y workflows.
2. Comprobar instalador y checksum/firma cuando el proveedor los publique.
3. Probar primero en carpeta aislada con datos sintéticos.
4. Iniciar en modo lectura y aprobación manual; no dar acceso a repositorios privados.
5. No ejecutar scripts de instalación ni workflows desconocidos durante la fase documental.
6. Medir RAM, CPU, latencia, calidad en español y cuota/coste del proveedor de modelos.
7. Guardar versión exacta, fecha, configuración sin secretos y evidencia de cada prueba.
8. Aprobar cada agente individualmente; no habilitar accesos en bloque.

## Criterios de puntuación (100 puntos)

| Criterio | Peso |
|---|---:|
| Seguridad, aislamiento y permisos | 25 |
| Capacidades gratuitas y costes reales | 20 |
| Calidad de resultados | 20 |
| Consumo de recursos en el portátil | 15 |
| Integración MCP/GitHub y facilidad de uso | 10 |
| Mantenimiento, licencia y documentación | 10 |

Un agente no se aprueba si presenta riesgos críticos sin mitigación, solicita permisos excesivos o no permite evitar la ejecución automática.

## Restricciones

- No usar repositorios privados de V1ctor9 en el laboratorio.
- No conceder acceso de escritura a los repositorios de Cybertron.
- No ejecutar ARTEX, ARTEX5, scripts de terceros ni herramientas de seguridad sobre sistemas reales.
- No almacenar tokens, contraseñas, claves API ni archivos .env en GitHub.
- No confundir revisión documental con pruebas dinámicas ejecutadas.