# Criterios de evaluación del catálogo

## Ficha mínima por proyecto
- Nombre y URL canónica del repositorio.
- Organización/autores oficiales y relación con el proveedor.
- Función y proyectos Cybertron a los que puede aportar.
- Licencia del código y, por separado, licencia de modelos, pesos, datasets y voces.
- Última actividad, versiones, incidencias y política de seguridad.
- Requisitos de hardware, memoria, almacenamiento, GPU y sistema operativo.
- Dependencias, telemetría, conexiones externas y tratamiento de datos.
- Costes: gratuito local, cuota gratuita limitada, API de pago o infraestructura propia.
- Riesgos, madurez, facilidad de instalación y prueba aislada propuesta.

## Niveles de decisión
- **Candidato:** localizado, pendiente de verificación.
- **En evaluación:** licencia, mantenimiento y funcionamiento revisados parcialmente.
- **Prueba de laboratorio:** probado en entorno aislado, sin datos reales.
- **Aprobado para piloto:** evaluación técnica y de seguridad documentada.
- **Adoptado:** integrado con responsable, versión fijada y plan de mantenimiento.
- **Descartado:** motivo documentado.

## No confundir
- Un repositorio oficial de una empresa no significa que el modelo comercial de esa empresa sea abierto.
- Un modelo con pesos descargables no implica que sus datos de entrenamiento o código completo sean públicos.
- Una licencia MIT/Apache del programa anfitrión no cambia la licencia del modelo que se descarga.
- Una API con nivel gratuito puede cambiar límites o condiciones.
- Las listas comunitarias sirven para descubrir candidatos, no para certificar licencias ni seguridad.

## Proceso
1. Descubrir repositorios desde organizaciones oficiales y fuentes técnicas.
2. Confirmar URL, autoría, licencia y estado en GitHub y documentación primaria.
3. Revisar dependencias, releases, avisos de seguridad y requisitos.
4. Probar en máquina virtual/contenedor sin privilegios ni credenciales.
5. Registrar resultados y decisión antes de usar en proyectos reales.

## Corte 2026-12-02 — Estados y trazabilidad reforzados

### Estado del catálogo (independiente del despliegue)

- **Preseleccionado:** fuente/upstream identificados y revisión inicial de propósito/licencia; faltan comprobaciones relevantes.
- **Validado:** procedencia, licencia, dependencias, workflows, seguridad y pruebas o calidad de datos revisadas con evidencia suficiente para el alcance indicado. No significa seguro para producción.
- **Aprobado:** decisión humana explícita para un uso, entorno, versión y responsables definidos.
- **Descartado:** no se incorpora al catálogo activo; conservar fecha, evidencia y motivo para evitar repetir el análisis.

Los estados anteriores de madurez/despliegue (laboratorio, piloto, producción) se mantienen separados. Un recurso puede estar validado documentalmente y no estar aprobado para instalarse o desplegarse.

### Campos obligatorios por escena, imagen o dataset geoespacial

Registrar identificador permanente del proveedor/producto, URL canónica de consulta/descarga, proveedor, fecha y hora UTC de adquisición, cobertura y geometría, plataforma/sensor, modo, órbita ascendente/descendente y órbita relativa cuando existan, polarización/bandas, producto (RAW/L0, SLC, GRD u otro), resolución nativa y pixel spacing por separado, CRS/EPSG, datum, versión de procesamiento, assets/quicklook, licencia/condiciones, checksum calculado al descargar, tamaño, método y parámetros de procesamiento, DEM y software usado. Si el proveedor no publica un checksum, dejarlo como pendiente y calcular SHA-256 tras una descarga autorizada.

Las miniaturas no sustituyen al producto científico. No guardar escenas raster completas ni GeoTIFF voluminosos en Git; conservar metadatos, enlaces, checksums y, solo si la licencia lo permite, una vista previa pequeña. La ubicación del dato completo debe apuntar a un almacenamiento geoespacial/versionado aprobado.

### Referencias oficiales de gobierno añadidas

- **NIST SP 1347**, *CSF 2.0 Informative References Quick-Start Guide*, versión final publicada el 25-08-2026. PDF gratuito. Explica cómo utilizar referencias informativas y herramientas de NIST para mapear resultados del CSF 2.0; no reemplaza el Framework. Fuente: https://www.nist.gov/news-events/news/2026/08/cybersecurity-framework-20-informative-references-quick-start-guide
- **NIST AI RMF — Critical Infrastructure Profile Concept Note**, publicado el 07-04-2026. Documento conceptual, no perfil final ni certificación. Relevante para AI Manager y el centro de datos de Palmira. Fuente: https://www.nist.gov/itl/ai-risk-management-framework
- **PeopleCert ITIL (Version 5) FAQ**. La transición oficial confirma que las certificaciones ITIL 4 siguen siendo prerrequisitos válidos para módulos superiores de Version 5; el plan publicado prevé retirar los módulos ITIL 4 el 31-12-2027. Mantener trazabilidad ITIL 4/Version 5 durante la transición. Fuente: https://www.peoplecert.org/help-and-support/faq-itil

ISO/IEC 27001:2022, 27002:2022, 20000-1:2018 y 42001:2023 se usan como marcos de referencia; respetar sus derechos de autor y paywalls. No reproducir textos protegidos ni declarar certificación por una simple matriz de alineación.
