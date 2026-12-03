# Cybertron — Catálogo de tecnología abierta

**Objetivo:** localizar, evaluar y organizar código, modelos, datasets y herramientas que puedan servir a Cybertron y a sus proyectos.

## Estado
- Catálogo inicial de investigación; no equivale a aprobación, auditoría de seguridad ni validación de licencias.
- Los enlaces apuntan a repositorios de sus autores o mantenedores.
- Se priorizarán proyectos mantenidos, documentación clara, instalación reproducible y licencias compatibles con el uso previsto.
- No se instalará ni ejecutará código automáticamente desde este catálogo.

## Reglas de clasificación
1. **Código abierto:** código disponible con licencia que concede derechos de uso, modificación y distribución.
2. **Pesos abiertos:** pesos descargables; revisar por separado licencia, restricciones de uso y disponibilidad de datos/código de entrenamiento.
3. **Código público / source-available:** código visible, pero con condiciones que pueden no cumplir la definición de software libre.
4. **API gratuita:** servicio remoto con cuota o límites; no es software local ni necesariamente gratuito de forma permanente.

## Índice
- [00 — Criterios y método](00-criterios-y-metodo.md)
- [01 — Modelos y repositorios oficiales de IA](01-modelos-y-repositorios-oficiales-ia.md)
- [02 — Ejecución local e infraestructura de modelos](02-inferencia-y-modelos-locales.md)
- [03 — Agentes, programación y herramientas de desarrollo](03-agentes-programacion-y-desarrollo.md)
- [04 — Ciberseguridad defensiva](04-ciberseguridad-defensiva.md)
- [05 — Satélites, SIG y análisis geoespacial](05-satelites-y-geoespacial.md)
- [06 — Energía marina y renovables](06-energia-marina-y-renovables.md)
- [07 — Automatización y agentes visuales](07-automatizacion-y-agentes.md)
- [08 — Audio, vídeo y producción audiovisual](08-audio-video-youtube.md)
- [09 — ERP, web e ITSM](09-erp-web-itsm.md)
- [10 — Auditoría de activos propios](10-auditoria-activos-propios.md)

## Prioridades Cybertron
1. Cybertron AI Manager y laboratorio local de IA.
2. Automatización de Semillitas de la Biblia.
3. Cybertron Cybersecurity.
4. Ojo de Dios: observación territorial civil, fuentes legales y supervisión humana.
5. Atlas Nacional de Potencial Energético Marino.
6. Data Center estratégico de Palmira.

## Principio de seguridad
No subir secretos, tokens, claves, credenciales, datos personales ni información sensible. Antes de incorporar un proyecto: revisar licencia, actividad, dependencias, permisos, riesgos de cadena de suministro, requisitos de hardware y coste operativo.

## Corte del radar — 2026-12-02

Actualización documental en la rama `research/catalogo-open-source`:

- [00 — Criterios y método](00-criterios-y-metodo.md): estados separados de catálogo, esquema de metadatos geoespaciales y referencias oficiales NIST/ITIL.
- [04 — Ciberseguridad defensiva](04-ciberseguridad-defensiva.md): Pipelock preseleccionado, con fallos de CI pendientes de análisis.
- [05 — Satélites y geoespacial](05-satelites-y-geoespacial.md): STAC de Copernicus, dataset SAR Level-0 sin FDBAQ, s1isp, SNAP, MintPy y estudio InSAR colombiano.
- [06 — Energía marina y renovables](06-energia-marina-y-renovables.md): Sentinel-1 Level-2 Ocean (viento, espectros de swell y velocidad radial) como fuente complementaria para el Atlas.
- [07 — Automatización y agentes](07-automatizacion-y-agentes.md): descarte temporal documentado de SwarmClaw.
- [08 — Audio, vídeo y YouTube](08-audio-video-youtube.md): Concat preseleccionado para edición local y MCP.
- [09 — ERP, web e ITSM](09-erp-web-itsm.md): referencias Odoo y transición oficial ITIL Version 5.
- [10 — Auditoría de activos propios](10-auditoria-activos-propios.md): inventario de los 18 repositorios visibles, ramas de Cybertron, ARTEX y Rerun.

No se subieron imágenes, escenas raster, archivos geoespaciales voluminosos ni binarios. Los recursos externos permanecen como referencias; los estados `preseleccionado`, `validado` y `aprobado` no equivalen a despliegue ni certificación.


## Corte del radar — 2026-12-03

- [04 — Ciberseguridad defensiva](04-ciberseguridad-defensiva.md): guía conjunta oficial CISA/NSA/ASD/NCSC sobre adopción segura de agentes, PDF gratuito.
- [05 — Satélites y geoespacial](05-satelites-y-geoespacial.md): endpoint STAC oficial sigue vigente; no se obtuvieron IDs nuevos de escenas Sentinel-1 sobre Cauca/Valle en este corte.
- [08 — Audio, vídeo y YouTube](08-audio-video-youtube.md): CutVoke preseleccionado como alternativa MIT local/MCP a Concat; preview v0.3.6 con limitaciones declaradas.
- [10 — Auditoría de activos propios](10-auditoria-activos-propios.md): revalidación de commits de Cybertron, ARTEX5, ARTEX-Pro, Rerun y análisis del pack open-higgsfield-skills.
