# Software abierto, agentes IA y seguridad

Corte de recuperación: 25-12-2026. Fuente del expediente: “Markdown pegado.md”, guardado en biblioteca el 05-12-2026. Revisión documental/lectura; sin cambios de código.

## 1. ARTEX: siete variantes propias auditadas

| Repositorio | Origen declarado | Commit observado en expediente | Observación |
|---|---|---|---|
| [V1ctor9/ARTEX](https://github.com/V1ctor9/ARTEX) | 3185263343/ARTEX; origen no verificable entonces | 5c0dbd4, 8 oct. | Copia histórica; changelog hasta 0.3.15 |
| [V1ctor9/ARTEX2](https://github.com/V1ctor9/ARTEX2) | logan-han/ARTEX, derivado de reckless-huang/ARTEX | 918ad55, 11 oct. | Traducción y third_party/norma |
| [V1ctor9/ARTEX3](https://github.com/V1ctor9/ARTEX3) | BaaRai/ARTEX | 026213f, 20 nov. | Cambios de tráfico, archivo y contexto |
| [V1ctor9/ARTEX4](https://github.com/V1ctor9/ARTEX4) | RuoJi6/ARTEX | 6997a46, 14 nov. | MCP, agenda, inteligencia y revisión de hallazgos |
| [V1ctor9/ARTEX5](https://github.com/V1ctor9/ARTEX5) | Lusitaniae/ARTEX | 224f4f8, 20 nov. | Lock de dependencias BBot y procedencia |
| [V1ctor9/ARTEX-Pro](https://github.com/V1ctor9/ARTEX-Pro) | wpsec/ARTEX-Pro | 9a0785a, 17 nov. | Copia declaraba 0.3.18; upstream había publicado 0.3.20 en diciembre |
| [V1ctor9/artex-global](https://github.com/V1ctor9/artex-global) | jiwoochris/artex-global | 06b36d7, 19 nov. | Traducciones y reglas Sigma, Suricata y MISP |

El expediente concluyó que no son siete líneas independientes y que las copias no están sincronizadas. En la comparación se indicó licencia AGPL-3.0.

### Upstreams candidatos
- [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX): continuación comunitaria, release v0.7.1 observada. Recomendado como base técnica por actividad y aislamiento por tarea, pero sin garantía de autorización segura por acción.
- [RuoJi6/ARTEX](https://github.com/RuoJi6/ARTEX): candidato más fuerte por procedencia declarada del mantenedor; release v0.3.35 observada.
- No se declaró un upstream oficial único porque el origen original Autumn-27/ARTEX no pudo verificarse.

### Riesgo prioritario
En las siete variantes se observó un patrón: controles RoE retirados o configurables, protecciones contra acciones destructivas/exfiltración que podían desactivarse y una compuerta de aprobación de objetivos dependiente de configuración de sesión.

No se calificó como vulnerabilidad confirmada en todos los casos; sí como riesgo operativo alto para pentesting autónomo. Recomendación: validar alcance autorizado antes de cada acción y en la ingestión de activos, fallar de forma segura si falta alcance y mantener protecciones esenciales fuera de reglas eliminables.

Enlaces:
- ARTEX3 guard: https://github.com/V1ctor9/ARTEX3/blob/main/guard/guard.go
- ARTEX3 SECURITY: https://github.com/V1ctor9/ARTEX3/blob/main/SECURITY.md
- BaaRai evaluación de alcance: https://github.com/BaaRai/ARTEX/blob/main/docs/managed-execution-scope-and-audit.md
- BaaRai sandbox: https://github.com/BaaRai/ARTEX/blob/main/docs/SANDBOX.md

Estado: documentado; selección del repositorio canónico pendiente. No se creó rama ni se modificó código.

## 2. Herramientas de agentes examinadas

### browser-use
- Repositorio: https://github.com/browser-use/browser-use
- Licencia declarada: MIT.
- Riesgo observado: REPL Python ejecuta con permisos del usuario y no está aislado; código generado podría leer archivos/valores sensibles y exponerlos.
- Recomendación: contenedor o cuenta aislada, con archivos, red y credenciales restringidos.
- Código revisado: https://github.com/browser-use/browser-use/blob/main/browser_use/repl/session.py

### ECC
- Repositorio: https://github.com/affaan-m/everything-claude-code
- Licencia declarada en el expediente: MIT.

### open-higgsfield-skills
- Repositorio: https://github.com/ai-boost/open-higgsfield-skills
- Licencia del repositorio: MIT, según el expediente.
- Riesgo: varias rutas no estaban validadas end-to-end y algunas licencias de pesos no estaban verificadas. LTX-2 usa licencia comunitaria no OSI.
- Avisos: https://github.com/ai-boost/open-higgsfield-skills/blob/main/THIRD_PARTY_LICENSES.md
- Limitaciones: https://github.com/ai-boost/open-higgsfield-skills/blob/main/README.md

## 3. Límites de la auditoría
No se encontraron PR abiertos en los repositorios consultados. No había ejecuciones recientes de Actions en los flujos consultados y los commits revisados no mostraban checks; esto no demuestra ausencia de problemas. GitHub no permitió consultar alertas Dependabot y code scanning, por lo que no se puede afirmar que no existan vulnerabilidades.

No se instaló ni ejecutó software. No se preparó código ni se modificaron repositorios.

## 4. Siguiente paso
Decidir entre BaaRai/ARTEX (madurez técnica observada) y RuoJi6/ARTEX (procedencia del mantenedor). Solo después preparar propuesta aislada, con revisión y autorización expresa.

## 5. LightAgent v1.0.0 — preselección documental (26-12-2026)

Repositorio tercero confirmado: https://github.com/wanxingai/LightAgent  
Release v1.0.0 (15-11-2026): https://github.com/wanxingai/LightAgent/releases  
Licencia declarada: Apache-2.0.

Framework Python modular con herramientas, MCP, memoria opcional, LightSwarm, LightFlow, LightDAG y runtime durable con políticas/aprobaciones. La documentación indica que no incluye sandbox de código integrado; los efectos externos requieren idempotencia y controles externos. Los extras (MCP, Mem0, tracing, storage, signing) agregan dependencias y algunos servicios.

Estado: PRESELECCIONADO para auditoría comparativa, no aprobado ni probado para Cybertron. Pendiente revisar dependencias, aislamiento, permisos por herramienta, persistencia, proveedores, privacidad y consumo en PC modesto. No instalar ni ejecutar sin autorización.


## OpenCode v2.7.0 — revisión documental (31-12-2026)

Repositorio tercero: https://github.com/anomalyco/opencode. Release v2.7.0 publicada 29-12-2026; changelog oficial: https://opencode.ai/changelog

- Web fetch se mueve a Code Mode y permanece bajo permiso webfetch.
- Se habilita execute en explore por defecto.
- Subagentes esperan sus trabajos de fondo antes de informar; persistent mantiene servidores activos.

Implicación: revisar permisos y aislamiento antes de cualquier actualización/uso en Cybertron. No se actualizó ni ejecutó OpenCode. Estado: documentado, evaluación local pendiente.


## Qwen Code v0.36.0 — revisión documental (01-01-2027)

Repositorio tercero verificado: https://github.com/QwenLM/qwen-code. Release oficial v0.36.0 publicada 01-01-2027: https://github.com/QwenLM/qwen-code/releases/tag/v0.36.0. Cambios: controles de esfuerzo de razonamiento en sesiones gestionadas; aprobación para comandos shell de solo lectura con opciones no reconocidas o lecturas fuera del workspace/directorios de producto; Shells/Monitors de fondo persistentes en Workers externos. Incluye controles de permisos y rutas. Estado: DOCUMENTADO; no se instaló ni ejecutó. Antes de adoptar, revisar permisos, sesiones gestionadas, ejecución de herramientas y costes del modelo/proveedor.
