# Auditoría documental de activos propios — 2026-12-02

Alcance: inventario de los 18 repositorios visibles de V1ctor9, ramas de investigación Cybertron, variantes ARTEX y fork Rerun. Revisión de metadatos Git, archivos Compose, licencias y archivos de código prioritarios. No se ejecutó software, no se escanearon redes, no se modificaron estos repositorios y no se validaron despliegues.

## 1. Inventario de actividad

| Repositorio | Último commit visible (UTC) | SHA corto | Observación |
|---|---:|---|---|
| [Cybertron](https://github.com/V1ctor9/Cybertron) | 2023-10-22 | 4eb6156 | main sigue siendo ejercicios Java; estrategia en ramas research |
| [ARTEX](https://github.com/V1ctor9/ARTEX) | 2026-10-08 | 5c0dbd4 | backup de código; Compose conserva imagen latest |
| [ARTEX2](https://github.com/V1ctor9/ARTEX2) | 2026-10-11 | 918ad55 | traducción/fork; procedencia y compatibilidad de licencias pendientes |
| [ARTEX3](https://github.com/V1ctor9/ARTEX3) | 2026-11-20 | 026213f | sin cambio posterior observado |
| [ARTEX4](https://github.com/V1ctor9/ARTEX4) | 2026-11-14 | 6997a46 | Compose expone 8787 en todas las interfaces y usa latest |
| [ARTEX-Pro](https://github.com/V1ctor9/ARTEX-Pro) | 2026-11-17 | 9a0785a | sin cambio posterior observado |
| [ARTEX5](https://github.com/V1ctor9/ARTEX5) | 2026-11-20 | 224f4f8 | revisión de hardening; no se ejecutaron pruebas |
| [artex-global](https://github.com/V1ctor9/artex-global) | 2026-11-19 | 06b36d7 | Compose localhost y setup token |
| [rerun](https://github.com/V1ctor9/rerun/tree/dev) | 2026-11-20 | 6b27c89 | fork dev |
| [ECC](https://github.com/V1ctor9/ECC) | 2026-11-20 | 4adeee6 | fork de herramienta de desarrollo; sin cambio nuevo |
| [open-higgsfield-skills](https://github.com/V1ctor9/open-higgsfield-skills) | 2026-10-30 | 5a1a2d4 | exportación H.264 documentada |
| [fchat](https://github.com/V1ctor9/fchat) | 2026-11-23 | d9f3c2d | release 1.1.0 |
| [jan-gtpmiPC](https://github.com/V1ctor9/jan-gtpmiPC) | 2026-11-18 | 49a84bd | notificaciones de runs |
| [open-notebook](https://github.com/V1ctor9/open-notebook) | 2026-11-18 | 0c1e7ab | correcciones i18n |
| [browser-use](https://github.com/V1ctor9/browser-use) | 2026-11-22 | 753d629 | release 1.0.8 |
| [buzz](https://github.com/V1ctor9/buzz) | 2026-11-20 | ac3d9da | speaker identification/plugins |
| [MoneyPrinterTurbo](https://github.com/V1ctor9/MoneyPrinterTurbo) | 2026-11-23 | 3482168 | release 1.3.11 |
| [desktop-tutorial](https://github.com/V1ctor9/desktop-tutorial) | 2023-09-15 | 22b38d3 | tutorial inicial, no se observó relación operativa con Cybertron |

## 2. Ramas estratégicas Cybertron

- main: último commit 2023-10-22; no evidencia de producto desplegado.
- research/catalogo-open-source: último commit previo a este corte 2026-11-21; este documento y los archivos enlazados se actualizan en la rama autorizada.
- research/cybersecurity-defensive-ai: último commit 2026-11-19, plan de integración defensiva de ARTEX.
- research/cybertron-aegis: último commit 2026-11-19, roadmap MVP y validación.
- **Cybertron AI Manager y AEGIS:** la evidencia disponible sigue siendo diseño/roadmap, no productos operativos desplegados.

## 3. ARTEX — revisión por variante

| Variante | Compose/imagen y exposición verificada | Decisión documental |
|---|---|---|
| ARTEX | 8787:8787 en todas las interfaces; referencia autumn27/artex:latest. El upstream original Autumn-27/ARTEX no estaba accesible en la comprobación previa; la procedencia de esa imagen/tag no está demostrada. | No instalar ni desplegar |
| ARTEX2 | traducción del original; third_party/norma declara Apache-2.0, pero esa licencia parcial no resuelve la licencia/procedencia del conjunto ni las obligaciones de atribución. | Pendiente de revisión legal/procedencia |
| ARTEX3 | último commit 20-11; no se repitió revisión completa de despliegue en este corte. | Mantener en laboratorio; no aprobado |
| ARTEX4 | 8787:8787 en todas las interfaces; imagen ruoji6/artex:latest. | No exponer; no usar latest |
| ARTEX-Pro | último commit 17-11; sin nueva evidencia de pruebas o controles en este corte. | Pendiente |
| ARTEX5 | Compose liga 8787 a 127.0.0.1, construye localmente, activa no-new-privileges; el contenedor arranca como UID 0 para preparar volúmenes y el entrypoint debe bajar privilegios a UID 10001. | Mejor baseline documental, aún no aprobado |
| artex-global | 8787 en 127.0.0.1; ghcr.io/jiwoochris/artex-global:latest; token de setup/admin configurable. | Mejor confinamiento Compose observado; sigue siendo pentesting ofensivo |

Todas las variantes requieren autorización escrita, alcance definido, exclusión de objetivos no autorizados y laboratorio aislado. No tratar ninguna como producto defensivo autónomo.

## 4. ARTEX5 — hallazgos estáticos revalidados

- **TOCTOU en ingestión:** agent/scan_ingest_tool.go resuelve root/path con EvalSymlinks y luego abre la ruta resuelta con os.Open. El archivo o symlink puede cambiar entre resolución y apertura; patrón de carrera pendiente de corrección/validación. No se ha demostrado explotación.
- **Allow-list fail-open por diseño:** db/asset_intercept_match.go documenta que si no hay reglas allow activas, el gate es inerte y permite todos los activos. No es un bypass cuando existen reglas; sí es un riesgo operativo si se inicia una tarea sin allow-list explícita.
- **Importación:** el importer inspeccionado declara nmap-xml, nuclei-jsonl, httpx-jsonl y ffuf-json. No se encontró formato BBOT en ese archivo; la preocupación anterior sobre BBOT no queda demostrada por este importer y requiere localizar otros caminos de ingestión.
- **Workflow release:** el trigger actual es workflow_dispatch. El job release conserva permisos contents:write y crea una GitHub Release, por lo que una ejecución manual puede publicar binarios. El job docker exige github.event_name == 'push' y no se ejecuta con workflow_dispatch. No considerar el workflow completamente inerte.
- **Bot externo:** bot.yml concede issues:write y pull-requests:write. Si DEEPSEEK_API_KEY está configurada, bot.sh envía contenido de incidencias/PR a https://api.deepseek.com/chat/completions; el cuerpo de usuario se limita a 8.000 caracteres. Es una transferencia a tercero que debe aprobarse y documentarse.
- **Pruebas:** no ejecutadas en este entorno. El commit no aporta evidencia de que el conjunto de tests haya pasado.

Fuentes de código: [scan_ingest_tool.go](https://github.com/V1ctor9/ARTEX5/blob/main/agent/scan_ingest_tool.go), [asset_intercept_match.go](https://github.com/V1ctor9/ARTEX5/blob/main/db/asset_intercept_match.go), [release.yml](https://github.com/V1ctor9/ARTEX5/blob/main/.github/workflows/release.yml), [bot.yml](https://github.com/V1ctor9/ARTEX5/blob/main/.github/workflows/bot.yml), [bot.sh](https://github.com/V1ctor9/ARTEX5/blob/main/.github/scripts/bot.sh).

## 5. Rerun — divergencia y licencia

- Fork propio dev: commit 6b27c8924e6e del 20-11-2026.
- Upstream rerun-build/rerun dev: commit 96ee3072d802 del 02-12-2026.
- Comparación GitHub consultada: upstream está **554 commits por delante**, fork 0 por delante. No se sincronizó ni se integraron cambios.
- Compose del fork sigue publicando host 3000 y 3001 sin bind explícito a localhost. El engine exige RERUN_API_KEY, pero la publicación en todas las interfaces sigue ampliando la superficie.
- Supabase se ejecuta fuera del Compose (servicio gestionado o autoalojado).
- LICENSE raíz: AGPL-3.0. La ruta apps/ui/ee/LICENSE declara licencia comercial para archivos dentro de directorios ee o (ee): producción o servicio requiere acuerdo comercial válido por despliegue. No asumir que todo el repositorio es AGPL.
- Recomendación: no hacer merge masivo; revisar autenticación, Vault, MCP, permisos, migraciones y cambios de datos por grupos pequeños.

Fuentes: [comparación dev](https://github.com/V1ctor9/rerun/compare/dev...rerun-build:dev), [Compose](https://github.com/V1ctor9/rerun/blob/dev/docker-compose.yml), [licencia comercial EE](https://github.com/V1ctor9/rerun/blob/dev/apps/ui/ee/LICENSE).

## 6. Cierre de auditoría

- Revisión estática/documental; no se ejecutó software descargado, no se instaló, no se escanearon redes ni objetivos externos.
- No se ha demostrado ausencia de malware.
- No se verificaron todos los CVE/OSV, SBOM, firmas, artefactos y checks de CI de los 18 repositorios.
- No se modificaron repositorios fuera del catálogo documental. Este archivo se conserva únicamente en la rama autorizada research/catalogo-open-source.
- Próxima prioridad humana: ARTEX5 (apertura confinada y allow-list obligatoria), ARTEX/ARTEX4 (bind localhost y tags inmutables), Rerun (revisión de 554 commits y licencia EE), y decidir si los bots de repositorios pueden enviar texto a proveedores externos.

## Revalidación MCP de Browser Use — 2026-12-02

- Fork propio [V1ctor9/browser-use](https://github.com/V1ctor9/browser-use): pyproject.toml y server.json declaran versión 1.0.8; último commit inventariado 22-11-2026.
- Upstream [browser-use/browser-use](https://github.com/browser-use/browser-use): server.json declara versión 1.0.11; el fork no está al día con esa versión.
- Ambos server.json publican el paquete PyPI browser-use con runtimeHint uvx, argumento --cli-mcp y transporte stdio. El módulo cli_mcp.py importa mcp.server.stdio; la guía del servidor declara que el código ejecutado puede leer el entorno del proceso y los archivos accesibles.
- OX Security incluye browser-use/browser-use en su sección de componentes de transporte/raíz sin parche arquitectónico, pero no asigna CVE específico a Browser Use. Esto es una alerta de configuración/arquitectura, no prueba de explotación del fork propio.
- Recomendación: no cargar MCP configs de terceros ni permitir que un agente escriba libremente command/args; fijar versión/hash y limitar el proceso. Revisar la diferencia de versión con upstream antes de cualquier actualización. No se cambió el fork.
