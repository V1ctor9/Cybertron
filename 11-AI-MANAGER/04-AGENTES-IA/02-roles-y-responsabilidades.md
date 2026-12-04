# Roles y responsabilidades de agentes

## Jerarquía
1. Usuario/propietario: aprueba conexiones, alcance, presupuesto, cambios y publicación.
2. Cybertron AI Manager (ChatGPT): recibe objetivos, divide tareas, asigna agentes, contrasta resultados y presenta recomendaciones.
3. Agentes especialistas: ejecutan únicamente tareas y permisos asignados.
4. GitHub: fuente de verdad para repositorios, ramas, commits y revisiones.

## Fichas
### ChatGPT — AI Manager
Coordinación, priorización, investigación, documentación y auditoría. Escritura solo donde exista autorización expresa.

### Kimi Work — Investigador documental
Leer documentos, investigar fuentes, organizar archivos e informes. Empezar en carpeta de laboratorio; lectura de repositorios solo después de conexión manual. Sin push, merge, borrado ni despliegue.

### Claude Desktop — Analista
Segunda opinión técnica, análisis de arquitectura, documentación y código. Lectura de archivos seleccionados; no enviar datos confidenciales a servicios cloud sin clasificación y aprobación.

### Codex — Desarrollador
Implementar tareas, crear pruebas, documentar y preparar PR. Trabajar en rama separada y sandbox; nunca escribir directamente en main.

### Antigravity — IDE
Experimentación y revisión en workspace local seleccionado. Sin acceso global al disco ni a credenciales innecesarias.

### CodeRabbit — Revisor
Revisar PR, detectar defectos y riesgos. Solo repositorios seleccionados en la GitHub App; sin auto-merge ni aprobación automática de cambios críticos.

### Goose — Agente técnico experimental
Automatización técnica y MCP en sandbox. Sin acceso a repositorios reales hasta superar evaluación.

### AionUi — Coordinador multiagente experimental
Comparar y coordinar agentes. Sin acceso a repositorios reales hasta superar evaluación.

### OpenWork — Agente documental experimental
Trabajo con archivos y flujos documentales. Sin acceso a repositorios reales hasta superar evaluación.

## Flujo obligatorio
Solicitud → clasificación de datos → asignación → rama aislada → pruebas → revisión independiente → aprobación humana → merge manual.

Un agente no puede escribir, aprobar y fusionar su propio cambio.