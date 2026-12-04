# Cybertron AI Agent Lab

Estado: estructura documental; agentes externos aún no están conectados ni desplegados.

## Objetivo
Organizar los agentes de IA de Cybertron, sus responsabilidades, permisos y repositorios autorizados. El acceso se asigna por aplicación y por repositorio; no se comparten tokens entre agentes.

## Agentes
- ChatGPT — Cybertron AI Manager: coordinación, planificación, auditoría documental y supervisión.
- Kimi Work — investigación, análisis de archivos y operaciones documentales.
- Claude Desktop — análisis de arquitectura, documentación y segunda opinión.
- Codex — desarrollo, pruebas y propuestas de cambios en ramas de trabajo.
- Antigravity — IDE y experimentación en workspaces locales seleccionados.
- CodeRabbit — revisión automática de Pull Requests.
- Goose — agente técnico experimental para automatización y MCP.
- AionUi — banco experimental para coordinación multiagente.
- OpenWork — agente experimental para trabajo con archivos y documentos.

## Reglas globales
1. Lectura como permiso inicial para repositorios públicos.
2. El repositorio privado desktop-tutorial queda excluido de agentes externos hasta que el usuario lo seleccione expresamente en la autorización de cada aplicación.
3. En Cybertron, la única escritura actualmente autorizada es documentación dentro de la rama research/catalogo-open-source. No modificar main.
4. ARTEX, ARTEX2, ARTEX3, ARTEX4, ARTEX-Pro, ARTEX5, artex-global y rerun: solo lectura y auditoría. Proponer cambios; no ejecutarlos sin autorización específica.
5. No borrar, publicar, crear forks, cambiar visibilidad, alterar permisos ni fusionar ramas sin autorización expresa.
6. No ejecutar código desconocido. Usar sandbox y datos sintéticos.
7. No compartir Personal Access Tokens entre herramientas. Preferir OAuth/GitHub App con permisos mínimos.
8. Revisar privacidad, retención, uso para entrenamiento, subprocesadores y permisos antes de conectar proveedores externos.
9. Todo cambio debe ir en rama de trabajo y pasar revisión humana. Nunca habilitar auto-merge.
10. Un agente no puede aprobar su propio cambio ni declarar pruebas ejecutadas sin evidencia.

## Documentos
- 01-matriz-acceso-repositorios.md
- 02-roles-y-responsabilidades.md
- 03-procedimiento-conexion-github.md

## Limitación
Esta estructura documenta la arquitectura y los permisos previstos. No instala agentes, no concede permisos a aplicaciones externas ni crea conexiones OAuth. Cada conexión externa debe autorizarse en su propia interfaz de GitHub por el usuario.

## Repositorios upstream y laboratorio

- [Catálogo de repositorios oficiales de agentes IA](04-catalogo-repositorios-agentes.md)
- [Cybertron AI Agent Lab](../05-LABORATORIO-AGENTES/README.md)
