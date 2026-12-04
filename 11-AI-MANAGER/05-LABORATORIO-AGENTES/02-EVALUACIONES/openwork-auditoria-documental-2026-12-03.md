# Evaluación documental — OpenWork

- Fecha: 2026-12-03
- Estado: **CANDIDATO NO APROBADO para el laboratorio Windows de Cybertron**
- Tipo de revisión: documental de upstream, documentación técnica, metadatos del repositorio, política de seguridad e incidencias públicas.
- No se instaló, compiló ni ejecutó el software. No se descargaron instaladores ni se analizaron binarios.
- Repositorio upstream: https://github.com/different-ai/openwork
- Rama principal consultada: `dev`
- Último release observado durante la revisión: `v0.18.75` (2026-12-01).

## 1. Identidad y mantenimiento

- Proyecto oficial de la organización Different AI: https://github.com/different-ai/openwork
- Aplicación de escritorio Electron para Windows, macOS y Linux, basada en OpenCode.
- Integra proveedores de modelos, MCP, herramientas locales y capacidades de agentes.
- El repositorio está activo; el release v0.18.75 es reciente. La página de releases informa que el commit de esa versión tiene firma verificada y que los instaladores Windows están firmados mediante Microsoft Artifact Signing. **Cybertron no verificó criptográficamente ningún instalador descargado.**
- Política de vulnerabilidades: https://github.com/different-ai/openwork/security/policy. Solicita reportes privados, no issues públicos.

## 2. Licencia

- Código fuera de `ee/`: MIT.
- Código dentro de `ee/`: OpenWork Enterprise Edition License, con condiciones de suscripción para producción y excepciones indicadas en la licencia.
- No clasificar todo el repositorio como MIT. Revisar la ruta y licencia de cada componente antes de reutilizarlo.
- Fuentes: https://github.com/different-ai/openwork#licensing y https://github.com/different-ai/openwork/blob/dev/ee/LICENSE

## 3. Arquitectura y capacidades relevantes

- Escritorio Electron + interfaz React + servidor local OpenWork/OpenCode.
- Puede ejecutar herramientas locales con los permisos del usuario del sistema operativo.
- Soporta proveedores de modelos, MCP y capacidades de equipo/control plane (OpenWork Den).
- El modo de sandbox tiene dos opciones documentadas:
  - **Use OpenWork Sandbox**: añade herramientas sandbox, pero conserva las herramientas normales del equipo.
  - **Force OpenWork Sandbox**: sustituye herramientas nativas por herramientas de sandbox y bloquea otros canales de ejecución como MCP, navegador integrado y computer use.
- Ambos modos aparecen desactivados por defecto, salvo que una política de organización los requiera.
- La documentación aclara que la sandbox es confinamiento de herramientas del agente, no una jaula de sistema operativo para el proceso confiable de OpenWork. Las carpetas autorizadas con montaje de lectura/escritura pueden modificarse desde el sandbox.
- Fuente: https://github.com/different-ai/openwork/tree/dev/docs/features/sandbox-tools

## 4. Hallazgo de seguridad prioritario

**Issue #6906 — escritura fuera de carpetas autorizadas sin solicitud de permiso**
- URL: https://github.com/different-ai/openwork/issues/6906
- Estado consultado: abierto.
- Reporta que OpenWork 0.18.62 en Windows permitió escribir fuera de las carpetas autorizadas sin mostrar la tarjeta de permiso.
- Un comentario del issue indica que el problema seguía reproduciéndose en OpenWork 0.18.68 con OpenCode v2.2.6.
- El reporte y el comentario son evidencia de una incidencia comunicada por un usuario, no una reproducción independiente de Cybertron.
- La documentación actual de sandbox describe una defensa más estricta mediante Force, pero no encontramos evidencia suficiente para declarar cerrado el issue ni para afirmar que el fallo esté corregido en el instalador Windows v0.18.75.

**Decisión:** no conceder acceso a repositorios de Cybertron mientras no exista evidencia verificable de corrección y prueba en la versión exacta que se pretenda instalar.

## 5. Compatibilidad con el laboratorio Cybertron

- La aplicación de escritorio declara soporte para Windows.
- Sin embargo, la documentación de la sandbox local indica como objetivos Apple Silicon macOS y Linux con KVM; el diseño de la función declara Windows fuera de la primera versión.
- Por tanto, no debemos confundir compatibilidad de la aplicación con disponibilidad de su aislamiento fuerte en Windows.
- En el portátil Windows 10 de Cybertron, no se puede asumir que Force Sandbox esté disponible ni que proteja los archivos. Si no está disponible, no habilitar ejecución local con acceso a carpetas de proyectos.
- La guía de desarrollo exige Node 24.22.1 o superior dentro de la serie 24. El README indica pnpm 11, mientras que el package.json consultado declara `pnpm@10.27.0`: discrepancia documental que conviene resolver antes de preparar un entorno de desarrollo.
- No se midió consumo de RAM/CPU ni rendimiento en el equipo Cybertron.

## 6. Privacidad y datos

La arquitectura publicada indica:
- Los chats de escritorio se guardan localmente en `opencode.db`; la documentación dice que esa base no tiene cifrado propio a nivel de aplicación.
- Los tokens OAuth se guardan en una bóveda local cifrada AES-GCM con clave protegida por el sistema operativo.
- Algunas credenciales locales, como ciertos tokens de API, pueden guardarse como archivos ordinarios.
- Sentry y PostHog son opcionales, pero la documentación advierte que los reportes de errores pueden contener texto sensible.
- Los proveedores de modelos y servicios MCP reciben los datos que se les envían y aplican sus propias condiciones.
- Fuente: https://github.com/different-ai/openwork/blob/dev/docs/security/openwork-architecture.md

## 7. Cadena de suministro y dependencias

- El repositorio usa Node 24 y pnpm; contiene aplicación Electron, servidor local, paquetes compartidos y dependencias nativas.
- El package.json del escritorio incluye Electron, electron-builder, better-sqlite3 y node-pty, entre otras dependencias.
- No se ejecutó instalación, auditoría de lockfile, análisis SCA, escaneo de secretos, revisión de workflows ni análisis de binarios.
- La existencia de firma publicada del instalador no sustituye la verificación de hash, certificado, origen y contenido por parte de Cybertron.

## 8. Matriz de decisión

| Criterio | Resultado documental |
|---|---|
| Upstream identificable | Favorable |
| Actividad y releases | Favorable |
| Licencia | MIT en núcleo; licencia EE en `ee/` |
| Política de vulnerabilidades | Existe |
| Permisos locales | Riesgo pendiente por issue abierto |
| Aislamiento fuerte en Windows | No acreditado; documentación de diseño excluye Windows |
| Privacidad local | Requiere configuración cuidadosa |
| Dependencias/binarios | Sin auditoría dinámica |
| Consumo en portátil Cybertron | Sin medir |
| Integración GitHub | No autorizada ni probada |

## 9. Decisión y condiciones para reconsiderarlo

**Estado final: CANDIDATO NO APROBADO para instalarlo y conectarlo a los repositorios de Cybertron en el portátil Windows actual.**

Reconsiderar únicamente cuando se cumpla todo lo siguiente:
1. El mantenedor confirme la corrección del issue #6906 y se identifique el commit/release que la contiene.
2. Se demuestre que el modo Force está soportado en la plataforma concreta o se use un host Linux aislado y compatible.
3. La versión exacta supere pruebas controladas de lectura/escritura dentro y fuera de la carpeta autorizada, incluyendo shell y herramientas alternativas.
4. Se verifiquen firma, certificado, hashes, dependencias, workflows y configuración del instalador.
5. Se mida consumo en el equipo de destino y se revise la política de datos del proveedor del modelo.
6. La primera conexión, si se aprueba después, sea solo lectura y limitada a un repositorio público de prueba. Sin repositorios privados, ARTEX ni permisos de escritura.

## 10. Límites de esta evaluación

Esta es una revisión documental. No demuestra que OpenWork contenga malware ni que esté libre de él. No se ejecutaron pruebas dinámicas, análisis de binarios, SAST, SCA ni pruebas de penetración. No se modificó ningún repositorio upstream ni se conectó OpenWork a GitHub.

## Fuentes primarias

- https://github.com/different-ai/openwork
- https://github.com/different-ai/openwork/releases
- https://github.com/different-ai/openwork/security/policy
- https://github.com/different-ai/openwork/issues/6906
- https://github.com/different-ai/openwork/tree/dev/docs/features/sandbox-tools
- https://github.com/different-ai/openwork/blob/dev/docs/security/openwork-architecture.md
- https://github.com/different-ai/openwork/blob/dev/ee/LICENSE
