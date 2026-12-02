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
