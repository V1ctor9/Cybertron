# ERP, web e ITSM

Fuentes y decisiones documentales para los servicios tecnológicos de Cybertron, Odoo y gestión de servicios. No modificar instancias de clientes ni actualizar módulos sin autorización, respaldo y entorno de pruebas.

## Odoo — documentación oficial

- **Documentación Odoo 18.0:** https://www.odoo.com/documentation/18.0/
- **Documentación Odoo 19.0 (rama mayor; las revisiones SaaS 19.x pueden tener calendario y alcance propios):** https://www.odoo.com/documentation/19.0/
- **Documentación Odoo 20.0:** https://www.odoo.com/documentation/20.0/
- **Matriz de versiones soportadas:** https://www.odoo.com/documentation/20.0/es/administration/supported_versions.html

La existencia de documentación 20.0 no demuestra compatibilidad de una base de datos, módulos Enterprise, localización española, IGIC, Facturae, nómina o integraciones. No recomendar upgrade de La Calera ni de otras instancias por la sola aparición de una nueva rama documental. Verificar versión exacta de SaaS, módulos instalados, Odoo.sh/on-prem, fechas de soporte y notas de migración en el entorno correspondiente.

### Registro 2026-12-02

- Estado: referencia oficial añadida; no se encontró un repositorio nuevo de integración que supere la revisión.
- Próxima acción: comparar los módulos de Odoo 18/19 usados por los clientes con la documentación de la versión objetivo; probar migración y localizaciones en una copia anonimizada.
- Riesgo: módulos personalizados y dependencias de terceros pueden no ser compatibles; no ejecutar migraciones sobre producción.

## ITSM — ITIL Version 5 y trazabilidad con ITIL 4

- **Fuente oficial:** https://www.peoplecert.org/help-and-support/faq-itil
- **Novedad oficial:** ITIL (Version 5) integra productos y servicios digitales y presenta orientación AI-native.
- **Transición:** ITIL 4 sigue siendo prerrequisito válido para módulos superiores de Version 5; PeopleCert publica el 31-12-2027 como fecha prevista de sunset de módulos ITIL 4.
- **Aplicación Cybertron:** mantener el mapa de procesos, prácticas, roles, catálogo de servicios, incidentes, cambios, configuración, niveles de servicio y mejora continua con referencias cruzadas ITIL 4/Version 5.
- **Coste:** material oficial y certificaciones de PeopleCert pueden tener coste; el FAQ confirma que el white paper ITIL AI Governance es gratuito. No asumir que el framework completo o exámenes son gratuitos.
- **Estado:** referencia documental; no es software open source ni evidencia de certificación ISO/IEC 20000-1.

## Gobierno complementario

Mantener trazabilidad con ISO/IEC 20000-1:2018, NIST CSF 2.0, ISO/IEC 27001:2022 y los controles de seguridad aplicables. Las normas ISO están sujetas a derechos de autor y condiciones de acceso; usar previews oficiales y copias licenciadas, sin redistribuir textos protegidos.
