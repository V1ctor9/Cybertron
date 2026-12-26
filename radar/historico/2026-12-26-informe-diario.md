# Radar Tecnológico Cybertron — 26 de diciembre de 2026

**Corte:** 08:52, America/Bogota.  
**Tipo:** investigación documental y actualización de fichas.  
**Acciones externas:** no se instaló, descargó ni ejecutó software; no se modificaron cuentas ajenas, GitLab, CI/CD, despliegues ni publicaciones.

## A) Resumen ejecutivo

La nueva línea prioritaria Alfred aporta la mayor parte del avance de hoy. Se compararon modelos compactos de 135M a 600M parámetros y se verificó la identidad del repositorio correcto de OpenUltron. La versión publicada hoy es una pre-release Android, no una nueva versión estable de escritorio.

Shortlist de investigación para pruebas posteriores: Qwen3-0.6B y LFM2-350M como candidatos principales; SmolLM2-135M como línea base de tamaño/latencia; Gemma 3 270M queda en observación por términos de uso y falta de evidencia suficiente de herramientas en español. Ninguno ha sido descargado ni probado en el PC.

## B) Novedades verificadas

### 1. Modelos locales ultraligeros — Alfred

**Qwen3-0.6B GGUF**
- Fuente oficial: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- 0.6B parámetros, contexto 32.768, GGUF Q8_0 publicado; Apache-2.0.
- La model card declara soporte de más de 100 idiomas y capacidades de instrucciones y herramientas. Son afirmaciones del proveedor; calidad real en español y llamadas a herramientas deben probarse.
- Tamaño de cuantización exacto y RAM total no consolidados en esta revisión.
- Estado: DOCUMENTADO; PRESELECCIONADO para benchmark.

**LFM2-350M**
- Fuente oficial: https://huggingface.co/LiquidAI/LFM2-350M
- GGUF oficial: https://huggingface.co/LiquidAI/LFM2-350M-GGUF
- 354.483.968 parámetros, contexto 32.768, español entre los ocho idiomas soportados; LFM Open License v1.0.
- Liquid AI recomienda tareas acotadas, extracción, RAG y diálogo, pero no tareas intensivas en conocimiento ni programación. La ficha de proveedor declara inferencia CPU más rápida que Qwen3 de tamaño similar; no es medición del PC objetivo.
- Estado: DOCUMENTADO; PRESELECCIONADO para benchmark. Licencia requiere lectura de condiciones, no asumir licencia OSI.

**SmolLM2-135M GGUF**
- Fuente: https://huggingface.co/ggml-org/SmolLM2-135M-GGUF
- Q4_K_M: 101 MB; Q8_0: 145 MB; BF16: 271 MB.
- Apache-2.0. La familia está principalmente orientada a inglés; candidato de referencia mínima, no cerebro recomendado para español.
- Estado: DOCUMENTADO.

**SmolLM2-360M**
- Fuente: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- 360M parámetros, Apache-2.0; variantes GGUF comunitarias. Calidad en español debe medirse.
- Estado: DOCUMENTADO; candidato secundario.

**Gemma 3 270M**
- Fuente: https://huggingface.co/google/gemma-3-270m
- 270M parámetros; términos Gemma propios y acceso condicionado. Hay variante QAT; el checkpoint QAT publicado es sin cuantizar y requiere proceso de cuantización.
- Estado: EN OBSERVACIÓN; no priorizado por términos y evidencia insuficiente de tool calling en español.

### 2. Motores locales en Windows

- Ollama Windows: https://github.com/ollama/ollama/blob/main/docs/windows.mdx. Requisitos documentados: Windows 10 22H2 o posterior; 4 GB para el binario, espacio adicional para modelos. Se ejecuta en segundo plano, factor relevante para la RAM en reposo.
- llama.cpp: https://github.com/ggml-org/llama.cpp. Alternativa para GGUF, ejecución CPU y control de contexto/hilos. No se ejecutó ni midió en este equipo.
- Tamaño del archivo no equivale a RAM total: pesos + KV cache + contexto + runtime + framework/voz/HUD + Windows y procesos residentes.

### 3. OpenUltron — repositorio y versión correctos

- Repositorio de esta línea: https://github.com/codeWithNitish01/OpenUltron
- Documentación: https://codewithnitish01.github.io/OpenUltron/
- Existe un repositorio homónimo distinto, https://github.com/devexsolutions/openultron; no mezclar sus documentos ni requisitos.
- Requisitos declarados: Windows 10/11, Python 3.11–3.13, Node.js 22.22+, uv; Ollama opcional/recomendado. La guía de voz configura Qwen3.5 2B (~2 GB) como fallback, pero permite sustituirlo con OMNIROUTE_LOCAL_FALLBACK; el modelo de visión puede ser distinto mediante ULTRON_VISION_MODEL.
- La heurística de hardware y el modelo predeterminado no garantizan funcionamiento fluido en un equipo de 8 GB. No existen mediciones independientes de RAM idle/active en el PC del usuario.
- Telemetría: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/telemetry.md. Analítica externa PostHog es opcional y requiere consentimiento; la documentación dice que no recoge contenido de chats. Telemetría local de inferencia registra modelo, motor, tokens, latencia y coste en SQLite.
- Seguridad: https://github.com/codeWithNitish01/OpenUltron/blob/main/SECURITY.md. El alcance incluye servidor/HUD, enlace teléfono-PC, prompt injection, claves API, voz, imágenes y memoria.
- Releases: https://github.com/codeWithNitish01/OpenUltron/releases. El 26-12-2026 se publicó android-v1.0.7-test, pre-release Android; Android 11+, probado en emulador y no en teléfono real. No es release estable de Windows.
- Estado: identidad, requisitos y telemetría DOCUMENTADOS; consumo real, compatibilidad funcional y privacidad end-to-end NO VERIFICABLES sin auditoría y pruebas.

### 4. Otros proyectos Cybertron

- ICESat-2 ATL08: la documentación NSIDC consultada sigue confirmando recorte por polígono, fecha y variables mediante Harmony. No se consultó cobertura real de La Lindosa/Cerro Azul. https://nsidc.org/data/user-resources/help-center/what-subsetting-and-reformatting-services-are-available-icesat-2-data
- OpenHands SDK: release v1.73.1 publicada el 18-12-2026; correcciones de seguridad/MCP y eventos. https://github.com/OpenHands/software-agent-sdk/releases
- No se identificó una nueva evidencia primaria que cambie el estado de Atlas, Materials, Ojo de Dios, UAP, YouTube o contratación pública respecto al informe anterior. No repetir hallazgos sin novedad.

## C) Avance del siguiente paso pendiente

**Alfred:** la ficha acumulativa de GitHub se amplió con la shortlist y auditoría OpenUltron. Falta identificar CPU exacta y Windows build, luego diseñar benchmark común en español. No descargar modelos hasta autorización.

**Geoespacial:** Harmony permite subsetting ATL08, pero la cobertura de los polígonos de estudio no está consultada. Pendiente preparar polígono general no sensible y revisar trayectorias/fechas.

**AI Manager:** OpenHands SDK sigue preseleccionado; auditoría de licencia, dependencias, aislamiento y comparación con Alfred pendiente.

**Atlas:** identificar individualmente los nueve proyectos eólicos anunciados y separar capacidad anunciada, permisos, conexión, construcción y operación.

**Ojo de Dios:** FIRMS requiere MAP_KEY; no solicitada.

**Corporate Intelligence:** verificar si existe versión definitiva de la guía de IA para contratación estatal; el borrador no es norma definitiva.

**GitHub/CI/CD:** no se cambió ningún repositorio, rama, secreto, runner ni pipeline. GitLab no comprobado en esta ejecución.

**Canales YouTube, Materials, Research Center y UAP:** sin novedad verificada suficiente para actualizar el estado.

## D) Capacidad, cuotas y permisos

Comprobación 26-12-2026, 08:52 hora Colombia.

| Capacidad | Estado | Saldo/ventana | Siguiente acción |
|---|---|---|---|
| Búsqueda web | Ejecutable y usada | Disponible en esta ejecución | Investigación documental |
| GitHub conectado | Lectura y escritura autorizada en rama existente; escritura verificada para este archivo y ficha | No aplica | Leer de vuelta y verificar commits |
| GitLab | No verificable | Desconocido | No tocar |
| ChatGPT/OpenAI | Herramientas web y GitHub observadas; cuota personal NO VERIFICABLE | Saldo y reinicio desconocidos | No consumir créditos para probar |
| Codex, imagen, voz y vídeo | No verificable | Desconocido | No probar saldo |
| NASA Earthdata | Documentación pública disponible | Cuenta/operación no comprobada | Consulta de cobertura pendiente |
| NASA FIRMS | Bloqueado por credencial/autorización | MAP_KEY no solicitada | Usuario decide |
| Equipo Windows 10/8 GB | No verificable | CPU y build desconocidos | Identificar CPU/build antes de pruebas |

No asumir cuota ilimitada por ausencia de error. Trabajo documental y planificación de pruebas pueden avanzar sin créditos multimedia.

## E) Tareas priorizadas

1. **P1 Alfred — inventario del PC.** Responsable: usuario para consultar CPU exacta y Windows build; asistente prepara protocolo. Requisito: no instalar nada. Resultado: matriz de compatibilidad.
2. **P2 Alfred — benchmark reproducible.** Responsable: asistente documental para preparar corpus y criterios; usuario autoriza posteriormente descargas/ejecución. Medir RAM idle/active, tokens/s, primer token, estabilidad, JSON, español y tools.
3. **P3 OpenUltron — auditoría de seguridad y módulos opcionales.** Responsable: asistente documental. Revisar acceso a archivos, HUD/servidor, micrófono/cámara, STT/TTS, proveedores, telemetría, prompt injection y permisos.
4. **P4 Geoespacial — cobertura ATL08.** Responsable: asistente documental; requiere polígono general no sensible y autorización antes de descargar/procesar.
5. **P5 Atlas — ficha individual de proyectos eólicos.** Responsable: asistente documental; no contactar promotores.
6. **P6 GitHub/GitLab — auditoría de seguridad.** Responsable: asistente en lectura/documentación; usuario para cambios. No tocar CI/CD.
7. **P7 FIRMS.** MAP_KEY no solicitada; bloqueado hasta decisión del usuario.

## F) Decisiones y restricciones

No se instalaron, descargaron ni ejecutaron modelos o frameworks. No se solicitó MAP_KEY. No se modificó GitLab ni configuración CI/CD. No se publicó ni programó contenido. La autorización para almacenar este informe en la rama research/catalogo-open-source se aplicó exclusivamente a documentación de Radar y fichas de área.

## Registro de almacenamiento

Archivo diario: radar/historico/2026-12-26-informe-diario.md.  
Ficha actualizada: radar/areas/alfred-openultron-modelos-locales.md.  
Índice y cronología: radar/README.md y radar/historico/recuperacion-2026-12-02_25.md.

El almacenamiento solo se declara completado tras lectura de vuelta, URL y SHA de commit verificados.
