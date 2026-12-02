# Satélites, SIG y análisis geoespacial

Base tecnológica candidata para Ojo de Dios y el Atlas Marino. Priorizar fuentes públicas oficiales y usos civiles legítimos.

## Código y bibliotecas
| Proyecto | Repositorio | Función |
|---|---|---|
| QGIS | https://github.com/qgis/QGIS | Sistema de información geográfica |
| GDAL | https://github.com/OSGeo/gdal | Lectura/procesamiento de datos raster y vector |
| GeoPandas | https://github.com/geopandas/geopandas | Análisis vectorial en Python |
| Rasterio | https://github.com/rasterio/rasterio | Trabajo con datos raster |
| eo-learn | https://github.com/sentinel-hub/eo-learn | Flujos de trabajo de observación de la Tierra |
| pystac | https://github.com/stac-utils/pystac | Catálogos STAC |
| stackstac | https://github.com/gjoseph92/stackstac | Procesamiento de colecciones STAC |
| xarray | https://github.com/pydata/xarray | Datos multidimensionales |
| Leaflet | https://github.com/Leaflet/Leaflet | Mapas web interactivos |
| MapLibre GL JS | https://github.com/maplibre/maplibre-gl-js | Visualización cartográfica web |

## Fuentes públicas oficiales para investigar
- Copernicus Data Space: https://dataspace.copernicus.eu/
- Sentinel Hub / documentación: https://www.sentinel-hub.com/
- NASA Earthdata: https://www.earthdata.nasa.gov/
- NASA FIRMS: https://firms.modaps.eosdis.nasa.gov/
- USGS EarthExplorer: https://earthexplorer.usgs.gov/
- NOAA NCEI: https://www.ncei.noaa.gov/
- GEBCO bathymetry: https://www.gebco.net/

## Aplicación a Ojo de Dios
- Sentinel-1 para observación radar y cambios de superficie.
- Sentinel-2 y Landsat para observación óptica, con limitaciones por nubes.
- FIRMS para focos de calor/incendios como señal que requiere validación.
- Datos públicos de elevación, hidrografía, vías, límites y coberturas.
- Cámaras/drones solo propios o con autorización.
- Alertas con fuentes, fecha, incertidumbre, trazabilidad y revisión humana.

## Aplicación al Atlas Marino
- Batimetría y relieve submarino.
- Viento, oleaje, corrientes, mareas y temperatura superficial/profundidad cuando haya datos.
- Metadatos, resolución, cobertura temporal y limitaciones de cada fuente.
- No inferir potencial energético únicamente a partir de una capa satelital: validar con mediciones y estudios oceanográficos.

## Salvaguardas
No diseñar vigilancia individual ni identificación biométrica. El alcance es análisis territorial y ambiental civil, con minimización de datos y supervisión humana.

## Radar 2026-12-02 — Sentinel-1 SAR, InSAR y procesamiento

### Catálogo operativo y metadatos Sentinel-1

- **API STAC documentada por CDSE:** https://stac.dataspace.copernicus.eu/v1/
- **Documentación:** https://documentation.dataspace.copernicus.eu/APIs/STAC.html
- **Browser:** https://browser.stac.dataspace.copernicus.eu/
- Colecciones disponibles para Sentinel-1 incluyen productos GRD y SLC en los modos que el catálogo publique. En el item guardar el identificador exacto del producto, plataforma, datetime UTC, órbita/pass, órbita relativa, modo IW/EW/SM/WV, polarizaciones, ángulo de incidencia cuando exista, geometría, CRS, baseline de procesamiento, assets de datos y thumbnail, checksum y licencia.
- **GRD IW High Resolution:** resolución nominal aproximada 20 × 22 m, pixel spacing 10 m y swath aproximado 251.8 km. No confundir pixel spacing con resolución efectiva. GRD es intensidad detectada; no conserva la fase compleja necesaria para InSAR.
- **SLC:** conserva la información compleja/fase y es el producto de partida habitual para interferometría. Para cambios de retrodispersión, agua y clasificación se pueden usar GRD, según objetivo y correcciones.
- La política Sentinel es de datos gratuitos y abiertos, con atribución y condiciones legales Copernicus/ESA. El metadato STAC puede declarar `license: other`; no convertirlo en un identificador SPDX inventado. Revisar el aviso legal antes de redistribuir previews o derivados.
- **Resultado de búsqueda de escenas de este corte:** no se obtuvo una lista verificable de IDs de productos operacionales sobre Cauca/Valle mediante la consulta automatizada del catálogo. Por tanto no se declara ninguna escena concreta como adquirida/validada. La búsqueda por área y fecha queda pendiente de ejecutar con el browser/API y registrar cada item, su órbita y polarización.

### Dataset especial: Sentinel-1C/D sin compresión FDBAQ

- **Fuente:** ESA/Copernicus, anuncio del 03-11-2026: https://sentinels.copernicus.eu/data-products/-/asset_publisher/fp37fc19FN8F/content/copernicus-sentinel-1-sar-dataset-acquired-without-onboard-fdbaq-compression
- **Dataset:** 65 productos Level-0 sin la compresión FDBAQ nominal; ecos I/Q originales de 10 bits; adquisiciones de commissioning Sentinel-1C y Sentinel-1D. Modos Stripmap (S2/S4/S6) y Extra-Wide (EW); no se usó IW por límites de tasa de datos. No es un conjunto listo para cartografía de deformación.
- **Ubicación oficial:** `s3://eodata/Sentinel-1/SAR/S1CD_Uncompressed/`; requiere cuenta CDSE registrada y credenciales S3 válidas.
- **Ejemplo de catálogo de producto:** UPID 6A38, S1C, S4-DH, 2025-04-12T11:05:30Z, sitio “Panama Channel”, centro 8.79° N, 79.43° W. La tabla también contiene “Andes South” en Chile; no se identificó un centro de escena en Cauca o Valle del Cauca en el inventario publicado.
- **Documento técnico:** Azcueta et al., *An Open Sentinel-1 Uncompressed SAR Dataset with FDBAQ Compression Performance Benchmarks*, Remote Sensing 18(21), 3682, 27 páginas, 27-10-2026. Open Access CC BY 4.0; PDF desde https://www.mdpi.com/2072-4292/18/21/3682. Consultar sección 2.5 y Appendix A para UPID, sensor, modo/polarización, hora UTC y coordenadas; sección 5 para acceso. Dataset abierto, pero requiere S3 credentials.
- **Utilidad:** investigación de señal cruda, compresión, decodificación y ML de procesamiento a bordo; no sustituye las escenas GRD/SLC IW que necesita Ojo de Dios.

### Decodificador Level-0

- **Proyecto:** s1isp — https://github.com/avalentino/s1isp
- **Upstream:** GitHub del autor; no se encontró release GitHub publicada. Último commit consultado 05-11-2026: https://github.com/avalentino/s1isp/commit/b40ba344c5871e90034cef62387417458f714e2b
- **Función:** decodifica Instrument Source Packets dentro de archivos RAW de productos Sentinel-1 Level-0; complementa el dataset sin FDBAQ.
- **Licencia:** Apache-2.0, archivo LICENSE y SPDX verificados.
- **Estado/requisitos:** Beta; versión de desarrollo 0.1.dev0; Python >=3.11, Cython, NumPy, bpack y tqdm. Dependencias declaradas, no se verificó lock completo ni SBOM. CI del último commit consultado muestra build/test/lint/docs satisfactorios en Ubuntu, Windows y macOS; no equivale a validar todos los productos del dataset.
- **Seguridad:** no se encontró SECURITY.md; último commit sin firma verificada. No se ejecutó ni instaló.
- **Decisión:** **preseleccionado para investigación Level-0**, no para el pipeline operativo de Ojo de Dios hasta validar con muestras y comparar decodificación.

### Procesadores InSAR

- **SNAP:** upstream canónico https://github.com/senbox-org/snap-engine. El proyecto homónimo en GitLab figura como mirror; conservar GitHub como upstream y GitLab como espejo secundario. Licencia GPL-3.0-only. Último commit GitHub observado 01-12-2026; el instalador oficial publicó SNAP 14.0.0 el 18-08-2026; el Update Center publicó paquetes 14.0.2 el 06-10-2026 y el anuncio de STEP confirma la actualización 14.0.2 el 08-10-2026. Son la versión base y una actualización posterior, no una discrepancia de producto. Fijar instalador y módulos con el mismo nivel de actualización. Requiere recursos locales considerables para stacks SLC; no se ejecutó.
- **MintPy:** https://github.com/insarlab/MintPy. Licencia GPL-3.0-or-later; release v1.6.4 del 25-07-2026; último commit consultado 07-11-2026, firmado. Herramienta de series temporales InSAR/SBAS; no sustituye la preparación SLC ni el generador de interferogramas. Python y dependencias científicas; no se verificó lock completo, SBOM ni auditoría OSV/CVE. No se ejecutó.
- Ambos quedan **preseleccionados**, no validados ni aprobados.

### Estudio colombiano para metodología

- **Castillo-Cardona et al.**, *Applicability of L-Band and C-Band InSAR for Detecting Slow-Moving Landslides in Vegetated Tropical Andes*, Sensors 26(19), 6094, 25-09-2026, 32 páginas, Open Access CC BY. PDF/artículo: https://www.mdpi.com/1424-8220/26/19/6094
- **Área:** Venecia y Valparaíso, Antioquia; no Cauca/Valle. Es referencia metodológica transferible, no validación local para Ojo de Dios.
- **Método:** 58 escenas Sentinel-1 IW dual-pol descendentes y 32 SAOCOM-1; periodo enero 2024–agosto 2025; se utilizó VV para interferogramas; SBAS, SRTM DEM, GACOS; 275 interferogramas Sentinel-1 con umbrales temporales/espaciales de 60 días/180 m. Aunque la tabla indica 6 días como revisit nominal de la constelación A/B, la nota del artículo aclara que durante ese estudio S1B no operaba y el intervalo efectivo fue 12 días. pyGMTSAR para Sentinel-1; ISCE + MintPy para SAOCOM; pixel efectivo 32 m y 48 m tras multilooking.
- **Hallazgo:** la coherencia mediana Sentinel-1 fue 0.415/0.478 en los dos sitios frente a 0.714/0.751 para SAOCOM-1 L-band, especialmente en vegetación densa. La comparación no aísla perfectamente el efecto de longitud de onda: los tamaños de pixel, redes de interferogramas y pipelines difieren.
- **Limitaciones:** sin GNSS, inclinómetros ni extensómetros; las magnitudes no son velocidades validadas. La ventana de 19 meses cubre solo tres temporadas lluviosas; datos disponibles bajo solicitud. Revisar secciones 3.1–3.4 y 5.2–5.4 antes de aplicar el método.

### Reconciliación de endpoint STAC

La documentación oficial consultada hoy indica como endpoint canónico `https://stac.dataspace.copernicus.eu/v1/` y señala que el endpoint legacy `https://catalogue.dataspace.copernicus.eu/stac` se deprecó desde el 17-11-2025. No se ha confirmado que el anuncio de migración para enero de 2027 citado en un radar anterior corresponda a esta API general; mantenerlo como aviso separado hasta reconciliar el servicio exacto.

### Regla de almacenamiento SAR

No descargar ni versionar escenas completas en este repositorio. Guardar aquí solo IDs/URLs canónicas, metadatos, licencia, checksums calculados tras una descarga autorizada, parámetros reproducibles y enlaces a quicklooks permitidos. Las miniaturas de artículos o del catálogo nunca sustituyen al producto original.
