# Ciberseguridad defensiva

Herramientas para laboratorio propio, monitoreo autorizado, detección y respuesta. No utilizar contra sistemas de terceros sin autorización explícita.

| Proyecto | Repositorio | Función |
|---|---|---|
| Wazuh | https://github.com/wazuh/wazuh | SIEM/XDR, agentes y monitoreo |
| Suricata | https://github.com/OISF/suricata | IDS/IPS y análisis de tráfico |
| Zeek | https://github.com/zeek/zeek | Monitorización y metadatos de red |
| TheHive | https://github.com/TheHive-Project/TheHive | Gestión de incidentes y casos |
| Cortex | https://github.com/TheHive-Project/Cortex | Análisis automatizado de observables |
| OpenCTI | https://github.com/OpenCTI-Platform/opencti | Inteligencia de amenazas |
| Sigma | https://github.com/SigmaHQ/sigma | Reglas de detección portables |
| YARA | https://github.com/VirusTotal/yara | Identificación/clasificación de patrones |
| Velociraptor | https://github.com/Velocidex/velociraptor | DFIR y respuesta en endpoints |
| osquery | https://github.com/osquery/osquery | Consultas y visibilidad de endpoints |
| Greenbone Community Edition | https://github.com/greenbone | Gestión de vulnerabilidades; revisar componentes/licencias |

## Prioridad para Cybertron Cybersecurity
- Inventario de activos y configuración segura.
- Logs centralizados y alertas.
- Detección de endpoints y red.
- Gestión de vulnerabilidades con autorización.
- Respuesta a incidentes, evidencias y trazabilidad.
- Copias de seguridad y recuperación.
- IA como apoyo de clasificación y resumen, nunca como autoridad autónoma para bloquear sistemas críticos.

## Requisitos
Revisar licencias de cada componente, recursos del servidor, reglas de firewall, retención de logs, protección de datos y obligaciones legales. Mantener el laboratorio separado de redes de producción.

## Radar 2026-12-02 — Pipelock (preseleccionado)

- **Upstream canónico:** https://github.com/pipelab-org/pipelock (GitHub).
- **Función:** proxy/firewall de salida para agentes; inspecciona tráfico HTTP, WebSocket y MCP/A2A, aplica políticas de egreso y busca patrones de exfiltración, SSRF e inyección de instrucciones. Candidato para la capa de control del Cybertron AI Manager/AEGIS, no un SIEM/XDR ni una defensa autónoma.
- **Actividad:** release `v3.8.0` publicada el 10-11-2026; último commit consultado del 01-12-2026: https://github.com/pipelab-org/pipelock/commit/b7ff1bba3fdc7a0f004de20904934b127b379ff0
- **Licencia:** núcleo Apache-2.0; el directorio Enterprise declara Elastic License 2.0 (ELv2), no OSI/open source y con restricciones específicas para ofrecerlo como servicio alojado. No mezclar ambas licencias al evaluar uso comercial.
- **Dependencias/requisitos:** Go 1.26; existen go.mod y go.sum. No se publicó un mínimo de CPU/RAM verificable; medir en laboratorio. El proxy no sustituye las cuotas ni el coste de los proveedores LLM conectados por cada agente.
- **Cadena de suministro:** el release publica SBOM CycloneDX, checksums y archivos de firma/attestation. Se comprobó su presencia en los assets, no la validez criptográfica de las firmas.
- **CI:** el commit más reciente devuelve 30 check-runs; cuatro jobs de `flake hunt` aparecen fallidos. No marcar CI como verde ni asumir que los fallos son inocuos sin revisar sus logs. Los estados Codecov/CLA no sustituyen la matriz de pruebas.
- **Costes:** núcleo sin coste de licencia; Enterprise requiere clave/acuerdo comercial, precio no verificado. Las API de modelos/agentes siguen siendo costes separados.
- **Riesgos/pendientes:** revisar bypass de proxy, resolución DNS, confianza TLS, falsos positivos, persistencia de receipts y qué metadatos registra. No enviar secretos ni prompts privados al proveedor.
- **Decisión:** **preseleccionado**, no validado ni aprobado. Próxima acción: análisis de configuración y flujo de red en laboratorio local aislado, con datos sintéticos y egress bloqueado salvo destinos explícitos.

Fuentes primarias: README, go.mod, go.sum, release y checks del commit enlazados en el upstream. No se ha realizado escaneo OSV/CVE completo ni ejecución del binario.

## Aviso de seguridad MCP STDIO — 2026-12-02

- **Fuente primaria:** OX Security, advisory del 15-04-2026: https://www.ox.security/blog/mcp-supply-chain-advisory-rce-vulnerabilities-across-the-ai-ecosystem/
- **Hecho reportado:** OX documenta una familia de command injection/RCE en configuraciones MCP STDIO cuando un atacante puede influir en los campos command/args que el host convierte en ejecución de procesos. La divulgación relaciona varios productos con CVEs downstream, entre ellos LiteLLM CVE-2026-30623 y Agent Zero CVE-2026-30624. OX incluye browser-use/browser-use en su sección de componentes de transporte/raíz que no aceptaron un cambio arquitectónico, pero **no asigna un CVE específico a Browser Use** en esa lista.
- **Matiz:** STDIO está diseñado para lanzar un proceso local; la frontera de confianza es quién puede escribir/modificar la configuración del cliente. No es una prueba de que todo servidor MCP sea explotable remotamente ni un fallo del modelo por sí mismo. OX es la fuente de la investigación; las afirmaciones sobre alcance global son estimaciones del investigador, no un inventario independiente de instalaciones.
- **Revalidación del fork propio:** V1ctor9/browser-use declara package/version 1.0.8 en pyproject.toml y server.json; el upstream browser-use/browser-use declara 1.0.11 en server.json. Ambos registran transporte stdio y el comando uvx. El servidor importa mcp.server.stdio; su guía indica que el código ejecutado puede leer el entorno del proceso y archivos accesibles. Esto convierte la configuración MCP y los permisos del proceso en controles críticos.
- **Riesgo:** si una fuente no confiable puede modificar el archivo MCP o una UI/API acepta command/args arbitrarios, puede convertir una conexión a herramienta en ejecución local. Una allow-list solo del nombre del ejecutable no basta si permite intérpretes/flags como npx -c.
- **Controles obligatorios para Cybertron AI Manager/AEGIS:** proteger la configuración MCP con permisos de escritura mínimos; exigir revisión humana de cada cambio; fijar paquete, versión y hash; no aceptar configuraciones desde issues, repos, prompts o registries sin revisión; usar usuario/namespace aislado, filesystem mínimo y secretos fuera del entorno; bloquear egress por defecto; registrar comandos/args sin secretos; preferir transporte remoto autenticado cuando sea adecuado y esté revisado. El firewall de egress (p. ej. Pipelock) es complementario y **no impide por sí solo** que el host lance un proceso local desde una configuración STDIO.
- **Estado:** alerta de arquitectura, no CVE confirmado en el fork V1ctor9/browser-use. Requiere revisión de configuración y versiones; no se ejecutó ningún servidor MCP.


## Guía oficial — adopción cuidadosa de agentes de IA (2026-12-03)

- Documento: Careful adoption of agentic AI services, publicado el 01-05-2026 por ASD/ACSC, CISA, NSA, Canadian Centre for Cyber Security, NCSC-NZ y NCSC-UK. Página oficial y PDF gratuito (957.58 KB): https://www.cyber.gov.au/publication/careful-adoption-of-agentic-ai-services
- Contenido: gobierno de agentes, límites de autonomía, identidad por agente, control humano, evaluación de riesgos, monitoreo, gestión de terceros y seguridad de herramientas.
- Recomendaciones expresas: iniciar con tareas de bajo riesgo/no sensibles; mantener allow-list aprobada de herramientas y versiones; registrar uso de herramientas; revocar permisos ante comportamiento inesperado; separar roles y exigir aprobación humana para decisiones de alto impacto.
- Aplicación Cybertron: catálogo confiable de MCP/skills con upstream, versión, hash, licencia, permisos y responsable; separar Orchestrator/Reader/Actuator; impedir que agentes eleven sus propios privilegios; aprobación humana para escrituras, publicación, despliegue y operaciones de seguridad.
- Estado: guía oficial gratuita y orientativa; no es certificación ni norma ISO.
