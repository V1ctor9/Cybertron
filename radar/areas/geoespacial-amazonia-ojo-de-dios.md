# Geoespacial, Amazonía y Ojo de Dios

Corte: 25-12-2026. Prioridad: Colombia; Guaviare, La Lindosa y Cerro Azul. Estado: capacidad de procesamiento documentada; cobertura real del área aún no comprobada.

## 1. ICESat-2 ATL08 V7 y NASA Earthdata Harmony
NSIDC documenta que ATL08 está habilitado para recorte por caja geográfica, polígono mediante Shapefile o GeoJSON, tiempo y selección de variables.

Fuentes:
- NSIDC, servicios ICESat-2: https://nsidc.org/data/user-resources/help-center/what-subsetting-and-reformatting-services-are-available-icesat-2-data
- Aviso NSIDC del 03-12-2026: https://nsidc.org/data/user-resources/data-announcements/user-notice-variable-subsetting-now-available-select-atlasicesat-2-data-sets
- NASA Earthdata Harmony: https://www.earthdata.nasa.gov/learn/articles/harmony-in-the-cloud
- Guía API Harmony: https://nsidc.org/data/user-resources/help-center/harmony-api-quickstart-guide-customizing-nasa-nsidc-daac-data-earthdata-cloud

Esto permite solicitar subconjuntos espaciales/temporales y variables específicas sin pedir el producto completo. Algunas operaciones requieren cuenta Earthdata.

ATL08 no es un levantamiento LiDAR aerotransportado continuo. ICESat-2 proporciona mediciones orbitales a lo largo de trayectorias; la cobertura es discontinua y debe comprobarse sobre el polígono.

Estado: DOCUMENTADO. No se ha ejecutado consulta sobre La Lindosa/Cerro Azul ni descargado datos.

## 2. Propuesta de comprobación
1. Delimitar polígono general que no exponga coordenadas arqueológicas sensibles.
2. Definir rango temporal.
3. Consultar ATL08 V7 y guardar identificadores de granule, trayectorias, fechas y variables.
4. Crear matriz de cobertura con observaciones, separación espacial, vacíos y limitaciones.
5. Contrastar con GEDI, Sentinel-1/2 y DEM disponibles.
6. Diferenciar LiDAR orbital, LiDAR aerotransportado, SAR y modelos digitales de elevación.
7. No convertir anomalías en sitios arqueológicos confirmados sin investigación especializada.

## 3. Ojo de Dios: focos térmicos
NASA FIRMS:
- Portal: https://firms.modaps.eosdis.nasa.gov/
- API: https://firms.modaps.eosdis.nasa.gov/api/

El informe del 25-12-2026 indica que la API requiere MAP_KEY. No se solicitó clave ni se conectó servicio.

Estado: fuente documentada; integración BLOQUEADA por credencial y autorización.

## 4. Reglas de protección
Proyecto civil y ambiental, no militar. No usar datos para targeting, vigilancia intrusiva ni acceso restringido. Proteger coordenadas sensibles, patrimonio y territorios indígenas. Mantener trazabilidad y revisión humana. No inferir cobertura ni resultados sin consulta y análisis efectivos.

## 5. Pendientes
- Verificar cobertura ATL08 V7 en polígonos generales de La Lindosa y Cerro Azul.
- Comparar disponibilidad real de GEDI, Sentinel-1/2 y DEM.
- Documentar licencias, fechas, resolución y restricciones.
- Evaluar necesidad de Earthdata Login antes del acceso operativo.
- No descargar ni procesar grandes conjuntos sin autorización.