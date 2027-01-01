# Alfred — OpenUltron y modelos locales ultraligeros

Corte: 25-12-2026. Equipo objetivo: Windows 10, 8 GB RAM e Intel integrada; CPU exacta pendiente. Investigación documental; nada instalado, descargado ni ejecutado.

## 1. OpenUltron: repositorio y requisitos
- Repositorio: https://github.com/codeWithNitish01/OpenUltron
- Documentación: https://codewithnitish01.github.io/OpenUltron/
- Instalación: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/getting-started/installation.md
- Guía voz/asistente PC: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/getting-started/voice-assistant.md
- Guía Windows nativo: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/getting-started/windows-native.md

La documentación declara Windows 10/11, Python 3.11–3.13, Node 22+ para HUD, uv y Ollama opcional para inferencia local. Algunas extensiones nativas requieren Rust y herramientas de compilación. No es un ejecutable mínimo.

El manual muestra Qwen3 0.6B como opción manual y la guía de voz usa Qwen3.5 2B como fallback. Permite configurar otro modelo local mediante OMNIROUTE_LOCAL_FALLBACK.

No se encontraron mediciones independientes reproducibles de RAM en reposo/activo para el equipo objetivo. El tamaño del archivo del modelo no representa la RAM total: hay que sumar pesos, caché KV, contexto, runtime, voz/HUD y sistema operativo.

## 2. Candidatos de modelos

| Modelo | Parámetros | Tamaños GGUF consultados | Licencia/notas |
|---|---:|---|---|
| [LFM2.5-350M GGUF](https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF) | 350M | Q4_0 219 MB; Q4_K_M 229 MB; Q5_K_M 260 MB; Q8_0 379 MB; BF16 711 MB | LFM Open License v1.0; revisar condiciones |
| [Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B) | 0.8B | Conversión GGUF comunitaria; Q4_0 aprox. 563 MB | Apache 2.0; contexto nativo declarado 262,144; orientado también a prototipado/desarrollo |
| [Qwen3-0.6B GGUF](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF) | 0.6B | Q4_K_M aprox. 484 MB en conversión consultada | Apache 2.0; contexto 32,768 |
| [SmolLM2-360M](https://huggingface.co/HuggingFaceTB/SmolLM2-360M) | 360M | Q4_K_M comunitario aprox. 271 MB | Apache 2.0; principalmente inglés |
| [SmolLM2-135M](https://huggingface.co/HuggingFaceTB/SmolLM2-135M) | 135M | variante pequeña | Principalmente inglés; seguimiento de instrucciones limitado en la evaluación documental |

Fuentes:
- LFM2.5 original: https://huggingface.co/LiquidAI/LFM2.5-350M
- GGUF Qwen3.5: https://huggingface.co/ggml-org/Qwen3.5-0.8B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama Windows: https://github.com/ollama/ollama/blob/main/docs/windows.mdx
- Ollama FAQ: https://github.com/ollama/ollama/blob/main/docs/faq.mdx

La ficha LFM2.5 declara 350M parámetros, contexto 32,768 y español entre sus idiomas. Las velocidades publicadas corresponden a hardware específico y no predicen el rendimiento del PC del usuario.

## 3. Shortlist provisional, no recomendación final
1. Qwen3.5-0.8B: evaluar por cobertura multilingüe e instrucciones; comprobar runtime y riesgo de loops en modo thinking.
2. LFM2.5-350M: candidato pequeño para clasificación, comandos y tareas acotadas; no asumir que orquesta agentes complejos.
3. Qwen3-0.6B: referencia compacta adicional.
4. SmolLM2-360M: alternativa ligera con limitación de idioma.

Ninguno está instalado ni probado en el PC.

## 4. Qué falta
- Identificar CPU exacta y versión/build de Windows mediante Administrador de tareas y winver.
- Comprobar builds compatibles con Windows y arquitectura CPU.
- Preparar pruebas iguales en español: extracción, clasificación, resumen, instrucciones, JSON y llamadas a herramientas.
- Medir RAM total en reposo e inferencia, velocidad, estabilidad y errores.
- Probar contexto corto primero; no perseguir contexto máximo en un PC de 8 GB.
- Verificar licencia y compatibilidad exacta con OpenUltron/Ollama/llama.cpp.
- Auditar dependencias, voz, navegador, control de escritorio, memoria, telemetría y proveedores externos.

## 5. Decisión de seguridad
No ejecutar instaladores ni comandos de instalación. No descargar modelos ni clonar OpenUltron. Alfred debe pedir aprobación para acciones externas o destructivas y no depender de un modelo diminuto como única barrera de seguridad.

## 6. Auditoría ampliada de OpenUltron (25-12-2026)

Repositorio tercero confirmado: https://github.com/codeWithNitish01/OpenUltron. README y pyproject declaran Apache-2.0; el proyecto se presenta como derivado de Stanford OpenJarvis. El paquete Python se llama OpenJarvis y el estado de desarrollo declarado en pyproject es Alpha.

### Windows 10 y dependencias
La guía de Windows nativo declara Windows 10 1809+ / Windows 11, Python 3.11–3.13, Git, uv, Rust y Visual Studio Build Tools con C++ para compilar la extensión nativa. Presupuesta aproximadamente 5 GB libres. Node.js 22+ es necesario para HUD y algunas integraciones. La aplicación de escritorio depende de un backend separado; no es una aplicación mínima autocontenida.

Fuentes:
- https://codewithnitish01.github.io/OpenUltron/getting-started/windows-native/
- https://github.com/codeWithNitish01/OpenUltron/blob/main/pyproject.toml
- https://codewithnitish01.github.io/OpenUltron/getting-started/installation/

### Selección de modelo
La guía actual recomienda Qwen3.5 2B para equipos con 5–14 GB RAM sin VRAM reportada (descarga estimada ~1.1 GB). La heurística de memoria útil es (RAM total − 4 GB) × 0.8; para 8 GB produce 3.2 GB útiles y elige el tier 2B. Es una recomendación automática del framework, no una prueba ni garantía de que quede suficiente RAM para Windows, voz, HUD y otros procesos.

La guía de voz configura Qwen3.5 2B como fallback, pero documenta `OMNIROUTE_LOCAL_FALLBACK` y la selección del modelo local; por tanto, el LLM puede sustituirse si el backend elegido soporta el modelo. Debe comprobarse compatibilidad de chat template y herramientas. El modelo de visión `ULTRON_VISION_MODEL` puede ser distinto.

Fuentes:
- https://codewithnitish01.github.io/OpenUltron/getting-started/installation/
- https://codewithnitish01.github.io/OpenUltron/getting-started/voice-assistant/
- https://codewithnitish01.github.io/OpenUltron/user-guide/troubleshooting/

### Memoria, voz y privacidad
- SQLite/FTS5 es la memoria predeterminada y no requiere extras.
- FAISS, ColBERT y BM25 son opcionales; ColBERT requiere PyTorch y puede ser pesado.
- El proyecto documenta wake word y STT local mediante openWakeWord/faster-whisper. El audio del micrófono se procesa localmente; la frase posterior a la palabra de activación se entrega como texto al servidor local.
- La voz privada puede usar TTS local de Windows. Integraciones de proveedores cloud pueden sacar texto/datos del equipo.
- Analítica externa PostHog está desactivada por defecto y requiere consentimiento explícito; la documentación dice que no envía contenido de chats. Telemetría de inferencia local está activada por defecto y registra modelo, motor, tokens, latencia y coste en SQLite. Son configuraciones separadas.
- No hay mediciones independientes de RAM en reposo/activo para el PC objetivo.

Fuentes:
- https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/telemetry.md
- https://codewithnitish01.github.io/OpenUltron/getting-started/configuration/
- https://codewithnitish01.github.io/OpenUltron/api-reference/ultron/ultron_desktop/

### Estado
OpenUltron: repositorio, licencia, arquitectura y requisitos DOCUMENTADOS. Ligereza real en 8 GB y consumo en reposo/activo NO VERIFICABLES. No instalar ni descargar sin autorización.


## 7. Revisión diaria y shortlist ampliada (26-12-2026)

### Modelos compactos adicionales

| Modelo | Parámetros | Formato/tamaño confirmado | Idiomas y uso | Licencia/limitación |
|---|---:|---|---|---|
| [Qwen3-0.6B GGUF](https://huggingface.co/Qwen/Qwen3-0.6B-GGUF) | 0.6B | GGUF Q8_0 publicado; tamaño exacto no consolidado en esta revisión | Contexto 32,768; model card declara 100+ idiomas, instrucciones multilingües y herramientas; calidad real en español pendiente | Apache-2.0 |
| [LFM2-350M](https://huggingface.co/LiquidAI/LFM2-350M) | 354,483,968 | Safetensors oficial; [GGUF](https://huggingface.co/LiquidAI/LFM2-350M-GGUF) oficial | Contexto 32,768; español soportado; ficha recomienda tareas acotadas, extracción, RAG y diálogo; no recomienda conocimiento intensivo ni programación | LFM Open License v1.0; no asumir OSI |
| [SmolLM2-135M GGUF](https://huggingface.co/ggml-org/SmolLM2-135M-GGUF) | 135M | Q4_K_M 101 MB; Q8_0 145 MB; BF16 271 MB | Muy pequeño; familia orientada principalmente a inglés; no candidato principal para Alfred en español | Apache-2.0 |
| [SmolLM2-360M](https://huggingface.co/HuggingFaceTB/SmolLM2-360M) | 360M | Safetensors; conversiones GGUF comunitarias | Instrucciones y tareas ligeras; inglés prioritario, español debe medirse | Apache-2.0 |
| [Gemma 3 270M](https://huggingface.co/google/gemma-3-270m) | 270M | Safetensors; variante QAT disponible, requiere cuantización | Modelo diminuto; evidencia insuficiente de tool calling robusto en español | Términos Gemma propios y acceso condicionado; no Apache/OSI |

Fuentes de modelos: model cards oficiales Qwen, Liquid AI, Hugging FaceTB y Google; ficha GGUF comunitaria ggml-org para SmolLM2-135M. Los tamaños son de artefactos concretos cuando se indica, no estimaciones de RAM total.

### Recomendación de investigación (no aprobación de uso)
1. Primeros candidatos para prueba controlada en español: Qwen3-0.6B Q4/Q8 y LFM2-350M GGUF.
2. SmolLM2-135M sirve como línea base de latencia/tamaño, no como cerebro principal.
3. Gemma 3 270M queda en observación por sus términos de uso y falta de evidencia de herramientas.
4. No confundir tamaño del archivo con memoria de ejecución. RAM total = pesos cargados + caché KV + contexto + runtime + memoria de OpenUltron + Windows y procesos residentes.

No se encontró una medición reproducible de tokens/s o RAM en el hardware del usuario. No se asignan velocidades estimadas como si fueran medidas.

### Motor de inferencia
- [Ollama para Windows](https://github.com/ollama/ollama/blob/main/docs/windows.mdx): documentación declara Windows 10 22H2 o posterior y al menos 4 GB para el binario, aparte del espacio de modelos. Ejecuta servicio en segundo plano; esto importa para liberar RAM.
- [llama.cpp](https://github.com/ggml-org/llama.cpp): alternativa directa para GGUF y control de contexto/hilos; no se ejecutó ni midió en este PC.
- Para Alfred, evaluar primero llama.cpp en modo CLI bajo demanda frente a Ollama; cerrar proceso/servidor al terminar y verificar liberación de memoria. No configurar autoinicio.

### OpenUltron: identidad, versión y privacidad
- Repositorio correcto para esta línea: [codeWithNitish01/OpenUltron](https://github.com/codeWithNitish01/OpenUltron), el mismo que figura en la ficha previa de Cybertron.
- Existe otro proyecto homónimo [devexsolutions/openultron](https://github.com/devexsolutions/openultron); no mezclar documentación ni requisitos. Se excluye de esta auditoría.
- [Releases](https://github.com/codeWithNitish01/OpenUltron/releases): el 26-12-2026 se publicó android-v1.0.7-test, pre-release Android; no es una versión estable nueva de Windows. La página indica Android 11+ y pruebas en emulador, no en teléfono real.
- [Telemetría](https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/telemetry.md): analítica externa PostHog opcional, desactivada hasta consentimiento; la documentación dice que no recoge contenido de chats. Por separado, telemetría local de inferencia registra modelo, motor, tokens, latencia y coste en SQLite.
- [Seguridad](https://github.com/codeWithNitish01/OpenUltron/blob/main/SECURITY.md): el alcance contempla servidor local/HUD, enlace teléfono-PC, prompt injection, claves API, voz, imágenes de pantalla/cámara y memoria.
- La guía del repositorio indica Windows 10/11, Python 3.11–3.13, Node.js 22.22+, uv; Ollama es opcional/recomendado. El fallback de voz documentado usa Qwen3.5 2B (~2 GB), sustituible mediante OMNIROUTE_LOCAL_FALLBACK; el modelo de visión puede separarse mediante ULTRON_VISION_MODEL.
- Framework, HUD, voz, STT y navegador pueden superar la carga del propio modelo. No hay medición de RAM idle/active en el PC de 8 GB. Funcionamiento offline es posible usando backend local y omitiendo proveedores cloud, pero debe verificarse qué funciones concretas siguen disponibles.

### Pendientes técnicos
- Identificar CPU exacta y Windows build (Windows 10 22H2 es requisito documentado de Ollama).
- Preparar corpus fijo en español: seguir instrucciones, extraer datos, resumir, JSON estricto, clasificación, herramientas con esquema y resistencia a prompt injection.
- Comparar LFM2-350M, Qwen3-0.6B y SmolLM2-135M con mismo motor, cuantización comparable y contexto 2K/4K.
- Medir RAM en reposo/activo, tokens/s, tiempo al primer token, uso CPU y recuperación de RAM tras cerrar.
- Auditar permisos del servidor/HUD, APIs, acceso a archivos, micrófono, cámara, navegador, telemetría y proveedores.

**Estado al 26-12:** modelos y requisitos DOCUMENTADOS; shortlist PRESELECCIONADA; compatibilidad funcional, RAM y velocidad en el PC NO VERIFICABLES. Nada instalado, descargado ni ejecutado.


## 8. Actualización de revisión — Qwen3 GGUF, llama.cpp y OpenUltron (26-12-2026)

### Qwen3-0.6B GGUF
Model card oficial: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- 0,6B parámetros; contexto declarado 32.768.
- Artefacto Q8_0 de 639 MB.
- Licencia Apache-2.0.
- Model card declara soporte multilingüe (100+ idiomas) y capacidad de integración con herramientas; no equivale a benchmark en español ni garantiza tool calling robusto.
- No hay medición de RAM total, latencia o tokens/s en el PC objetivo.

### llama.cpp
Repositorio: https://github.com/ggml-org/llama.cpp
Releases: https://github.com/ggml-org/llama.cpp/releases
La página de releases consultada lista builds Windows x64 CPU y OpenVINO. Backend OpenVINO: https://github.com/ggml-org/llama.cpp/blob/master/docs/backend/OPENVINO.md. La compatibilidad concreta depende de la CPU Intel exacta y de las instrucciones disponibles.

### OpenUltron Windows
Guía Windows nativo: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/getting-started/windows-native.md
Declara Windows 10 1809+, Python 3.11–3.13, Git y aproximadamente 5 GB libres. Extensión nativa puede requerir Rust/Build Tools; Node se necesita para HUD y componentes relacionados. La selección de modelo local puede cambiarse mediante OMNIROUTE_LOCAL_FALLBACK, pero debe comprobarse chat template y soporte de herramientas.

Estado: DOCUMENTADO. No se instaló ni descargó nada. RAM en reposo/activo, velocidad y compatibilidad funcional en el PC NO VERIFICABLES.
 

## Actualización documental — LFM2.5-350M y OpenUltron (28-12-2026)

### LFM2.5-350M
- Model card: https://huggingface.co/LiquidAI/LFM2.5-350M
- GGUF: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF
- 350M parámetros; contexto declarado 32.768; español entre nueve idiomas declarados; formatos GGUF/llama.cpp, ONNX, MLX y OpenVINO.
- Liquid AI publica 313 tok/s en CPU AMD y 188 tok/s en Snapdragon Gen4; no extrapolar a la CPU Intel aún desconocida.
- Licencia indicada: LFM 1.0. La ficha no sustituye una prueba de calidad en español ni medición de RAM total.
- Incorporar LFM2.5-350M a shortlist, diferenciado de LFM2-350M previo. Estado DOCUMENTADO/PRESELECCIONADO.

### OpenUltron
- Release Android 1.0.8-test publicada 28-12-2026; incluye español, pero pruebas en teléfono real pendientes. No es versión Windows.
- Release escritorio Latest 1.1.0 (13-12-2026). Guía Windows nativo: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/getting-started/windows-native.md. Requisitos declarados: Windows 10 1809+, Python 3.11–3.13, Git y ~5 GB libres; instalador PowerShell y tarea programada opcional.
- Incidencia #226 del 24-12 documentó enlaces a instaladores Windows inexistentes en la release; la corrección cambió el enlace a instrucciones. La página de descargas aún enumera instaladores, inconsistencia pendiente de verificar antes de cualquier instalación.
- Telemetría: https://github.com/codeWithNitish01/OpenUltron/blob/main/docs/telemetry.md. Analítica externa opcional, off por defecto salvo consentimiento; UUID de instalación; no chat content; PostHog; retención documentada 365 días. Métricas locales y Savings Leaderboard son ajustes separados.
- No se midió RAM en reposo/activo ni se ejecutó el framework. No instalar/descargar sin autorización.

Shortlist vigente: Qwen3-0.6B GGUF (baseline), LFM2.5-350M (nuevo candidato), SmolLM2-135M (baseline pequeño con limitación de orientación inglesa). CPU exacta y benchmark local pendientes.


## Actualización documental — 29-12-2026

- OpenUltron: https://github.com/codeWithNitish01/OpenUltron/releases registra Android 1.0.11-test, publicada el 29-12-2026. Añade italiano y un icono; es pre-release Android probada en emulador, no actualización Windows ni validación en PC.
- Nuevo candidato de orquestación externo: https://github.com/KKKKhazix/agent-autoloop. README: https://github.com/KKKKhazix/agent-autoloop/blob/main/README.en.md. MIT, TypeScript, Windows/macOS/Linux, Node 24+, Git y agente CLI autenticado. Núcleo descrito como sin dependencias runtime, plugins de eventos/agentes/notificaciones y registro SQLite. Riesgos: requisito Node 24 y consumo de cuenta/modelo del CLI; sin medición en PC Cybertron. Estado PRESELECCIONADO, no validado.
- LFM2.5-350M GGUF: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF. Artefactos listados: Q4_0 219 MB; Q4_K_M 229 MB; Q5_K_M 260 MB; Q6_K 293 MB; Q8_0 379 MB; BF16/F16 711 MB. Model card declara 350M, contexto 32.768, español y licencia LFM 1.0. Los tamaños son archivos, no RAM total. Liquid publica 313 tok/s en CPU AMD, no extrapolable al PC del usuario.
- Shortlist: Qwen3-0.6B GGUF; LFM2-350M; LFM2.5-350M; SmolLM2-135M como baseline pequeño. CPU exacta y benchmark local siguen pendientes; nada instalado/descargado/ejecutado.


## Actualización documental — OpenUltron Android 1.0.12 y shortlist (30-12-2026)

- GitHub Releases publicó `android-v1.0.12-test` el 29-12-2026 16:11 UTC: https://github.com/codeWithNitish01/OpenUltron/releases/tag/android-v1.0.12-test. Añade chats guardados (crear/cambiar/renombrar/eliminar) y mejoras de alarmas. La propia release dice que fue probada en emulador, no en teléfono real; Pilot requiere Android 11+.
- El README principal consultado el 30-12 anuncia Android 1.0.12. Requisitos publicados para PC: Windows 10/11, Python 3.11–3.13 y Node.js 22.22+; Ollama opcional. El ejemplo de fallback local del README es Qwen3.5 2B (~2 GB), no apropiado como primera elección para el presupuesto de RAM de 8 GB; la configuración permite cambiarlo, pero no prueba compatibilidad de modelos ultrapequeños ni tool calling.
- Reauditoría necesaria: la revisión de persistencia/sincronización anterior se hizo sobre commit `a0a112fea928fd486051dd5a2f3d97886caa6201`. No extrapolar el comportamiento de chats adicionales ni la sincronización Android↔PC a la versión 1.0.12 sin comparar el código del nuevo tag. No se instaló ni probó la versión.
- LFM2.5-350M GGUF mantiene Q4_0 219 MB, Q4_K_M 229 MB, Q5_K_M 260 MB, Q6_K 293 MB, Q8_0 379 MB y BF16/F16 711 MB; el repositorio también diferencia QAD Q4_0 del Q4_0 post-training. Fuente: https://huggingface.co/LiquidAI/LFM2.5-350M-GGUF. La licencia declarada es LFM 1.0. La cifra del fabricante de 313 tok/s se refiere a CPU AMD, no al PC Intel desconocido.
- Shortlist: Qwen3-0.6B GGUF; LFM2.5-350M; SmolLM2-135M como baseline pequeño; SmolLM2-360M como comparador. SmolLM2 cards están orientadas a inglés y Apache-2.0; no asumir paridad de español. Gemma 3 270M usa licencia Gemma.
- llama.cpp sigue siendo alternativa GGUF/CPU. Ollama para Windows exige Windows 10 22H2 o posterior según su documentación: https://github.com/ollama/ollama/blob/main/docs/windows.mdx. La build del usuario no está confirmada.
- Estado: modelos/requisitos DOCUMENTADOS; rendimiento en español, RAM total, latencia, tools y compatibilidad PC NO VERIFICABLES. Nada descargado, instalado ni ejecutado. Siguiente paso: comparar tag 1.0.12 con la auditoría anterior y obtener CPU/build Windows.


## Actualización — OpenUltron iOS early y OpenCode/formatos de inferencia (31-12-2026)

- OpenUltron publicó el tag iOS early-access el 30-12-2026: https://github.com/codeWithNitish01/OpenUltron/releases/tag/ios-early. Requiere iOS 17+ y supporter key hasta el lanzamiento público. Es una pre-release, no una alternativa validada para Alfred.
- Android 1.0.12-test permanece como versión de prueba publicada el 29-12; el mantenedor indica pruebas en emulador, no en teléfono real. Reauditoría diferencial de persistencia/sync pendiente.
- La model card LFM2.5-350M lista además ONNX y OpenVINO, junto con GGUF/llama.cpp, MLX y formato nativo: https://huggingface.co/LiquidAI/LFM2.5-350M. OpenVINO es relevante para evaluar CPU/Intel integrada, pero no se ha probado aceleración en el equipo Cybertron.
- La ficha declara español, 350M y contexto 32.768. La medición publicada de 313 tok/s es en CPU AMD y no predice rendimiento Intel. Archivo de pesos no equivale a RAM total.
- Estado: documentado; rendimiento local, calidad de español, tool calling, RAM total y privacidad end-to-end pendientes. Nada descargado ni ejecutado.


## Actualización documental — llama.cpp v1.3.0 y Qwen3-0.6B GGUF (01-01-2027)

- Repositorio tercero llama.cpp: https://github.com/ggml-org/llama.cpp. Release estable v1.3.0 publicada 31-12-2026; release page: https://github.com/ggml-org/llama.cpp/releases. Incluye builds Windows x64 CPU y OpenVINO; esto no garantiza aceleración ni rendimiento en el PC Cybertron. Pre-release b13880 aparece el 01-01-2027; no se recomienda como base inicial de evaluación estable.
- Qwen3-0.6B fuente: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF. Conversión GGUF: https://huggingface.co/ggml-org/Qwen3-0.6B-GGUF. Tamaños publicados por la conversión: Q4_0 429 MB, Q8_0 805 MB, BF16/F16 1,51 GB. La ficha Qwen declara 0,6B parámetros; la ficha convertida muestra 0,8B en el resumen de metadata. Registrar discrepancia sin alterar el dato fuente. Apache-2.0 declarado por Qwen.
- No confundir tamaño de archivo con RAM total; siguen pendientes CPU exacta, memoria libre, caché KV, runtime y medición en equipo real.
- Estado: DOCUMENTADO; ninguna descarga, instalación ni prueba realizada.
