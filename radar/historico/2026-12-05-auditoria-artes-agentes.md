# Informe de auditoría — ARTEX y herramientas de agentes IA

**Fecha del expediente:** 5 de diciembre de 2026  
**Fuente:** documento original de la biblioteca “Markdown pegado.md”.  
**Modo de trabajo:** lectura exclusivamente; sin cambios de código.

## Resultado de la revisión

Se revisaron siete variantes de ARTEX (ARTEX, ARTEX2–ARTEX5, ARTEX-Pro y artex-global), además de ECC, browser-use y open-higgsfield-skills. No se encontraron PR abiertos en esos repositorios. Los flujos de Actions consultados no tenían ejecuciones recientes y los commits principales de ARTEX3, ECC y browser-use no mostraban checks; por tanto, no había comprobaciones fallidas que depurar. GitHub tampoco permitió consultar las alertas de Dependabot y code scanning, así que no se puede afirmar que no hubiera vulnerabilidades reportadas.

## Incidencias y riesgos

- **Alta — ARTEX: controles de alcance y acciones peligrosas configurables.** El mismo patrón aparecía en las siete variantes: el código indicaba que se retiró el mecanismo de autorización RoE y que las reglas de bloqueo de acciones destructivas y exfiltración se podían desactivar o borrar. Además, la aprobación de objetivos dependía de que la compuerta estuviera activada para la sesión; apagada, no se aplicaba. La [política de seguridad de ARTEX3](https://github.com/V1ctor9/ARTEX3/blob/main/SECURITY.md) también documentaba que la ingestión confiaba en el veredicto de alcance de BBot y que, sin una lista permitida por tarea, podía aceptar activos sin volver a cotejarlos. No se clasificó como vulnerabilidad confirmada —la política describe parte del comportamiento como decisión deliberada—, pero sí como riesgo operativo alto para pentesting autónomo. Recomendación: comprobar el alcance autorizado en cada acción y en la ingestión, fallar de forma segura si falta y mantener protecciones esenciales fuera de reglas eliminables. [Código ARTEX3](https://github.com/V1ctor9/ARTEX3/blob/main/guard/guard.go).

- **Media — browser-use: el agente ejecuta Python con permisos del usuario.** Su código aclara que el REPL no está aislado: Python generado por el modelo puede leer archivos locales y valores sensibles y exponerlos mediante archivos o capturas. El filtrado del entorno del proceso hijo no impide que acceda al entorno del proceso padre. Para tareas con prompts o páginas no confiables, recomendación de contenedor o cuenta aislada, con archivos, red y credenciales restringidos. [Modelo de confianza documentado](https://github.com/browser-use/browser-use/blob/main/browser_use/repl/session.py).

- **Media — open-higgsfield-skills: licencia de modelos y validación incompleta.** El repositorio tiene licencia MIT e inventario de archivos de terceros, pero aclara que muchas rutas no se han ejecutado end-to-end y algunas licencias de pesos no están verificadas. LTX-2 usa una licencia comunitaria que no es OSI. Antes de uso comercial, verificar la licencia de cada modelo y validar las rutas usadas. [Avisos y procedencia](https://github.com/ai-boost/open-higgsfield-skills/blob/main/THIRD_PARTY_LICENSES.md) y [limitaciones declaradas](https://github.com/ai-boost/open-higgsfield-skills/blob/main/README.md).

Las licencias declaradas de ARTEX (AGPL-3.0), ECC (MIT) y browser-use (MIT) eran visibles en sus repositorios. ARTEX también fijaba versiones y SHA-256 para varias herramientas de su imagen Docker; esto mejora la verificación de esos binarios, pero no sustituye un análisis de vulnerabilidades de dependencias.

## Comparativa de las siete variantes

| Repositorio | Origen declarado | Último commit de la copia observado | Archivos en el árbol | Diferencia funcional |
|---|---|---|---:|---|
| [ARTEX](https://github.com/V1ctor9/ARTEX) | 3185263343/ARTEX; origen no verificable | 8 oct. · 5c0dbd4 | 600 | Copia histórica; changelog termina en 0.3.15 |
| [ARTEX2](https://github.com/V1ctor9/ARTEX2) | logan-han/ARTEX, derivado de reckless-huang/ARTEX | 11 oct. · 918ad55 | 811 | Traducción al inglés; incluye third_party/norma |
| [ARTEX3](https://github.com/V1ctor9/ARTEX3) | BaaRai/ARTEX | 20 nov. · 026213f | 983 | Copia anterior con cambios de tráfico, archivo y contexto |
| [ARTEX4](https://github.com/V1ctor9/ARTEX4) | RuoJi6/ARTEX | 14 nov. · 6997a46 | 800 | MCP server, agenda de tareas, inteligencia y revisión de hallazgos |
| [ARTEX5](https://github.com/V1ctor9/ARTEX5) | Lusitaniae/ARTEX, descrito como derivado endurecido de BaaRai | 20 nov. · 224f4f8 | 960 | Lock de dependencias BBot y verificación de procedencia |
| [ARTEX-Pro](https://github.com/V1ctor9/ARTEX-Pro) | wpsec/ARTEX-Pro | 17 nov. · 9a0785a | 728 | Copia declaraba 0.3.18 mientras wpsec publicó v0.3.20 en diciembre |
| [artex-global](https://github.com/V1ctor9/artex-global) | jiwoochris/artex-global | 19 nov. · 06b36d7 | 794 | Traducciones y reglas Sigma, Suricata y MISP |

Las fechas corresponden a commits, no al momento de creación de las copias de V1ctor9. Estas se crearon el 20 de noviembre. Las cifras de archivos corresponden al árbol Git de cada rama principal.

## Relaciones entre variantes

- **Línea BaaRai:** ARTEX3 es una copia anterior de BaaRai/ARTEX. ARTEX5 coincide exactamente con Lusitaniae/ARTEX, cuya descripción lo sitúa como derivación endurecida de BaaRai. Frente a BaaRai/ARTEX, ARTEX3 comparte 962 rutas: 504 idénticas y 458 distintas; BaaRai tenía 582 archivos adicionales.
- **Línea RuoJi:** ARTEX4 comparte las 800 rutas de su copia con RuoJi6/ARTEX: 654 archivos idénticos, 146 cambiados y 107 rutas adicionales en RuoJi.
- **Otras ediciones:** ARTEX-Pro comparte 582 archivos idénticos con wpsec/ARTEX-Pro, pero la copia tiene 128 rutas comunes modificadas y le faltan 125 presentes en wpsec. artex-global coincide archivo por archivo con su origen declarado.
- **Históricas:** ARTEX2 conserva traducción y dependencia vendorizada de Norma; ARTEX es copia de respaldo cuyo origen original no se pudo comprobar.

Las siete copias declaran AGPL-3.0. No son siete líneas independientes y no están sincronizadas.

## Upstream y posible repositorio canónico

No había evidencia suficiente para declarar un único upstream oficial. El repositorio original Autumn-27/ARTEX no fue accesible mediante aquella conexión. Se identificaron dos continuaciones:
- [BaaRai/ARTEX](https://github.com/BaaRai/ARTEX), continuación comunitaria, release v0.7.1 observada y commit principal del 5 de diciembre.
- [RuoJi6/ARTEX](https://github.com/RuoJi6/ARTEX), que se identifica como continuación del desarrollador original, release v0.3.35 observada el 4 de diciembre.

Por actividad y base técnica, el informe recomendó BaaRai/ARTEX como upstream técnico, sin considerarlo una garantía de autorización segura por acción. RuoJi6/ARTEX quedó como candidato más fuerte por procedencia del mantenedor. Entre las copias de V1ctor9, ARTEX5 fue considerado el punto de integración interno más lógico para cambios de seguridad, después de sincronizarlo con el upstream elegido.

## Diferencias y riesgos adicionales

- **Alcance:** la autorización independiente de cada acción seguía abierta en BaaRai; la compuerta de objetivos estaba desactivada por defecto en guard.go. Prioridad alta: exigir alcance autorizado en cada acción e ingestión, con fallo seguro.
- **Contención:** BaaRai documentaba workers por tarea, sin fallback silencioso a ejecución local cuando el sandbox es obligatorio, y salida de red restringida. Su propia evaluación decía que aún faltaban partes de autorización independiente de acciones.
- **Dependencias:** BaaRai usaba Go 1.26.11 y norma v0.4.11; RuoJi Go 1.26.10 y norma v0.4.3. ARTEX5 aportaba lock de BBot y verificación de procedencia. Son diferencias de mantenimiento, no vulnerabilidades confirmadas.
- **Checks y alertas:** no se encontraron PR abiertos ni checks fallidos devueltos para los commits consultados. La ausencia de checks devueltos no demuestra suites verdes. La conexión no permitió leer alertas Dependabot ni code scanning.

## Recomendación y estado

Usar BaaRai/ARTEX como upstream técnico y ARTEX5 como punto de integración interno solo después de sincronizarlo y conservar su endurecimiento de dependencias. Mantener RuoJi6/ARTEX como alternativa por procedencia. No dividir futuras correcciones entre ambas líneas sin decisión sobre cuál gobierna el proyecto.

**Estado:** auditoría documental; selección canónica pendiente. No se crearon ramas, no se modificaron archivos de código, no se ejecutó software y no se publicó ningún cambio de código.