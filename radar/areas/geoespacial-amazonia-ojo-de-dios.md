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

## 6. GEDI y comparación geométrica con ICESat-2 (25-12-2026)

- GEDI L2A V003: producto HDF5 a nivel de huella; huella promedio aproximada de 25 m; ocho haces y métricas derivadas de formas de onda, incluidas elevación del terreno, altura de copa y métricas relativas.
- GEDI L2B: métricas de cobertura y perfiles verticales de vegetación; también nivel de huella, no una malla continua.
- ICESat-2 ATL08: segmentos de aproximadamente 100 m a lo largo de trayectorias; la longitud/estructura varía con señal y producto.
- OpenTopography ofrece datos LiDAR alojados y DEM globales/regionales, pero el acceso de alta resolución está sujeto a límites de cuenta y reglas académicas. Para usuarios académicos internacionales puede requerirse solicitud de acceso.

Fuentes:
- NASA GEDI L2A V003: https://data.nasa.gov/dataset/gedi-l2a-elevation-and-height-metrics-data-global-footprint-level-v003
- GEDI catálogo y acceso: https://gedi.umd.edu/data/download/
- GEDI productos: https://gedi.umd.edu/data/products/
- NSIDC ATL08: https://nsidc.org/openaltimetry/about
- OpenTopography: https://opentopography.org/start
- Política de acceso: https://opentopography.org/about/subscriptions

**Regla de interpretación:** GEDI/ATL08 son observaciones orbitales discontinuas, no una nube LiDAR aerotransportada. Comprobar intersección real de huellas/trayectorias, fechas, calidad, vacíos y resolución en el polígono. Una huella no confirma una estructura arqueológica ni permite cartografiarla sin validación experta. No publicar coordenadas sensibles.

**Estado:** productos y geometría DOCUMENTADOS; cobertura real de La Lindosa/Cerro Azul PENDIENTE.


## 7. Actualización documental — ICANH y GEDI L2A V003 (26-12-2026)

- Geovisor ICANH: https://www.icanh.gov.co/sobre-nosotros/subdireccion-de-gestion-del-patrimonio/proyectos/geovisor-icanh. Incluye sitios registrados, áreas arqueológicas protegidas, parques, proyectos preventivos, investigaciones y hallazgos.
- Tutorial oficial (09-02-2026): https://www.icanh.gov.co/prensa/actualidad-icanh/icanh-invita-a-consultar-el-tutorial-del-geovisor-para-la-gestion-del-patrimonio-arqueologico-de-colombia. Describe capas, simbología, consultas, mediciones, descarga y dashboard.
- GEDI L2A V003, NASA Open Data: https://data.nasa.gov/dataset/gedi-l2a-elevation-and-height-metrics-data-global-footprint-level-v003. Metadatos actualizados 22-12-2026; huella promedio ~25 m; producto orbital HDF5 con elevación del terreno y métricas de vegetación. No equivale a cobertura LiDAR aerotransportada continua.
- ICESat-2 ATL08 V7: https://icesat-2.gsfc.nasa.gov/science/data-products. Observaciones a lo largo de trayectorias y segmentos variables, no una malla continua.
- Sentinel-1 Copernicus: https://dataspace.copernicus.eu/data-collections/copernicus-sentinel-missions/sentinel-1. SAR C-band apto para observación con nubosidad.

Estado: fuentes y productos DOCUMENTADOS. No se consultó cobertura real de La Lindosa/Cerro Azul, no se descargaron datos y no se ejecutó análisis geoespacial. Sin anomalías propias nuevas. Mantener como siguiente paso la matriz de cobertura por polígonos generales no sensibles.


## Actualización documental — MDT San José del Guaviare y FIRMS (28-12-2026)

### MDT 2 m San José del Guaviare
Metadato ICDE/IGAC: https://metadatos.icde.gov.co/geonetwork/srv/api/records/e00de3a5-ae3c-4c67-a2f1-2c6fdeabab8a
- Captura 05-01-2023; publicación 10-07-2023; 722,04 ha efectivas; grilla 2 m; sensor VEXCEL aerotransportado.
- Cubre la cabecera municipal completa y solo parcialmente el departamento. No se identifica como LiDAR en el metadato; no equivale a cobertura de La Lindosa/Cerro Azul.
- Estado: dato localizado y extensión registrada; no se descargó ni procesó. Área procesada: 0 ha; anomalías propias: 0.

### FIRMS MAP_KEY
- https://firms.modaps.eosdis.nasa.gov/api/map_key/
- La API/mapservices requieren clave gratuita solicitada por correo. Límite documentado 5.000 transacciones por ventana de 10 minutos; solicitudes mayores pueden consumir varias transacciones.
- Clave y saldo personal no verificables; no solicitada ni utilizada.

Siguiente paso: matriz de intersección entre MDT/DEM y polígonos generales no sensibles de La Lindosa/Cerro Azul; después comprobar huellas GEDI/ICESat-2. No afirmar cobertura hasta revisar geometrías.


## Actualización documental — 29-12-2026

- Servicio cartográfico oficial IGAC: https://mapas.igac.gov.co/server/rest/services/carto/carto2000sanjosedelguaviare95001000/MapServer. Describe cartografía básica escala 1:2.000, elaborada en 2023 mediante restitución fotogramétrica de fotografías aéreas de 2023, cobertura aproximada 722,04 ha. No identificar como LiDAR. Corresponde a la cabecera municipal y no demuestra cobertura de La Lindosa/Cerro Azul.
- No se comprobaron intersecciones entre el servicio y polígonos generales de estudio. Dato localizado; cobertura de zonas arqueológicas pendiente; área procesada 0 ha; anomalías propias 0; candidatos contrastados 0.
- Continuidad: inventariar cobertura efectiva de MDT/DEM y huellas orbitales GEDI/ICESat-2 sobre polígonos no sensibles. No descargar ni procesar sin autorización. Proteger coordenadas.


## Actualización documental — ATL08 V7, GEDI y Geovisor ICANH (30-12-2026)

- NASA Earthdata Search presenta ATL08 V7 con 440.625 granules globales y registros desde 14-10-2018 hasta el presente: https://search.earthdata.nasa.gov/search?as%5Binstrument%5D%5B0%5D=ATLAS&fi=ATLAS. Ese total global no demuestra que existan trayectorias sobre La Lindosa o Cerro Azul.
- NASA ICESat-2 describe ATL08 como producto de elevación de terreno/vegetación a lo largo de trayectorias: https://icesat-2.gsfc.nasa.gov/science/data-products. No es LiDAR aerotransportado ni cobertura continua.
- GEDI Mission Team indica huellas de unos 25 m, aproximadamente 60 m entre huellas a lo largo de trayectoria y 600 m entre haces; L1/L2 son huellas discretas y L3/L4 productos gridded derivados. La tabla de disponibilidad de la página, actualizada 28-10-2026, indica productos L1B/L2A V003 públicos hasta MW343 (09-07-2025) y entregas posteriores hasta MW375 (18-02-2026) todavía no públicas en esa tabla: https://gedi.umd.edu/data/products/.
- ICANH publicó el 09-02-2026 un tutorial del Geovisor con capas de sitios, áreas arqueológicas protegidas, parques, investigaciones y arqueología preventiva: https://www.icanh.gov.co/prensa/actualidad-icanh/icanh-invita-a-consultar-el-tutorial-del-geovisor-para-la-gestion-del-patrimonio-arqueologico-de-colombia. La disponibilidad del visor no equivale a una intersección espacial ya comprobada.
- Estado por zona: MDT San José del Guaviare localizado; intersección con polígonos generales de La Lindosa/Cerro Azul no comprobada; cobertura ATL08/GEDI en esas áreas no consultada; área Cybertron procesada 0 ha; anomalías propias 0; candidatos contrastados 0; falsos positivos descartados 0.
- Siguiente paso: consulta de huellas/granules por polígonos generales no sensibles, con registro de fechas, calidad, separación y vacíos. No descargar grandes volúmenes ni ejecutar análisis sin autorización específica.


## Actualización — ICANH y estado de cobertura (31-12-2026)

- Página oficial del Geovisor ICANH confirma capas de sitios registrados, áreas arqueológicas protegidas, parques, investigaciones y arqueología preventiva: https://www.icanh.gov.co/sobre-nosotros/subdireccion-de-gestion-del-patrimonio/proyectos/geovisor-icanh
- Tutorial oficial publicado 09-02-2026: https://www.icanh.gov.co/prensa/actualidad-icanh/icanh-invita-a-consultar-el-tutorial-del-geovisor-para-la-gestion-del-patrimonio-arqueologico-de-colombia
- NASA define ATL08 como elevación de terreno/vegetación a lo largo de trayectorias: https://icesat-2.gsfc.nasa.gov/science/data-products. No equivale a LiDAR aerotransportado continuo.
- No se comprobó intersección de trayectorias GEDI/ATL08 con La Lindosa/Cerro Azul. Área procesada 0 ha; anomalías propias 0; candidatos contrastados 0; falsos positivos descartados 0.
- Siguiente paso: comprobar cobertura por polígonos generales no sensibles, registrar granules/huellas y vacíos. No descargar grandes volúmenes ni ejecutar procesamiento sin autorización.
