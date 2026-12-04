# Matriz de acceso a repositorios GitHub

Cuenta consultada: V1ctor9  
Fecha del inventario: 03-12-2026  
Fuente: listado de repositorios visibles para la cuenta GitHub conectada.  
Alcance: 18 repositorios. El inventario no significa que cada agente externo ya tenga acceso.

## Repositorios

| Repositorio | Visibilidad | Rama predeterminada | Acceso inicial | Escritura autorizada |
|---|---|---|---|---|
| V1ctor9/desktop-tutorial | Privado | main | Excluido de agentes externos hasta selección expresa | Ninguna |
| V1ctor9/Cybertron | Público | main | Lectura | Solo documentación autorizada en research/catalogo-open-source; no main |
| V1ctor9/ARTEX | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/ARTEX2 | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/ARTEX3 | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/ARTEX4 | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/ARTEX-Pro | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/ARTEX5 | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/artex-global | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/rerun | Público | dev | Lectura y auditoría | Ninguna |
| V1ctor9/ECC | Público | main | Lectura | Ninguna |
| V1ctor9/open-higgsfield-skills | Público | main | Lectura y auditoría | Ninguna |
| V1ctor9/fchat | Público | main | Lectura | Ninguna |
| V1ctor9/jan-gtpmiPC | Público | main | Lectura | Ninguna |
| V1ctor9/open-notebook | Público | main | Lectura | Ninguna |
| V1ctor9/browser-use | Público | main | Lectura | Ninguna |
| V1ctor9/buzz | Público | main | Lectura | Ninguna |
| V1ctor9/MoneyPrinterTurbo | Público | main | Lectura | Ninguna |

## Matriz por agente

| Agente | Repositorios públicos | desktop-tutorial privado | Escritura |
|---|---|---|---|
| ChatGPT / AI Manager | Lectura mediante conector, según permisos | Visible en inventario; no asumir acceso al contenido hasta comprobarlo | Solo alcance autorizado en Cybertron y rama indicada |
| Kimi Work | Tras conexión manual y selección de repositorios | No conceder inicialmente | No |
| Claude Desktop | Tras conexión manual y selección de repositorios | No conceder inicialmente | No |
| Codex | Solo repositorios o carpetas seleccionados | No conceder inicialmente | Rama de trabajo y autorización por tarea |
| Antigravity | Solo workspace local seleccionado | No conceder inicialmente | Rama de trabajo y autorización por tarea |
| CodeRabbit | Solo repositorios seleccionados al instalar GitHub App | No conceder inicialmente | Revisión/comentarios de PR según permisos; no auto-merge |
| Goose / AionUi / OpenWork | Ninguno inicialmente; primero laboratorio aislado | No | No |

## Interpretación y controles
- Los repositorios públicos pueden leerse desde la web sin permiso de escritura. La instalación de una GitHub App puede requerir selección explícita.
- Dar acceso a un repositorio privado puede exponer su contenido al proveedor externo.
- El inventario no determina si un repositorio es fork, mirror o upstream; auditar esa relación por separado.
- Cualquier permiso de escritura, administración, Actions, secretos o despliegue requiere una decisión separada y explícita.
- No conceder permisos globales si basta con seleccionar repositorios concretos.