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