# Catálogo de repositorios oficiales de agentes IA

Fecha de consulta: 03-12-2026.
Estado: enlaces oficiales localizados; revisión de código, dependencias y seguridad pendiente. No se han clonado ni ejecutado estos proyectos.

## Candidatos de escritorio para Cybertron AI Agent Lab

| Agente/proyecto | Repositorio oficial | Licencia declarada | Uso previsto | Estado Cybertron |
|---|---|---|---|---|
| Goose | https://github.com/aaif-goose/goose | Apache-2.0 | Agente de escritorio/CLI, automatización y MCP | Candidato; revisar versión y seguridad antes de instalar |
| AionUi | https://github.com/iOfficeAI/AionUi | Apache-2.0 | Interfaz multiagente y coordinación de agentes CLI | Candidato; pendiente auditoría |
| OpenWork | https://github.com/different-ai/openwork | MIT en el núcleo fuera de ee/; ee/ tiene licencia OpenWork EE | Cowork de escritorio, archivos y MCP | Candidato; revisar límites de licencia por carpeta |
| Codex CLI | https://github.com/openai/codex | Apache-2.0 | Agente de programación | Referencia oficial del agente; no equivale a dar acceso al repositorio Cybertron |
| Kimi Code CLI | https://github.com/MoonshotAI/kimi-code | Revisar LICENSE del repositorio y versión vigente | Agente de programación de Moonshot AI | Proyecto distinto de Kimi Work; no confundir sus repositorios |

## Herramientas instaladas/propietarias sin repositorio de escritorio oficial verificado

| Producto | Estado del código fuente | Observación |
|---|---|---|
| Kimi Work | No se localizó un repositorio oficial de código fuente de la aplicación de escritorio | Producto distinto de Kimi Code CLI |
| Claude Desktop | No se localizó repositorio oficial público de la aplicación de escritorio | No usar repositorios de terceros como si fueran el código oficial |
| Antigravity | No se localizó repositorio oficial público de la aplicación | Producto propietario; verificar conectores desde la app |
| CodeRabbit | No se localizó repositorio público de la aplicación | Servicio propietario de revisión de PR; integrar mediante GitHub App oficial |

## Enlaces directos

- Goose: https://github.com/aaif-goose/goose
- Goose Releases: https://github.com/aaif-goose/goose/releases
- AionUi: https://github.com/iOfficeAI/AionUi
- AionUi Releases: https://github.com/iOfficeAI/AionUi/releases
- OpenWork: https://github.com/different-ai/openwork
- OpenWork Releases: https://github.com/different-ai/openwork/releases
- Codex: https://github.com/openai/codex
- Kimi Code CLI: https://github.com/MoonshotAI/kimi-code

## Reglas de uso

1. Estos enlaces son fuentes de código upstream, no permisos de acceso a repositorios de V1ctor9.
2. No crear forks, clones, instalaciones ni ejecuciones hasta aprobar la ficha de evaluación.
3. Verificar licencia del código, licencia del modelo, dependencias, scripts de instalación, workflows y política de datos por separado.
4. En OpenWork, no asumir que todo el monorepo es MIT: el directorio ee/ usa licencia OpenWork EE según su README.
5. Kimi Work y Kimi Code CLI son productos diferentes; el repositorio Kimi Code CLI no debe etiquetarse como fuente de Kimi Work.
6. Un enlace oficial no equivale a auditoría de seguridad ni certificación de ausencia de malware.