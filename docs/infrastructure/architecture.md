# Cybertron — infraestructura de automatización (fundación)

## Objetivo

Usar GitHub como centro de control y GitHub Actions como ejecutor de tareas puntuales en la nube, evitando mantener servidores o procesos permanentes en el portátil.

## Principios

- Priorizar planes gratuitos verificables y evitar pruebas que se conviertan en suscripciones.
- Mantener las automatizaciones en ramas y revisar los cambios mediante pull request.
- Aplicar permisos mínimos: los workflows iniciales solo tienen lectura del repositorio.
- No almacenar contraseñas, tokens ni claves en archivos del repositorio.
- No ejecutar código de proyectos de terceros durante una auditoría inicial.
- No publicar vídeos, desplegar servicios, borrar archivos ni modificar `main` automáticamente.
- Exigir aprobación humana antes de cualquier publicación, despliegue o acción con efectos externos.

## Componentes

| Componente | Responsabilidad inicial |
| --- | --- |
| GitHub | Código, documentación, ramas y revisiones |
| GitHub Actions | Comprobaciones puntuales y tareas programadas |
| Codex en Antigravity | Desarrollo y revisión bajo instrucciones y autorización |
| Cloudflare Workers | Complemento futuro, solo si aparece una necesidad concreta y el nivel gratuito sigue cumpliendo los criterios |

## Workflows incluidos en esta primera base

- `.github/workflows/cybertron-health.yml`: ejecución manual o semanal; muestra contexto del repositorio. No necesita checkout ni modifica archivos.
- `.github/workflows/repository-audit.yml`: ejecución manual; lista los archivos versionados. Tiene permiso de lectura y no ejecuta scripts del proyecto.

## Límites y costes

GitHub Actions tiene cuotas y condiciones que dependen de la visibilidad del repositorio, tipo de runner y uso. Antes de ampliar las tareas se debe verificar el consumo y las condiciones vigentes en la configuración de facturación de GitHub. No se debe asumir que cualquier ejecución o recurso adicional es ilimitado.

## Próximas etapas (no ejecutadas)

1. Ejecutar manualmente el workflow de salud y comprobar el resultado.
2. Revisar el inventario y acordar el alcance de la auditoría de Semillitas.
3. Diseñar la automatización de contenidos con aprobación humana antes de publicar.

Esta documentación describe la arquitectura propuesta; no afirma que las etapas pendientes estén operativas.
