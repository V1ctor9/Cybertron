# Energía marina y renovables

Candidatos para el Atlas Nacional de Potencial Energético Marino de Colombia y su posible integración con la planificación energética del Data Center de Palmira.

| Proyecto | Repositorio | Uso |
|---|---|---|
| WEC-Sim | https://github.com/WEC-Sim/WEC-Sim | Simulación de convertidores de energía undimotriz |
| MHKiT-Python | https://github.com/MHKiT-Software/MHKiT-Python | Herramientas para caracterizar recursos y tecnología hidrocinética/marina |
| OpenFAST | https://github.com/OpenFAST/openfast | Simulación aeroelástica de turbinas eólicas |
| FLORIS | https://github.com/NREL/floris | Modelado de parques eólicos y estelas |
| PyPSA | https://github.com/PyPSA/PyPSA | Modelado y optimización de sistemas energéticos |
| pandapower | https://github.com/e2nIEE/pandapower | Análisis de redes eléctricas |
| atlite | https://github.com/PyPSA/atlite | Conversión de datos meteorológicos en perfiles renovables |

## Líneas del Atlas
- Eólica marina.
- Energía undimotriz.
- Corrientes y tecnología hidrocinética.
- Mareas donde las condiciones lo justifiquen.
- Conversión de energía térmica oceánica (OTEC), sujeta a gradiente térmico y profundidad.
- Gradiente salino, sujeto a viabilidad y disponibilidad de datos.

## Datos que faltan antes de estimar potencial
- Series temporales validadas de viento, oleaje, corrientes y mareas.
- Batimetría con resolución adecuada y control de calidad.
- Temperatura por profundidad y estacionalidad.
- Restricciones ambientales, pesqueras, navegación, áreas protegidas y conexión a red.
- Campañas de medición in situ y evaluación técnico-económica.

## Regla
Las simulaciones son herramientas de evaluación, no prueba de viabilidad. Toda cifra de producción, coste o capacidad debe estar respaldada por datos, metodología y validación local.

## Dato satelital complementario — Sentinel-1 Level-2 Ocean (OCN), 2026-12-02

- **Fuente oficial de especificación:** https://sentiwiki.copernicus.eu/web/s1-products
- **Componentes disponibles:** Ocean Wind field (OWI), Ocean Swell spectra (OSW) y Surface Radial Velocity (RVL), según modo de adquisición.
- **Variables:** OWI estima velocidad y dirección del viento a 10 m; OSW proporciona espectros bidimensionales de oleaje/swell; RVL es velocidad radial superficial derivada de SAR.
- **Aplicación al Atlas:** usar OWI y OSW como observaciones complementarias para contrastar modelos de viento y oleaje en Caribe/Pacífico; RVL como señal radial para análisis oceanográfico, no como sustituto directo de corrientes vectoriales, mareógrafos o ADCP.
- **Cobertura:** los productos Level-2 se derivan de escenas Sentinel-1 en modos SM/IW/EW/WV, con disponibilidad de componentes dependiente del modo. La documentación indica OSW para TOPS IW/EW desde octubre de 2025, inicialmente con espectros inter/intra-burst, no espectros de swell completos.
- **Licencia/acceso:** aplica la política Copernicus Sentinel de datos gratuitos y abiertos con atribución; consultar las condiciones del producto y disponibilidad real en CDSE antes de redistribuir derivados.
- **Limitaciones:** no es un atlas de recurso energético ni entrega potencia undimotriz/corrientes mareales directamente. Requiere validación con boyas, ADCP, mareógrafos y modelos oceánicos.
- **Estado:** fuente **preseleccionada**; no se descargaron productos ni se identificaron escenas OCN concretas sobre el área del Atlas.
