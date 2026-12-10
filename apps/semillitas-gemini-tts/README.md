# Semillitas de la Biblia — Gemini Cloud TTS

Generador de narración en la nube para los guiones aprobados de Semillitas. Usa la Gemini Developer API; no instala Piper ni requiere que el PC del usuario permanezca encendido.

## Configuración

1. Crea una clave en [Google AI Studio](https://aistudio.google.com/api-keys).
2. En GitHub, abre **Settings → Secrets and variables → Actions → New repository secret**.
3. Crea el secreto con el nombre exacto `GEMINI_API_KEY` y pega allí la clave.
4. No pegues la clave en ChatGPT, en archivos del repositorio, en incidencias ni en commits.

Google indica que los proyectos elegibles pueden usar la capa gratuita de Gemini API sin configurar facturación. La disponibilidad de la capa gratuita depende del proyecto y puede variar. **Si AI Studio muestra que la capa gratuita no está disponible, detente: no añadas tarjeta ni actives facturación para este flujo.**

Para el modelo TTS elegido, Google publica uso sin coste en la capa gratuita, sujeto a cuotas y límites. Google también indica que el contenido enviado en la capa gratuita puede utilizarse para mejorar sus productos. Envía únicamente guiones públicos/no sensibles; no incluyas datos personales ni confidenciales. Consulta la página de precios vigente antes de cualquier cambio.

## Voz inicial

- Modelo: `gemini-2.5-flash-preview-tts`.
- Voz: `Leda`.
- Idioma solicitado: `es-US` (español de Estados Unidos; la pronunciación debe revisarse escuchando la muestra).
- Salida: WAV, PCM mono, 24 kHz, 16 bits.

La voz y el idioma son valores iniciales para la primera prueba. No se considera validada la calidad del español latinoamericano hasta escuchar el audio real.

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

- La capa gratuita tiene cuotas y límites que Google puede cambiar; no garantiza disponibilidad ilimitada.
- La elegibilidad de la capa gratuita depende del proyecto. Si exige facturación o tarjeta, no continúes con este procedimiento.
- Google indica que el contenido de la capa gratuita puede utilizarse para mejorar sus productos. No envíes datos personales ni confidenciales.
- El audio queda como artefacto de GitHub Actions durante 7 días; descarga y archiva el WAV si se necesita conservarlo.
- Este flujo no publica vídeos ni accede a YouTube/HeyGen. Solo produce el WAV.
- ChatGPT no recibe ni almacena la clave API. GitHub Actions la lee desde el secreto configurado por el propietario del repositorio.
- No se incluye ninguna clave API en el código.
