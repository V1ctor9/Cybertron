# Atlas — línea base documental inicial

**Fecha de consulta:** 2026-12-09  
**Tipo de trabajo:** revisión de fuentes y metadatos públicos; no se descargaron ni procesaron datasets raster ni series brutas.  
**Estado general:** preseleccionado / documentado según cada ficha.

## A-001 — Geovisores y datos FNCER de UPME
- Categoría: fuentes oficiales / solar, biomasa y geotermia.
- Fuente primaria: https://sig.upme.gov.co/portal/apps/experiencebuilder/experience/?id=4f113f1bbf0f424b80d0a6f87b835d15&page=FNCER---UPME
- Evidencia: la ficha del inventario enumera capas y geoservicios de biomasa, radiación solar y potencial geotérmico.
- Contraste: portal de geovisores UPME, https://www.upme.gov.co/simec/geovisores/
- Resumen: punto de entrada para localizar capas oficiales y metadatos.
- Confianza: alta en la existencia del catálogo; no evaluada la exactitud de cada capa.
- Limitaciones: no se inspeccionaron servicios WFS ni se validaron valores geográficos.
- Clasificación: hecho documentado.
- Estado: documentado.

## A-002 — Potencial geotérmico nacional
- Categoría: geotermia.
- Fuente primaria: SGC, https://www2.sgc.gov.co/Noticias/Paginas/Lo-que-debe-saber-sobre-la-energia-geotermica-en-Colombia-y-el-volcan-Azufral.aspx
- Fecha del documento: consultar fecha editorial en la fuente; fecha de consulta 2026-12-09.
- Evidencia: SGC comunica estimación de aproximadamente 1.170 MWe en 21 áreas y estudios en siete.
- Resumen: existe una base geocientífica nacional para investigar geotermia.
- Confianza: alta en que el SGC publicó esa estimación; no equivale a reserva ni proyecto viable.
- Limitaciones: recurso inferido/estimado; requiere estudios específicos, perforación exploratoria autorizada y evaluación económica para demostrar proyectos.
- Clasificación: hecho documentado (publicación de la estimación).
- Estado: documentado.

## A-003 — Biomasa residual y PIBE Pacífico
- Categoría: bioenergía.
- Fuente primaria: UPME, https://www.upme.gov.co/simec/oferta-y-demanda/atlas-del-potencial-energetico-de-la-biomasa-residual-en-colombia/
- Fuente complementaria: https://www.upme.gov.co/simec/planeacion-energetica/pibe-pacifico/
- Evidencia: la UPME publica atlas de caracterización de residuos agrícolas, pecuarios y urbanos y un plan indicativo regional del Pacífico.
- Resumen: hay fuentes oficiales para analizar bioenergía residual, con foco inicial en Valle y Cauca.
- Confianza: alta en la existencia de estudios oficiales; potencial sostenible disponible pendiente de cuantificación local.
- Limitaciones: evitar contar residuos ya utilizados, costos logísticos y externalidades.
- Clasificación: hecho documentado.
- Estado: documentado.

## A-004 — Evaluación de energía marina colombiana
- Categoría: energía oceánica.
- Fuente académica: https://doi.org/10.1016/j.rser.2015.09.057
- Fuente técnica complementaria: https://tethys-engineering.pnnl.gov/publications/resource-assessment-technology-development-public-policies-deploying-large-scale
- Evidencia: existen publicaciones de evaluación de olas, mareas, corrientes, gradientes térmicos y salinos.
- Resumen: base bibliográfica para organizar estudios por litoral y tecnología.
- Confianza: alta en la existencia de la literatura; cifras de potencial deben verificarse en el artículo y contrastarse con mediciones actuales.
- Limitaciones: la literatura advierte limitaciones por falta de series instrumentales marinas prolongadas.
- Clasificación: interpretación académica / evaluación de recurso.
- Estado: preseleccionado.

## A-005 — Recurso solar y eólico
- Categoría: solar y eólica terrestre.
- Fuentes: IDEAM Atlas https://atlas.ideam.gov.co/ ; UPME geovisores https://www.upme.gov.co/simec/geovisores/
- Evidencia: los portales oficiales ofrecen información geográfica y climatológica para iniciar análisis.
- Resumen: punto de partida para estudiar plantas solares en el interior y corredores eólicos terrestres.
- Confianza: alta en la disponibilidad de los portales; ninguna zona ha sido seleccionada ni validada.
- Limitaciones: deben verificarse periodo, resolución, calidad, nubosidad, altura de medición, topografía y conexión.
- Clasificación: hecho documentado (existencia de fuentes).
- Estado: documentado.

## Próximas tareas de investigación
1. Capturar metadatos y licencias de cada capa UPME/IDEAM antes de procesarla.
2. Extraer cifras departamentales de Valle del Cauca y Cauca desde las fuentes originales.
3. Comparar recurso solar y eólico con series temporales, no solo mapas promedio.
4. Identificar estudios marinos con mediciones recientes y metadatos accesibles.
5. Revisar costos, madurez y restricciones de almacenamiento estacionario.
6. Construir una matriz de comparación sin declarar ganadores antes de disponer de criterios y datos comparables.

**Nota de integridad:** esta línea base documenta la existencia y contenido general de fuentes públicas. No afirma que se hayan descargado, procesado o validado datos geoespaciales ni que se hayan identificado emplazamientos aptos.
