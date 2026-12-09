# Cybertron Infrastructure Lab — auditoría inicial de hosting, DNS y dominios gratuitos
Fecha de revisión: 2026-12-08
Rama: research/catalogo-open-source
Estado general: preselección documental; no se han creado cuentas, registrado dominios, desplegado servicios ni ejecutado código.

## Resumen ejecutivo

Esta ficha recoge repositorios/directorios que ayudan a descubrir servicios gratuitos y proyectos que ofrecen subdominios, junto con comprobaciones puntuales de proveedores. Un repositorio de listas no certifica a los proveedores que menciona. Las cuotas, condiciones, precios y políticas cambian; verificar siempre la página oficial antes de registrarse o desplegar.

### Hallazgos y decisiones provisionales

| Recurso | Tipo | Evidencia revisada | Estado / decisión |
|---|---|---|---|
| ripienaar/free-for-dev | Directorio SaaS/PaaS/IaaS | README y repositorio público activos; fetch de LICENSE devolvió 404 (sin licencia localizada) | Preseleccionado como índice. No copiar su contenido ni asumir permiso de redistribución |
| build996/actually-free-hosting | Directorio de hosting y límites | README y LICENSE MIT revisados; README advierte de sleep, expiración y cambios de tiers | Preseleccionado como índice; contrastar sus afirmaciones con docs oficiales |
| DigitalPlatDev/FreeDomain | Servicio de subdominios + documentación | README, FAQ, tutorial y términos oficiales revisados; fuente de aplicación separada en Domain-OSS | Preseleccionado con cautela alta; discrepancias de entidad/operación y ausencia de SLA |
| DigitalPlatDev/Domain-OSS | Aplicación self-hosted de dominios/DNS | README y funciones declaradas revisadas; AGPL-3.0 declarada | Preseleccionado para evaluación de laboratorio; no instalado ni auditado estáticamente |
| is-a-dev/register | Servicio comunitario de subdominios | README, LICENSE MIT y TOS revisados | No apto para Cybertron comercial: TOS prohíbe fines comerciales/for-profit |
| domainsproject/register | Registro comunitario de subdominios | README y LICENSE MIT revisados; README declara DNSSEC, HTTPS/HSTS y otras protecciones | Preseleccionado para prototipos no críticos; seguridad declarada por operador no verificada independientemente |
| open-domains/register | Antiguo registro de subdominios | Repo GitHub archivado; README dice que el proyecto se trasladó a open-domains.com | Retirado como flujo GitHub activo; conservar como referencia histórica |
| awesome-selfhosted/awesome-selfhosted | Catálogo de software libre self-hosted | README revisado: catálogo de software de servicios de red y aplicaciones web | Preseleccionado como catálogo, no como proveedor gratuito de VPS/hosting |

## 1. Directorios de descubrimiento

### ripienaar/free-for-dev
- Upstream: https://github.com/ripienaar/free-for-dev
- Propósito: lista de servicios SaaS/PaaS/IaaS con niveles gratuitos para DevOps e infraestructura.
- Revisión: repo público, rama master; el archivo LICENSE no se encontró mediante GitHub Contents API (404). No asumir licencia de reutilización de la compilación editorial.
- Uso Cybertron: navegar el índice y registrar individualmente servicios con enlaces oficiales; no copiar la lista.
- Riesgo: los planes gratuitos cambian y una lista no prueba disponibilidad, seguridad ni aptitud comercial.
- Estado: PRESELECCIONADO como índice, no como software ni proveedor.

### build996/actually-free-hosting
- Upstream: https://github.com/build996/actually-free-hosting
- Licencia del repositorio: MIT, LICENSE consultada.
- Propósito: compara hosting gratuito según suspensión por inactividad, caducidad y límites.
- README consultado enumera Oracle Always Free, Render, Cloudflare Pages, Netlify, Vercel, InfinityFree, AwardSpace, Turso, Supabase y Neon. Estas afirmaciones no sustituyen los términos oficiales.
- Riesgo: el proyecto advierte que los tiers cambian; comprobar cada proveedor antes de usarlo.
- Estado: PRESELECCIONADO como índice. MIT del repositorio no se extiende a marcas, servicios ni documentación de terceros.

### awesome-selfhosted/awesome-selfhosted
- Upstream: https://github.com/awesome-selfhosted/awesome-selfhosted
- Propósito: catálogo de software libre que puede alojarse en infraestructura propia.
- Utilidad: descubrir paneles, DNS, bases de datos, almacenamiento, monitorización, automatización y aplicaciones para un futuro servidor Cybertron.
- Límite: no proporciona servidores gratuitos; necesitamos infraestructura y comprobar la licencia de cada software listado.
- Estado: PRESELECCIONADO como catálogo.

## 2. Dominios y subdominios

### DigitalPlat FreeDomain
- Upstream documental: https://github.com/DigitalPlatDev/FreeDomain
- Aplicación separada: https://github.com/DigitalPlatDev/Domain-OSS
- Dashboard: https://dashboard.digitalplat.org/
- Extensiones enumeradas en README consultado: .dpdns.org, .us.kg, .qzz.io, .xx.kg y .qd.je. La disponibilidad real debe comprobarse en el panel y puede cambiar.
- FAQ consultada: límite predeterminado indicado de un dominio por cuenta; permite crear subdominios bajo el dominio asignado usando DNS externo.
- Términos consultados: servicio best-effort, sin SLA; namespaces dependen de terceros y pueden cambiar, suspenderse o retirarse; algunas funciones pueden ser de pago; slots no compran propiedad ni permanencia; el usuario debe mantener respaldos y plan de continuidad.
- Observación de procedencia: README presenta DigitalPlat Foundation y fundador; los TOS actuales identifican a EdgeAlphix LLC como operador. Debe aclararse quién es la entidad contractual y responsable antes de entregar datos o depender del servicio.
- Aviso de seguridad: README reporta que un canal/grupo anterior de Telegram fue comprometido y pide no confiar en sus mensajes. Usar solo web, documentación y canales oficiales vigentes.
- Estado: PRESELECCIONADO CON CAUTELA ALTA para laboratorio/portfolio no crítico; no usar como dominio principal de empresa ni servicios críticos.

### is-a.dev
- Upstream: https://github.com/is-a-dev/register
- Documentación: https://docs.is-a.dev/
- Licencia del repositorio: MIT.
- TOS revisados (actualización visible 31-08-2026): exige que el titular sea persona física, no organización; servicio para sitios personales, grupos de desarrolladores y proyectos no comerciales relacionados con software; prohíbe actividades comerciales, for-profit y políticas; es as-is sin garantía de disponibilidad o permanencia y puede terminar subdominios.
- README pide no usar IA para generar solicitudes. No automatizar PRs.
- Decisión: NO APTO para dominios o servicios comerciales de Cybertron. Podría evaluarse únicamente para un portfolio personal no comercial que cumpla las condiciones, sin usarlo como activo empresarial.
- No se ha solicitado ningún subdominio.

### domainsproject/register
- Upstream: https://github.com/domainsproject/register
- Portal: https://getyourfree.space/
- Licencia del repositorio: MIT.
- README consultado: namespace ofrecido *.owns.it.com; solicitudes mediante archivo JSON y PR; propagación indicada de hasta 24 horas; wildcards requieren justificación; registros NS requieren justificación y, según README, se reservan a donantes.
- README declara DNSSEC, SSL/TLS, HTTPS, HSTS, TLS 1.2+ y WAF. Son declaraciones del proveedor, no prueba independiente de la configuración de cada hostname.
- Servicio comunitario, sin SLA comprobado en esta revisión; confirmar términos, privacidad, revocación y soporte antes de uso.
- Estado: PRESELECCIONADO para demos y pruebas de bajo riesgo; no para servicios empresariales críticos.

### OpenDomains
- Repo antiguo: https://github.com/open-domains/register
- Estado comprobado: repo archivado en GitHub; README indica que la gestión se trasladó a https://open-domains.com/ y que la edición de dominios existentes desde GitHub dejó de estar disponible.
- Decisión: no tratar el repositorio como canal activo. Evaluar plataforma nueva desde cero antes de cualquier registro.

## 3. Proveedores concretos: comprobación con documentación oficial

### Cloudflare Pages
- Docs de límites: https://developers.cloudflare.com/pages/platform/limits/
- La documentación consultada muestra plan Free con 500 builds por mes, un build simultáneo, timeout de 20 minutos, hasta 100 custom domains por proyecto y reglas de retención de deployments.
- Uso previsto: sitios estáticos, landing pages, documentación y frontend.
- No confundir Pages con hosting de backend persistente ni asumir que todas las funciones de Workers tienen la misma cuota.
- Estado: PRESELECCIONADO para pruebas de sitios estáticos; verificar condiciones de uso comercial del producto concreto antes de publicar.

### Render
- Docs oficiales: https://render.com/docs/free
- Free web services se suspenden tras 15 minutos sin tráfico y tardan alrededor de un minuto en despertar; filesystem efímero; no persistent disks ni SSH en el plan gratuito.
- Free PostgreSQL: 1 GB, caduca a los 30 días, sin backups administrados; tras el periodo de gracia el proveedor elimina la base de datos.
- Render indica expresamente que sus instancias gratuitas no deben usarse para aplicaciones de producción.
- Decisión: solo pruebas, demos y evaluación; no almacenar datos importantes ni usar como backend de producción.

### Oracle Cloud Always Free
- Docs oficiales: https://docs.oracle.com/en-us/iaas/Content/FreeTier/freetier_topic-Always_Free_Resources.htm
- Documentación consultada indica hasta dos VM AMD Micro y Ampere A1 con 1.500 OCPU-horas y 9.000 GB-horas al mes, equivalentes a 2 OCPU y 12 GB RAM en total, sujeto a capacidad de región.
- Oracle puede reclamar instancias Always Free consideradas inactivas según métricas durante siete días.
- Alta exige tarjeta de crédito/débito compatible para verificación; no acepta tarjetas prepago/virtuales de un solo uso según FAQ.
- Decisión: candidato técnico, pero no asumir disponibilidad de cuenta ni recomendarlo como opción inmediata; el usuario informó anteriormente que su alta gratuita fue rechazada por problema con tarjeta. No intentar crear cuentas múltiples ni evadir controles.

### Cloudflare DNS
- Docs oficiales: https://developers.cloudflare.com/dns/ y https://developers.cloudflare.com/dns/faq/
- Servicio DNS autoritativo disponible en todos los planes; documentación indica que Free no cobra ni limita consultas DNS.
- DNSSEC disponible; configurar DS en el registrador cuando corresponda.
- Requiere que el usuario ya tenga un dominio y delegue nameservers; no entrega automáticamente un dominio gratuito.
- Estado: PRESELECCIONADO para DNS de dominios que controlemos.

### deSEC
- Sitio oficial: https://desec.io/
- Documentación API: https://desec.readthedocs.io/
- Operado por deSEC e.V., entidad sin ánimo de lucro alemana; ofrece DNS hosting gratuito, API REST y firma DNSSEC.
- Requiere mantener cadena DNSSEC válida para los dominios alojados; términos y FAQ indican que zonas sin DNSSEC pueden recibir aviso y eliminarse tras cuatro semanas. Tiene límites/rate limits y reglas de uso razonable.
- Importante: nuevos registros bajo .dedyn.io están suspendidos hasta nuevo aviso; no contar con dedyn.io para crear nuevos dominios.
- Estado: PRESELECCIONADO para DNS autoritativo de un dominio propio, sujeto a verificar onboarding y configurar DNSSEC correctamente.

## 4. Arquitectura recomendada para Cybertron (propuesta, no desplegada)

- Dominio principal: comprar/renovar en un registrador acreditado cuando exista presupuesto; conservar control de titularidad y códigos de transferencia.
- DNS: evaluar Cloudflare DNS o deSEC para dominios propios; habilitar DNSSEC y MFA; usar tokens API limitados por zona y permisos.
- Frontend estático y documentación pública: probar Cloudflare Pages.
- Backend/API: no depender de Render Free en producción; evaluar VPS real, self-hosting o plan con SLA/coste conocido.
- Laboratorio: usar dominios comunitarios y tiers gratuitos solo para pruebas no críticas.
- Secretos: nunca guardar tokens DNS, credenciales, claves SSH ni .env en Git; usar secrets del proveedor y rotación.
- Continuidad: mantener backups exportables de zonas DNS, código y bases de datos; registrar proveedor alternativo y procedimiento de migración.
- No poner Odoo, servicios empresariales, autenticación, datos de clientes ni infraestructura crítica en subdominios comunitarios revocables.

## 5. Acciones pendientes para pasar de preseleccionado a validado

1. Revisar términos, privacidad, entidad operadora y políticas de abuso de DigitalPlat, domainsproject y OpenDomains actual.
2. Revisar workflows, validaciones, scripts, dependencias y seguridad de DigitalPlat Domain-OSS; generar SBOM y ejecutar pruebas solo en entorno aislado con autorización explícita.
3. Confirmar condiciones de uso comercial de Cloudflare Pages, DNS y servicios relacionados según proyecto.
4. Hacer una prueba controlada de DNSSEC en un dominio de laboratorio propio, no en el dominio principal.
5. Verificar límites, cargos, suspensión y exportación de datos de cada proveedor.
6. Comparar servicios adicionales de free-for-dev con documentación primaria de sus proveedores.
7. No registrar dominios ni crear cuentas en nombre del usuario sin autorización explícita.

## 6. Evidencia y limitaciones de esta auditoría

- Revisión documental de READMEs y LICENSE de repositorios indicados; metadatos GitHub consultados para repos principales.
- Se confirmó que open-domains/register está archivado y que su README remite a la nueva plataforma.
- Se confirmó ausencia de archivo LICENSE recuperable en ripienaar/free-for-dev mediante GitHub Contents API (404); no es una conclusión legal sobre cada contribución, sino que no se identificó una licencia de repositorio en la ruta estándar.
- No se descargó ni ejecutó código; no se inspeccionaron workflows o dependencias en profundidad; no se generó SBOM; no se hicieron escaneos dinámicos ni pruebas de disponibilidad desde una cuenta.
- Ningún proveedor ni servicio queda declarado seguro, garantizado o aprobado para producción por esta revisión.


## 7. Segunda fase — revisión estática remota de DigitalPlatDev/Domain-OSS
Fecha: 2026-12-08
Repositorio upstream: https://github.com/DigitalPlatDev/Domain-OSS
Rama revisada: main
Commit reciente visible consultado: 7eac16f470a1890b6cdc70abe272771879665bb6 (2026-07-16)
Repositorio público, no archivado. La conexión GitHub de Cybertron dispone de lectura, no de escritura, sobre este repositorio.

### Identidad, licencia y arquitectura declarada
- README, LICENSE, pyproject.toml, SECURITY.md, CONTRIBUTING.md y CI workflow consultados.
- Licencia: AGPL-3.0-only. Puede usarse y modificarse bajo sus condiciones; si Cybertron ofrece a usuarios una versión modificada como servicio de red, debe ofrecerles el código fuente correspondiente. Antes de incorporar código en productos propios, revisar obligaciones AGPL y compatibilidad con la estrategia de distribución.
- Python >=3.11; dependencias declaradas: cryptography, dnspython, Flask, Flask-Login, Flask-SQLAlchemy, gunicorn, PyMySQL, pyotp, requests y segno; extras dev: pytest, pytest-cov y ruff.
- Arquitectura declarada: Flask, SQLite por defecto o MySQL, panel web, worker de tareas, adaptadores Cloudflare/PowerDNS/BIND, API REST, webhooks, ACME DNS-01, Terraform provider y métricas Prometheus.
- No es registrador, registry ni servidor DNS autoritativo; es un panel de gestión que se conecta a proveedores externos. DNSSEC está implementado en el adaptador Cloudflare; BIND/PowerDNS gestionan firma en su propia infraestructura.
- README recomienda bind local 127.0.0.1 y proxy HTTPS para acceso público; Docker publica panel solo en 127.0.0.1:8080 y elimina capabilities, con no-new-privileges.

### Workflow y evidencia CI
- .github/workflows/ci.yml usa permisos mínimos declarados contents: read.
- Job Python: checkout@v4, setup-python@v5, instala .[dev], ejecuta ruff check y pytest con coverage.
- Job Terraform provider: setup-go@v5, ejecuta go test ./....
- GitHub Actions run ID 29510796469 asociado al commit consultado: conclusión success; jobs python y terraform-provider ambos success.
- Esto demuestra que esa ejecución CI concreta terminó correctamente, no que el software esté libre de vulnerabilidades ni que todos los despliegues funcionen.

### Revisión puntual de controles y riesgos a comprobar
1. Webhooks / SSRF — domain_oss/notifications.py:
   - webhook_url_is_safe() resuelve hostname con socket.getaddrinfo y rechaza direcciones no globales; requests.post no sigue redirecciones.
   - Punto de revisión pendiente: posible ventana DNS-rebinding/TOCTOU entre la resolución validada y la resolución que realiza requests al conectar. No se declara vulnerabilidad confirmada; preparar prueba unitaria/integración que compruebe la IP realmente conectada y el comportamiento ante cambios DNS.
   - ALLOW_PRIVATE_WEBHOOKS=1 omite el bloqueo de IP privada para HTTPS; debe permanecer desactivado en producción salvo necesidad controlada.
2. Límites de peticiones — domain_oss/security.py:
   - rate_limited usa defaultdict/deque en memoria del proceso. Bajo múltiples workers/instancias, el límite puede no ser compartido y puede reiniciarse al reiniciar procesos. No tratarlo como limitador perimetral suficiente; valorar proxy/WAF o backend compartido.
3. Auditoría de IP — security.py:
   - audit() toma X-Forwarded-For directamente. Verificar que la aplicación solo confía en cabeceras reenviadas por un proxy confiable correctamente configurado; si se puede enviar directamente, el dato puede ser falsificado.
4. Cifrado de credenciales:
   - Fernet deriva la clave desde SECRET_KEY mediante SHA-256; la documentación indica que perder/cambiar SECRET_KEY impide recuperar credenciales cifradas. Backup conjunto de DB y secreto obligatorio; evaluar procedimiento de rotación y gestión externa de secretos.
5. Adaptador Cloudflare:
   - usa API token Bearer y timeout; DNSSEC get/set opera sobre endpoint de zona. Antes de usar, crear token restringido a zona y permisos mínimos requeridos. No se probó con cuenta/token real.
6. Despliegue:
   - .env.example muestra COOKIE_SECURE=0 como valor de desarrollo; producción detrás de HTTPS debe establecer COOKIE_SECURE=1. El README y SECURITY.md recalcan HTTPS reverse proxy, secreto aleatorio, token DNS restringido, backups y firewall.
7. Dependencias y cadena de suministro:
   - pyproject fija rangos amplios, no versiones exactas. No se generó SBOM ni se contrastaron CVE en esta fase. Revisar lockfiles/actualización reproducible y acciones de terceros antes de instalación.
8. Alcance de DNSSEC:
   - no asumir soporte universal. La propia documentación declara gestión DNSSEC solo mediante Cloudflare en este panel; BIND/PowerDNS deben configurarse y operarse por separado.

### Estado técnico actualizado
- Documentación y configuración: revisadas parcialmente.
- Inspección estática remota: parcial (README, configuración, workflow, security.py, notifications.py, adaptador Cloudflare, documentación de testing/operations).
- CI observada: una ejecución satisfactoria, run 29510796469.
- Pruebas locales: NO ejecutadas por ChatGPT.
- Pruebas dinámicas/seguridad: NO ejecutadas.
- SBOM/CVE: NO generados/revisados.
- Dictamen: PRESELECCIONADO PARA LABORATORIO AISLADO, NO VALIDADO, NO APROBADO PARA PRODUCCIÓN.

### Ficha de trabajo para Codex Desktop (requiere que el usuario abra el repo local y autorice)
Objetivo: completar auditoría estática y pruebas locales sin desplegar ni conectar proveedores reales.
Alcance: rama de trabajo separada; no tocar main ni introducir credenciales.
Pasos:
1. Revisar README, SECURITY, pyproject, workflows, docker compose, todos los módulos domain_oss/providers, notifications.py, security.py, rutas API/admin, migraciones, tests y Terraform provider.
2. Ejecutar revisión de dependencias/SBOM y escáneres locales confiables; documentar herramienta y versión, sin enviar código privado a servicios externos.
3. Ejecutar pytest, ruff, go test y docker compose config --quiet en entorno aislado sin secretos ni acceso a cuentas reales.
4. Añadir pruebas para DNS rebinding/SSRF en webhooks, X-Forwarded-For detrás de proxy, rate limit con varios workers, rotación/recuperación de SECRET_KEY, autorización por zona y límites de API.
5. Verificar que el worker y los trabajos reintentados no dupliquen escrituras DNS y que fallos parciales sean recuperables.
6. Revisar pinning de GitHub Actions por SHA, permisos de workflows y dependencias transitivas.
Entregables: diff, comandos exactos, resultados, versiones, hallazgos con rutas/líneas, SBOM y límites de validación. No modificar comportamiento productivo ni publicar cambios hasta revisión humana.
Criterios de aceptación: todas las pruebas existentes pasan; nuevas pruebas reproducen y verifican los límites de seguridad; sin secretos en diff/logs; dependencias documentadas; CI reproducible; hallazgos críticos resueltos o aceptados explícitamente.

### Fuentes de documentación primaria consultadas
- https://github.com/DigitalPlatDev/Domain-OSS
- https://github.com/DigitalPlatDev/Domain-OSS/blob/main/.github/workflows/ci.yml
- https://github.com/DigitalPlatDev/Domain-OSS/blob/main/SECURITY.md
- https://github.com/DigitalPlatDev/Domain-OSS/blob/main/docs/TESTING.md
- https://github.com/DigitalPlatDev/Domain-OSS/blob/main/docs/OPERATIONS.md
- https://developers.cloudflare.com/pages/platform/limits/
- https://developers.cloudflare.com/dns/dnssec/
- https://desec.readthedocs.io/
