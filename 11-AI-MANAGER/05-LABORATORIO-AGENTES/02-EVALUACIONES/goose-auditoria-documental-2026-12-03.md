# Evaluación documental — Goose

- Fecha: 2026-12-03
- Estado: **CANDIDATO PARA PRUEBA AISLADA EN VM/CONTENEDOR; NO APROBADO PARA EJECUTAR DIRECTAMENTE CON LOS PERMISOS DEL USUARIO**
- Tipo de revisión: upstream, licencia, política de seguridad, documentación de permisos, metadatos de release y issues públicos.
- No se instaló, compiló ni ejecutó Goose. No se descargaron ni analizaron binarios.
- Upstream oficial: https://github.com/aaif-goose/goose
- Rama por defecto: `main`
- Último release oficial observado: `v1.61.1` (2026-11-26), commit `66a0e6c`.
- `Cargo.toml` de la rama main consultada declara `1.61.0`; verificar la versión/tag exactos antes de compilar.

## 1. Identidad y mantenimiento

- Goose es un agente de escritorio y CLI, miembro de Agentic AI Foundation (AAIF) bajo Linux Foundation.
- El mismo repositorio contiene oi-kit, componentes Rust reutilizables para construir agentes; oi-kit se declara en alpha.
- Soporta Windows, macOS y Linux; CLI, escritorio y ACP.
- README declara integración con más de 85 proveedores y MCP.
- Release v1.61.1 publicado el 2026-11-26. Entre sus correcciones recientes incluye eliminar el estado de aprobación de herramientas importado para evitar ejecución automática de herramientas al cargar sesiones.
- La página de attestations muestra attestations de procedencia SLSA para artefactos publicados. Cybertron no verificó ninguna attestation ni descargó artefactos.
- Fuentes:
  - https://github.com/aaif-goose/goose
  - https://github.com/aaif-goose/goose/releases/tag/v1.61.1
  - https://github.com/aaif-goose/goose/attestations

## 2. Licencia

- Apache License 2.0 para el workspace Rust y el repositorio.
- Verificar licencias independientes de extensiones MCP, herramientas externas, modelos, proveedores y paquetes instalados.
- Fuente: https://github.com/aaif-goose/goose/blob/main/LICENSE

## 3. Advertencia oficial de seguridad

El propio SECURITY.md advierte que Goose es un agente de desarrollo con capacidad para ejecutar código y actuar en el equipo local. Identifica riesgo de prompt injection desde Internet o fuentes no confiables y recomienda:
- Ejecutar en una VM o contenedor dedicado con privilegios limitados.
- Revisar código y pruebas generados.
- No entregar información sensible/confidencial.
- Exigir confirmación humana para acciones importantes.
- Dividir tareas complejas en operaciones pequeñas y aisladas.
- Conectar solo extensiones MCP previamente revisadas.

El documento también reconoce que Goose puede seguir instrucciones maliciosas incrustadas en contenido aunque contradigan la tarea del usuario.
Fuente: https://github.com/aaif-goose/goose/blob/main/SECURITY.md

## 4. Modos de permiso: riesgo crítico de configuración

La documentación oficial define tres modos:
- **Auto**: permite todas las herramientas sin pedir confirmación. La documentación lo identifica como modo predeterminado.
- **Approve**: solicita aprobación humana para herramientas y extensiones.
- **Smart Approve**: usa evaluación de riesgo para aprobar automáticamente acciones consideradas de bajo riesgo y solicitar revisión de otras.

La guía de permisos aclara que la clasificación lectura/escritura es una aproximación y puede depender de la interpretación del proveedor LLM. No es una frontera de seguridad equivalente a permisos del sistema operativo.

La guía de proveedores CLI también documenta que el modo Auto puede usar `--yolo` y omitir aprobaciones y restricciones de sandbox. Smart Approve puede depender del sandbox del proveedor subyacente; no asumir que todos los proveedores lo implementan igual.

**Configuración mínima para cualquier futura prueba:** `GOOSE_MODE=approve` o el modo Manual Approval desde Settings; desactivar Auto/YOLO; deshabilitar extensiones que no se usen; pedir aprobación para shell, escritura, borrado, instalación y cambios de configuración. Esto reduce riesgo, pero no sustituye VM/contendor.

Fuentes:
- https://github.com/aaif-goose/goose/blob/main/documentation/docs/guides/managing-tools/goose-permissions.md
- https://github.com/aaif-goose/goose/blob/main/documentation/docs/guides/managing-tools/tool-permissions.md
- https://github.com/aaif-goose/goose/blob/main/documentation/docs/guides/cli-providers.md

## 5. Aislamiento y alcance de archivos

- SECURITY.md recomienda expresamente VM/contenedor como mitigación.
- Issue #9118 trató la falta de una lista de denegación de lectura a nivel de sistema operativo para rutas sensibles. La conversación describe que el sandbox existente no ofrecía una lista configurable de exclusión de lectura; la persona que abrió el issue lo retiró después de probar otra solución. El cierre no demuestra que la funcionalidad se haya incorporado al producto.
- Issue #7808 sobre bloqueo de herramientas a nivel de receta se cerró como `not_planned`; su descripción señala que los permisos de herramientas se compartían globalmente y no permitían una denegación granular por receta.
- No asumir aislamiento por carpeta ni límites por tarea solo porque se use una carpeta de proyecto.
- Fuentes:
  - https://github.com/aaif-goose/goose/issues/9118
  - https://github.com/aaif-goose/goose/issues/7808

## 6. Extensiones, MCP y cadena de suministro

- Goose puede conectar herramientas por MCP y extensiones; el propio SECURITY.md pide revisar las extensiones antes de conectarlas.
- La configuración puede añadir herramientas con acceso a archivos, shell, servicios externos y datos. Habilitar únicamente las imprescindibles.
- El repositorio tiene un SECURITY.md y un canal para reportar vulnerabilidades en la pestaña Security de GitHub.
- El workspace usa Rust y una lista amplia de dependencias; no se hizo auditoría de Cargo.lock, crates transitivos, scripts de instalación, workflows, binarios ni extensiones.
- Hay una referencia a un cambio de seguridad en v1.61.1 que elimina la carga de estados de aprobación importados para evitar ejecución automática al reabrir sesiones; revisar ese cambio al seleccionar una versión.

## 7. Compatibilidad con el equipo Cybertron

- La aplicación tiene versiones para Windows; no se probó el instalador en Windows 10.
- Goose también puede cargar modelos locales, pero no se recomienda comenzar por modelos locales en el portátil de 11 GB RAM y gráficos Intel integrados.
- Para la primera evaluación se debe usar un proveedor remoto con cuota controlada, un solo agente, una VM/contendor liviano y un workspace sintético.
- No se midió RAM, CPU, consumo de disco, tiempos de arranque ni rendimiento.

## 8. Matriz de decisión

| Criterio | Resultado documental |
|---|---|
| Upstream oficial | Favorable |
| Mantenimiento | Activo; release v1.61.1 |
| Licencia | Apache-2.0 |
| Política de seguridad | Existe y advierte expresamente sobre prompt injection |
| Modo de aprobación | Manual, Smart y Auto; Auto es el predeterminado |
| Ejecución en host | Alto impacto potencial; requiere aislamiento externo |
| Límites por tarea/carpeta | No acreditados como frontera de sistema operativo |
| MCP/extensiones | Potentes; deben revisarse individualmente |
| Provenance de releases | Hay attestations SLSA publicadas; no verificadas por Cybertron |
| Consumo en portátil Cybertron | Sin medir |
| Integración GitHub | No autorizada ni probada |

## 9. Decisión y condiciones para reconsiderarlo

**Estado: CANDIDATO PARA PRUEBA AISLADA EN VM/CONTENEDOR. No ejecutar directamente en el host Windows con acceso a repositorios de Cybertron.**

Condiciones:
1. Instalar una versión oficial exacta y verificar firma, hash y attestation de procedencia.
2. Ejecutar en VM/contendor desechable con privilegios mínimos y sin carpetas personales montadas.
3. Seleccionar Manual Approval / `GOOSE_MODE=approve`; confirmar que Auto/YOLO está desactivado en cada sesión.
4. Deshabilitar todas las extensiones y MCP salvo una herramienta de prueba revisada.
5. Usar un workspace sintético y probar lectura/escritura/borrado, prompt injection desde un README de prueba y acceso a rutas fuera del workspace.
6. Verificar logs de acciones, comportamiento al importar/reabrir sesiones y recuperación tras error.
7. Medir recursos con un solo agente.
8. Solo después, valorar una conexión de lectura a un repositorio público de demostración. Sin repositorios privados, ARTEX ni permisos de escritura.

## 10. Límites de esta evaluación

Revisión documental; no demuestra que Goose contenga malware ni que esté libre de él. No se ejecutaron pruebas dinámicas, SAST, SCA, pruebas de penetración ni análisis de binarios. No se conectó Goose a GitHub ni a Cybertron.

## Fuentes primarias

- https://github.com/aaif-goose/goose
- https://github.com/aaif-goose/goose/blob/main/SECURITY.md
- https://github.com/aaif-goose/goose/blob/main/documentation/docs/guides/managing-tools/goose-permissions.md
- https://github.com/aaif-goose/goose/blob/main/documentation/docs/guides/managing-tools/tool-permissions.md
- https://github.com/aaif-goose/goose/issues/9118
- https://github.com/aaif-goose/goose/issues/7808
- https://github.com/aaif-goose/goose/releases/tag/v1.61.1
- https://github.com/aaif-goose/goose/attestations
