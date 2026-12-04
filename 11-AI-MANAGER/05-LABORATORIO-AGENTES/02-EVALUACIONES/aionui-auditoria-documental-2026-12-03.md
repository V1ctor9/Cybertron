# Evaluación documental — AionUi

- Fecha: 2026-12-03
- Estado: **CANDIDATO PARA PRUEBA AISLADA; NO APROBADO PARA CONECTAR A GITHUB/CYBERTRON**
- Tipo de revisión: documentación oficial, metadatos GitHub, licencia, dependencias declaradas, política de privacidad e incidencias públicas.
- No se instaló, compiló ni ejecutó el software. No se descargaron ni analizaron binarios.
- Upstream: https://github.com/iOfficeAI/AionUi
- Rama por defecto: `main`
- Versión declarada en package.json y último release consultado: `2.2.2` (release 2026-09-09).
- Actividad: commits observados hasta 2026-11-05; incidencias recientes continúan abiertas en diciembre.

## 1. Identidad y mantenimiento

- Repositorio público de iOfficeAI: https://github.com/iOfficeAI/AionUi
- Aplicación de escritorio Electron multiplataforma, con motor de agentes integrado (AionCore) y capacidad de coordinar agentes externos por CLI/ACP.
- Funciones anunciadas: lectura/escritura de archivos, web search, generación de imágenes, MCP, múltiples sesiones, equipos de agentes, automatización cron y WebUI remota.
- La versión 2.2.2 se publicó el 2026-09-09. El repositorio muestra actividad posterior, pero no se observó un release posterior en la revisión.
- La página GitHub Security indica que el proyecto **no tiene SECURITY.md ni política de seguridad configurada** y que no hay advisories publicados: https://github.com/iOfficeAI/AionUi/security
- No tener advisories no demuestra ausencia de vulnerabilidades.

## 2. Licencia

- El repositorio declara Apache License 2.0.
- Se debe revisar aparte la licencia de los agentes externos, modelos, skills, extensiones y herramientas conectadas. La licencia de AionUi no cubre automáticamente los componentes que instala o invoca.
- Fuente: https://github.com/iOfficeAI/AionUi/blob/main/LICENSE

## 3. Arquitectura y permisos

- La aplicación declara un motor de agentes incorporado, además de integración con herramientas CLI externas y ACP.
- Los agentes pueden leer/escribir dentro de un workspace compartido. Team Mode coordina líder y compañeros que trabajan sobre una carpeta compartida.
- La documentación del proyecto anuncia diálogos de aprobación de permisos por agente; también describe modos automáticos/YOLO para backends compatibles. El nivel real de aprobación depende del backend y del modo seleccionado.
- Riesgo operativo: no usar Full-Auto/YOLO en carpetas con repositorios de Cybertron, credenciales, datos personales o código de producción.
- No se confirmó mediante prueba dinámica que todos los backends respeten de forma uniforme las aprobaciones y los límites de ruta.

## 4. WebUI y acceso remoto

- AionUi permite iniciar WebUI y habilitar acceso por red con `--remote` o configuración equivalente.
- La guía del repositorio documenta WebUI local y remota; la wiki describe autenticación, hash bcrypt, limitación de intentos y cookies de sesión. También documenta un modo remoto que escucha en la red.
- La página de guía y la wiki no son totalmente consistentes con el comportamiento reportado en la versión actual.
- Issue #4396 (abierto, 2026-11-28): en AionUi 2.2.2, un usuario reporta que el WebUI remoto exige iniciar sesión desde la aplicación de escritorio y autorizar cada navegador, en contradicción con el flujo local de usuario/contraseña descrito en la wiki. No se verificó independientemente el reporte.
- Para el laboratorio: dejar WebUI remoto desactivado; no publicar el puerto 25808 ni exponerlo a Internet. Si se prueba acceso desde otro dispositivo, usar VPN, firewall restrictivo y autenticación verificada.
- Fuentes:
  - https://github.com/iOfficeAI/AionUi/blob/main/docs/guides/webui.md
  - https://github.com/iOfficeAI/AionUi/issues/4396
  - https://github.com/iOfficeAI/AionUi/wiki/WebUI-Configuration-Guide

## 5. Hallazgos de seguridad y calidad

### 5.1 Exposición de claves API en estado de diagnóstico

- PR #4365 documenta que `ApiKeyManager.getStatus()` devolvía claves API en texto plano en un arreglo `keys`, con riesgo de que un volcado de estado se copiara a logs, Sentry o mensajes IPC.
- La PR propone sustituirlo por claves enmascaradas y añadir pruebas que impidan la reaparición de texto plano.
- La PR figura cerrada; antes de dar por confirmado el despliegue de la corrección, verificar el commit/tag de la versión instalada.
- Fuente: https://github.com/iOfficeAI/AionUi/pull/4365

### 5.2 Incidencia reciente de ciclo de vida ACP

- Issue #4399, abierto el 2026-12-01, reporta que un turno ACP puede liberarse antes de que el agente termine trabajos en segundo plano; los mensajes siguientes pueden producir respuestas vacías y falsas tarjetas de autenticación.
- El reporte incluye pasos y registros del usuario, pero Cybertron no reprodujo el fallo.
- Fuente: https://github.com/iOfficeAI/AionUi/issues/4399

### 5.3 Seguridad del proyecto

- No se encontró política SECURITY.md ni canal formal publicado en la página de seguridad de GitHub.
- Se encontraron pruebas automatizadas en el repositorio y cambios etiquetados como seguridad, pero esto no sustituye una política de divulgación ni una auditoría independiente.

## 6. Privacidad y tratamiento de datos

La política oficial de privacidad (vigente desde mayo de 2026) declara:
- En modo BYOK, las interacciones van directamente desde el dispositivo al proveedor de IA seleccionado; AionUi declara que no recibe ni registra ese contenido.
- En modo Prepaid, las instrucciones y el contenido se transmiten a la infraestructura backend de AionUi y pueden retenerse por un periodo limitado para prestación del servicio, seguridad y mejora.
- Los datos locales y conversaciones BYOK se guardan en el dispositivo, según la declaración del proveedor.
- AionUi declara que no usa contenido ni resultados para entrenar modelos fundacionales.
- Estas son declaraciones de la política del proveedor; no se verificaron mediante inspección de tráfico.
- Fuente: https://www.aionui.com/privacy

## 7. Dependencias y cadena de suministro

- package.json declara Apache-2.0 y un conjunto amplio de dependencias, incluyendo Electron, ACP, MCP, SDKs de proveedores, Express, autenticación JWT, SQLite, herramientas Office y dependencias nativas.
- El proyecto incluye scripts de `postinstall`, empaquetado Windows y pruebas unitarias/e2e.
- La versión del paquete es 2.2.2. No se ejecutó auditoría del lockfile, revisión de workflows, SAST/SCA, escaneo de secretos ni análisis de instaladores.
- La guía de instalación de WebUI contempla verificación SHA-256 para el instalador standalone, pero Cybertron no descargó ni verificó artefactos.
- No se midió RAM/CPU. La capacidad multiagente/24-7 puede ser exigente para el portátil Cybertron; probar primero un solo agente y registrar recursos.

## 8. Matriz de decisión

| Criterio | Resultado documental |
|---|---|
| Upstream identificable | Favorable |
| Actividad del repositorio | Activo; último release observado 2.2.2 |
| Licencia | Apache-2.0 |
| Política de vulnerabilidades | No configurada en GitHub |
| Permisos por agente | Declarados; no verificados en todos los backends |
| Modo Full-Auto/YOLO | Existe para backends compatibles; restringir |
| WebUI remoto | Existe; requiere configuración y controles de red |
| Protección de claves API | PR de enmascaramiento cerrada; confirmar release |
| Privacidad BYOK | Declaración favorable del proveedor; no verificada por tráfico |
| Consumo en portátil Cybertron | Sin medir |
| Integración GitHub | No autorizada ni probada |

## 9. Decisión y condiciones de prueba

**Estado: CANDIDATO PARA PRUEBA AISLADA. No conectar a repositorios de Cybertron todavía.**

Antes de cualquier conexión:
1. Descargar únicamente desde la web oficial o release oficial; verificar firma, hash y procedencia del instalador.
2. Instalar en perfil/carpeta de prueba sin archivos de Cybertron y sin credenciales.
3. Desactivar WebUI remoto, canales externos, cron y Full-Auto/YOLO.
4. Probar con un workspace sintético: lectura, creación, edición, borrado y solicitud de aprobación fuera del workspace.
5. Verificar que cada agente del Team Mode respeta las aprobaciones y que no puede escapar del directorio de prueba.
6. Confirmar que la versión instalada incluye la corrección de exposición de claves de PR #4365.
7. Medir RAM/CPU con un único agente antes de probar concurrencia.
8. Revisar los términos de BYOK/Prepaid y el proveedor de modelo antes de enviar datos.
9. Solo después de superar las pruebas, valorar conexión de lectura a un repositorio público de demostración. Sin repositorios privados, ARTEX ni permisos de escritura.

## 10. Límites de esta evaluación

Revisión documental; no demuestra que AionUi contenga malware ni que esté libre de él. No se ejecutaron pruebas dinámicas, análisis de binarios, pruebas de penetración, SAST o SCA. No se conectó AionUi a GitHub ni a Cybertron.

## Fuentes primarias

- https://github.com/iOfficeAI/AionUi
- https://github.com/iOfficeAI/AionUi/releases
- https://github.com/iOfficeAI/AionUi/security
- https://github.com/iOfficeAI/AionUi/issues/4396
- https://github.com/iOfficeAI/AionUi/issues/4399
- https://github.com/iOfficeAI/AionUi/pull/4365
- https://www.aionui.com/privacy
- https://github.com/iOfficeAI/AionUi/blob/main/docs/guides/webui.md
