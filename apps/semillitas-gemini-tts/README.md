# Semillitas de la Biblia — Gemini Cloud TTS

Generador de narración en la nube para los guiones aprobados de Semillitas. Usa la Gemini Developer API; no instala Piper ni requiere que el PC del usuario permanezca encendido.

## Configuración

1. Crea una clave en [Google AI Studio](https://aistudio.google.com/api-keys).
2. En GitHub, abre **Settings → Secrets and variables → Actions → New repository secret**.
3. Crea el secreto con el nombre exacto `GEMINI_API_KEY` y pega allí la clave.
4. No pegues la clave en ChatGPT, en archivos del repositorio, en incidencias ni en commits.

El nivel gratuito publicado por Google incluye generación TTS sin coste para los modelos compatibles. Tiene límites de uso sujetos a cambios. En el nivel gratuito Google indica que el contenido puede utilizarse para mejorar sus productos; no envíes datos personales, privados o sensibles a esta API.

## Voz inicial

- Modelo: `gemini-3.8-flash-tts`.
- Voz: `Leda` (descrita por Google como “Youthful”).
- Estilo: narración infantil cálida, clara, pausada y expresiva en español latinoamericano.

La voz y el estilo son valores iniciales para la primera prueba; se pueden ajustar después de escuchar una muestra. El idioma se detecta automáticamente a partir del guion.

## Flujo automatizado

1. Solo se procesan archivos de texto aprobados que se incorporen a `semillitas/approved/` con extensión `.txt`.
2. Al subir o actualizar uno de esos archivos, GitHub Actions ejecuta el generador en un runner cloud temporal.
3. La acción llama a Gemini usando el secreto `GEMINI_API_KEY`.
4. El WAV generado se publica como artefacto descargable de esa ejecución durante 7 días.

No hace falta alojar un servidor permanente ni mantener el ordenador encendido. El runner no es un servicio 24/7: se inicia cuando llega el guion aprobado y termina al completar la generación.

## Ejecución manual

En GitHub: **Actions → Semillitas — Gemini Cloud TTS → Run workflow**. Indica la ruta de un archivo `.txt` dentro de `semillitas/approved/`.

## Prueba local opcional

Python 3.11 o superior:

```bash
python -m pip install -r apps/semillitas-gemini-tts/requirements.txt
export GEMINI_API_KEY="TU_CLAVE"
python apps/semillitas-gemini-tts/generate_tts.py --input semillitas/approved/episodio-001.txt
```

En PowerShell, establece la variable de entorno solo para la sesión:

```powershell
$env:GEMINI_API_KEY = "TU_CLAVE"
python apps/semillitas-gemini-tts/generate_tts.py --input semillitas/approved/episodio-001.txt
```

## Límites y privacidad

- El nivel gratuito tiene cuotas y límites que Google puede cambiar; no es una garantía de disponibilidad ilimitada.
- El nivel gratuito indica que el contenido puede utilizarse para mejorar productos de Google. Evita incluir datos personales o confidenciales.
- El audio queda como artefacto de GitHub Actions durante 7 días; descarga y archiva el WAV si se necesita conservarlo.
- Este flujo no publica vídeos ni accede a YouTube/HeyGen. Solo produce el WAV.
- No se incluye ninguna clave API en el código.
