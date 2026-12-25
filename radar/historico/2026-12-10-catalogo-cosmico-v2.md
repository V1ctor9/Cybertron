# Cybertron Cosmic Discovery — Catálogo histórico v2

**Fecha de corte:** 10 de diciembre de 2026  
**Versión:** 2.0  
**Estado:** catálogo documental inicial; no equivale a una base de datos científica validada exhaustivamente.

## Objetivo
Mantener un historial acumulativo de objetos, eventos, anuncios y conjuntos de datos astronómicos. Cada registro conserva su identidad y su estado científico a lo largo del tiempo. No se sobrescriben cambios importantes: se agregan eventos de actualización.

## Estructura de registro
- record_id: identificador interno permanente de Cybertron.
- record_level: object, event, aggregate, dataset o release.
- object_or_dataset: designación oficial del objeto o nombre del conjunto de datos.
- scientific_status: candidato, reportado, confirmado, clasificado, descartado o estado equivalente.
- Fechas separadas: primera observación, detección/descubrimiento, anuncio, publicación/lanzamiento y confirmación.
- Método/instrumento, anfitrión/región y parámetros clave.
- Incertidumbres y limitaciones explícitas.
- Fuente primaria, URL y fecha de última revisión.
- history_note: explicación de la transición o del alcance del registro.

## Reglas de calidad científica
1. Un candidato no se convierte en confirmado por aparecer en un catálogo o comunicado.
2. Un anuncio, una publicación y una confirmación son eventos distintos.
3. Una liberación de datos no es un descubrimiento individual.
4. Los informes agregados no se dividen en objetos individuales sin identificadores verificables.
5. Las hipótesis de clasificación se conservan como hipótesis hasta contar con evidencia.
6. Los parámetros deben conservar incertidumbres, unidades, método y referencia bibliográfica en la próxima ampliación.
7. Las correcciones y falsos positivos no se borran: se registra la transición de estado.
8. Se priorizan fuentes primarias y archivos institucionales; las notas de prensa sirven como pista, no como sustituto del artículo o catálogo técnico.
9. No se infiere habitabilidad ni vida extraterrestre a partir de tamaño, temperatura o biofirmas aisladas.

## Registros de la versión 2
El CSV adjunto contiene seis registros iniciales heredados del catálogo v1 y un registro nuevo de nivel dataset para el catálogo de candidatos de exoplanetas Gaia DR4. Los registros de parámetros planetarios heredados requieren enriquecimiento posterior con incertidumbres y artículos originales antes de reutilizarlos en análisis cuantitativos.

## Hallazgo importante de Gaia DR4
Gaia DR4 fue publicado el 2 de diciembre de 2026. Incluye 66 meses de observaciones y un catálogo de candidatos a exoplanetas basado en astrometría, espectroscopia y fotometría. La documentación del NASA Exoplanet Archive indica que la integración de la tabla de candidatos Gaia DR4 está en curso y que se espera una tabla específica a comienzos de 2027. Por tanto, el catálogo candidato no debe mezclarse con el conteo de planetas confirmados.

Fuentes:
- ESA, anuncio oficial de Gaia DR4: https://www.esa.int/articles/about-us/directorates/science/gaia/gaia-unveils-two-billion-star-map-of-our-galaxy-and-beyond
- Gaia Collaboration, Gaia DR4: The Exoplanet Candidate Catalogue: https://exoplanetarchive.ipac.caltech.edu/docs/DR4-DPACP-292-The_Exoplanet_Candidate_Catalogue.pdf
- NASA Exoplanet Archive, información de Gaia DR4: https://exoplanetarchive.ipac.caltech.edu/docs/GaiaMission.html
- NASA Exoplanet Archive: https://exoplanetarchive.ipac.caltech.edu/
- SIMBAD: https://simbad.cds.unistra.fr/simbad/
- NASA/IPAC Extragalactic Database: https://ned.ipac.caltech.edu/
- NASA ADS / SciX: https://ui.adsabs.harvard.edu/

## Próximas tareas documentales
- Incorporar identificadores individuales del catálogo Gaia DR4 solo tras verificar cada candidato y su artículo.
- Enriquecer los tres exoplanetas heredados con incertidumbres, DOI y referencia original.
- Añadir catálogos históricos de galaxias, estrellas, agujeros negros, objetos del Sistema Solar y transitorios.
- Implementar una tabla separada de eventos de historial para registrar cambios de estado sin perder versiones anteriores.
- Registrar fecha de consulta y versión del catálogo de origen en cada actualización.

## Límites de esta entrega
Este catálogo fue creado originalmente como documento local. La versión histórica local no modificó GitHub ni ejecutó CI/CD; esta copia se archiva ahora en GitHub para preservar el material recuperado.