# Shannon — KeygraphHQ

- **Repositorio upstream:** https://github.com/KeygraphHQ/shannon
- **Documentación oficial:** https://keygraph.io/docs/
- **Área Cybertron:** Cybertron Security / AEGIS — pentesting de aplicaciones web y APIs.
- **Tipo:** agente de pentesting autónomo, con análisis del código y explotación controlada para validar hallazgos.
- **Licencia declarada:** GNU AGPL-3.0. Revisar el texto completo de LICENSE, avisos de terceros y obligaciones de distribución/uso en red antes de incorporarlo a un producto o servicio de Cybertron.
- **Estado Cybertron:** PRESELECCIONADO — revisión documental realizada; no instalado, ejecutado ni validado técnicamente.

## Función y utilidad

Shannon analiza el repositorio de una aplicación, identifica posibles rutas de ataque y realiza pruebas contra una instancia en ejecución para intentar demostrar vulnerabilidades. La herramienta aplica el criterio «no exploit, no report»: los hallazgos que no logra demostrar no se presentan como vulnerabilidades confirmadas.

Cobertura documentada incluye pruebas relacionadas con inyección, XSS, SSRF, autenticación y autorización. Puede producir informes PDF/Markdown y salidas estructuradas JSON/SARIF.

**Encaje propuesto:** usarlo como componente especializado de pruebas de seguridad de aplicaciones propias de Cybertron y de sus APIs. Complementa, no reemplaza:
- Wazuh (telemetría/SIEM/XDR).
- Suricata y Zeek (detección y análisis de red).
- Greenbone/OpenVAS (evaluación de vulnerabilidades).
- Pipelock (control del tráfico saliente de agentes).

No es un SIEM, EDR, firewall, inventario de activos ni plataforma integral de gestión de vulnerabilidades.

## Requisitos y coste

- Node.js 22 o superior para el flujo recomendado con npx.
- Docker para ejecutar el worker aislado.
- Credenciales de un proveedor/modelo compatible; el usuario aporta su propia clave o configura un modelo local/servidor compatible.
- El coste de inferencia depende del proveedor, modelo, duración y complejidad de la aplicación. La documentación advierte que una ejecución completa puede tardar aproximadamente entre 1 y 1,5 horas.
- La herramienta descarga/usa una imagen de worker y crea infraestructura local temporal. El consumo de CPU, RAM, disco y red debe medirse en un laboratorio antes de decidir dónde ejecutarla.

**Compatibilidad con los recursos actuales de Cybertron:** no se ha medido en el equipo del usuario. Dado el portátil de 8 GB de RAM, no recomendar ejecución local completa como primer paso. Evaluar primero un entorno de laboratorio aislado con recursos controlados; no asumir que el equipo podrá ejecutar Docker, la aplicación objetivo y los agentes simultáneamente con fluidez.

## Seguridad y límites obligatorios

Shannon no es un escáner pasivo: sus agentes pueden crear usuarios, enviar formularios, cambiar el estado de la aplicación, generar solicitudes salientes y ejecutar exploits reales.

1. Ejecutar únicamente contra aplicaciones propias o con autorización escrita y alcance definido.
2. Usar exclusivamente desarrollo, staging o laboratorios desechables; nunca producción.
3. No probar sistemas de terceros, infraestructura pública ajena ni servicios sin autorización.
4. Usar datos sintéticos y credenciales temporales de mínimo privilegio.
5. Aislar el worker, limitar red y egress, proteger secretos y conservar logs/resultados.
6. Revisar manualmente cada hallazgo: la propia documentación advierte que los informes generados por LLM pueden contener detalles débiles o incorrectos.
7. No conectar el flujo a CI/CD de Cybertron por ahora. La integración oficial con GitHub Actions/GitLab puede ejecutar pentests y bloquear releases; requiere una autorización separada y una revisión específica de disparadores, permisos, secretos y entorno.

## Proveedores de IA y privacidad

La documentación describe proveedores como Anthropic, OpenAI y AWS Bedrock, además de gateways y modelos locales compatibles. La selección de proveedor determina a dónde se envían las solicitudes del modelo. Para modelos locales, Shannon documenta opciones como Ollama, LM Studio y vLLM.

- No asumir que cualquier modelo gratuito de OpenCode/Kimi es compatible o suficientemente fiable.
- No asumir que usar un gateway evita que el proveedor vea los datos.
- Antes de probar, definir qué código, prompts, credenciales y datos puede recibir el modelo.
- Algunos proveedores aplican salvaguardas de ciberseguridad y pueden requerir verificación previa para tareas de pentesting.

## Revisión documental realizada

- Repositorio oficial público y activo localizado: https://github.com/KeygraphHQ/shannon
- README y documentación de capacidades, requisitos y seguridad consultados.
- Licencia AGPL-3.0 comprobada en el archivo LICENSE del upstream.
- No se descargó ni ejecutó el código.
- No se realizó análisis de dependencias, SBOM, CVE, firmas, hashes ni prueba funcional.
- No se verificó una versión/release concreta ni se hizo benchmark independiente.

## Decisión y próximos pasos

**Decisión:** candidato relevante para Cybertron Security, pero todavía no aprobado para instalación o uso operativo.

Pasos propuestos, sujetos a autorización:
1. Fijar un commit/release concreto y revisar historial, dependencias, avisos de seguridad, licencia y componentes de terceros.
2. Preparar un laboratorio aislado con una aplicación de prueba deliberadamente vulnerable y datos sintéticos.
3. Medir CPU, RAM, disco, red, tiempo y coste de modelos con un alcance pequeño.
4. Comprobar la reproducibilidad de hallazgos y falsos positivos mediante revisión humana.
5. Decidir si se mantiene como herramienta manual de pentesting o si se diseña una integración futura, sin activar CI/CD automáticamente.

**Conclusión:** Shannon merece permanecer en el catálogo como herramienta de pentesting inteligente. La revisión actual es documental, no una auditoría de seguridad completa ni una validación técnica del software.
