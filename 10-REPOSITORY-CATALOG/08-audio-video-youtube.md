# Audio, vídeo y producción audiovisual

Candidatos para Semillitas de la Biblia y futuros canales. Verificar licencias de voces, modelos, música, imágenes y outputs antes de publicar o monetizar.

| Proyecto | Repositorio | Función |
|---|---|---|
| Whisper | https://github.com/openai/whisper | Transcripción y reconocimiento de voz |
| faster-whisper | https://github.com/SYSTRAN/faster-whisper | Inferencia optimizada de Whisper |
| Piper | https://github.com/OHF-Voice/piper1-gpl | Síntesis de voz local; revisar licencia de cada voz |
| Coqui TTS | https://github.com/coqui-ai/TTS | Síntesis de voz; revisar estado y licencias |
| FFmpeg | https://github.com/FFmpeg/FFmpeg | Procesamiento y montaje audiovisual |
| MoviePy | https://github.com/Zulko/moviepy | Edición de vídeo desde Python |
| Remotion | https://github.com/remotion-dev/remotion | Vídeo programático con React; revisar licencia/uso |
| ComfyUI | https://github.com/Comfy-Org/ComfyUI | Flujos de imagen generativa |
| AnimateDiff | https://github.com/guoyww/AnimateDiff | Investigación/generación de movimiento; revisar modelos y licencias |
| Stable Audio Open | https://github.com/Stability-AI/stable-audio-tools | Herramientas/modelos de audio; revisar términos del checkpoint |

## Flujo de producción a evaluar
1. Guion infantil en español.
2. Revisión bíblica, pedagógica y lingüística.
3. Storyboard y prompts visuales.
4. Generación de imágenes con modelos compatibles con uso comercial.
5. Voz infantil sintética con derechos y consentimiento/condiciones adecuados.
6. Montaje horizontal, subtítulos, música con licencia y control de calidad.
7. Revisión humana antes de subir a YouTube.

## Criterios especiales
- No imitar voces de menores ni personas reales sin consentimiento válido.
- Confirmar derechos comerciales de voces y recursos.
- Revisar políticas de YouTube para contenido infantil y material generado por IA.
- Guardar fuentes, licencias y versiones de los recursos usados en cada episodio.

## Radar 2026-12-02 — Concat (preseleccionado para Semillitas)

- **Upstream canónico:** https://github.com/jub0t/Concat. Los repositorios con nombres parecidos revisados apuntan a este upstream; no tratarlos como origen sin prueba.
- **Release:** v0.2.13, 27-11-2026; último commit de main consultado 02-12-2026: https://github.com/jub0t/Concat/commit/9316f6aafa4447379a74adfa592e261f61305578
- **Función:** editor audiovisual local con transcripción/subtítulos, edición por línea de tiempo, efectos, recorte, exportación y servidor MCP para que un agente cree proyectos, importe medios, edite y exporte.
- **Licencia:** AGPL-3.0-or-later. El uso comercial bajo AGPL no está prohibido, pero redistribución o servicio de red modificado implica obligaciones de código fuente; revisar cualquier licencia comercial alternativa directamente con el titular. No confundir la licencia del editor con las licencias individuales de los modelos y bibliotecas.
- **Dependencias/build:** Rust workspace, rust-version declarado 1.95; el README menciona 1.93+, discrepancia documental que debe resolverse. Cargo.lock presente. FFmpeg distribuido en builds se declara LGPL (sin componentes GPL/no-free según THIRD_PARTY_NOTICES); Whisper.cpp MIT; los modelos tienen licencias separadas.
- **Modelos:** se descargan bajo demanda, con SHA-256 verificado y manifiesto versionado. El manifiesto incluye licencias distintas (p. ej. GPL-3.0, Apache-2.0, MIT, BSD y CC-BY-4.0); revisar el modelo exacto antes de publicar o redistribuir. No existe una licencia única para todas las voces/pesos.
- **Privacidad/red:** el proyecto declara que no hay telemetría y que la red solo se usa al consultar actualizaciones o descargar modelos. El API remoto está desactivado por defecto; el MCP funciona por stdio. El servidor API no cifra el transporte y, si se enlaza fuera de 127.0.0.1, la documentación exige una capa TLS. MCP escribe por defecto bajo el home; CONCAT_MCP_ROOTS amplía las rutas permitidas. Preferir modo window explícito para evitar que el agente abra/guarde sobre el proyecto activo.
- **Hardware oficial:** mínimo 4 GB RAM, CPU 64-bit, GPU no obligatoria; recomendado 6 núcleos y 16 GB para timelines 4K/modelos grandes. Aplicación ~500 MB; modelos opcionales hasta ~2.8 GB por familia; Studio voice ~1.1 GB.
- **CI:** en el último commit consultado aparecen 10 jobs de compilación/pruebas/lint exitosos y cuatro checks omitidos; el check de firma de commit no certifica el binario. Release assets tienen digests SHA-256, pero no se verificó firma de código ni SBOM. Windows sigue sin firmar según CODE_SIGNING.md y puede mostrar SmartScreen/bloqueo de Smart App Control.
- **Costes:** editor y modelos disponibles sin cuota de API obligatoria; descarga consume almacenamiento y ancho de banda. No se verificó coste de modelos externos porque el flujo descrito es local.
- **Aplicación:** buen candidato para montaje 1080p y subtítulos de Semillitas; no genera por sí mismo ilustraciones ni guiones. Confirmar que la voz/modelo deseado tenga soporte español y derechos de publicación antes de adoptarlo.
- **Decisión:** **preseleccionado**, no validado ni aprobado. No instalar ni dar permisos MCP hasta revisar una versión fijada, rutas, modelo de voz y política de publicación.

## Nota de seguridad transversal — MCP STDIO

Concat expone integración MCP local. Antes de conectar el servidor a un cliente, tratar su entrada de configuración como ejecutable: usar versión fija, validar command/args, proteger el archivo MCP contra escritura no autorizada y limitar el proceso a una carpeta de trabajo sin secretos. El riesgo documentado por OX Security el 15-04-2026 afecta la frontera de lanzamiento de procesos en configuraciones STDIO cuando el atacante puede influir en ellas; no es una vulnerabilidad específica demostrada en Concat. Fuente: https://www.ox.security/blog/mcp-supply-chain-advisory-rce-vulnerabilities-across-the-ai-ecosystem/
