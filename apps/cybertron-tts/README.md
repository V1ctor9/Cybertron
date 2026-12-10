# Cybertron TTS — motor local 0.2

Motor neuronal local de texto a voz para Cybertron y Semillitas de la Biblia. Esta versión reemplaza la reproducción del navegador por Piper, expone una API HTTP protegida y genera archivos WAV descargables.

## Componentes

- Motor: Piper TTS (ejecutable independiente).
- Modelo inicial: `es_MX-ald-medium`, español mexicano, calidad medium, una voz.
- Licencia del modelo: su `MODEL_CARD` identifica el conjunto de datos como Unlicense. Revisa la ficha original antes de redistribuir.
- API: FastAPI, `POST /v1/audio/speech`, `GET /v1/voices`, `GET /health`.
- Salida: WAV PCM.
- Interfaz: navegador local servido por FastAPI.
- Protección: clave Bearer, límite de texto, tiempo máximo, una síntesis simultánea y escucha solo en `127.0.0.1`.
- Hardware: CPU; no necesita GPU. La primera ejecución descarga Piper y un modelo de voz de aproximadamente 63 MB, además de dependencias.

## Requisitos

- Windows 10/11 de 64 bits.
- Python 3.11 o 3.12.
- Conexión a Internet durante la instalación y descarga inicial.
- Espacio libre para Python, ONNX Runtime, Piper y el modelo.

## Instalación en Windows

Desde PowerShell, entra en esta carpeta y ejecuta:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup_windows.ps1
```

El script instala dependencias en `.venv`, descarga `es_MX-ald-medium` en `models/` y crea `.env` con una clave aleatoria. La clave se genera en el equipo y no debe publicarse ni compartirse.

Inicia el motor:

```powershell
.\run_windows.ps1
```

Abre `http://127.0.0.1:8000`. Copia la clave de `.env` en el campo de la interfaz. El servidor escucha únicamente en loopback; no lo expongas a Internet ni cambies el host a `0.0.0.0` sin añadir autenticación y controles de red adecuados.

## API para OpenCode, Codex y automatizaciones

```http
POST http://127.0.0.1:8000/v1/audio/speech
Authorization: Bearer TU_CLAVE
Content-Type: application/json

{"input":"Hola. Esta es una prueba de voz de Cybertron."}
```

Ejemplo PowerShell:

```powershell
$headers = @{ Authorization = "Bearer TU_CLAVE" }
$body = @{ input = "Hola. Esta es una prueba de voz de Cybertron." } | ConvertTo-Json
Invoke-WebRequest -Uri "http://127.0.0.1:8000/v1/audio/speech" -Method Post -Headers $headers -ContentType "application/json" -Body $body -OutFile "prueba.wav"
```

`GET /v1/voices` devuelve el modelo configurado. `GET /health` informa si ejecutable, modelo y clave están configurados.

## Configuración

Variables en `.env`:

- `PIPER_BIN`: ruta del ejecutable Piper.
- `PIPER_MODEL`: ruta al modelo `.onnx`.
- `CYBERTRON_TTS_API_KEY`: clave Bearer secreta.
- `MAX_TEXT_CHARS`: máximo de caracteres por petición (12.000 por defecto).
- `SYNTHESIS_TIMEOUT_SECONDS`: timeout de síntesis (240 segundos).
- `TTS_OUTPUT_DIR`: directorio temporal de WAV.

No subas `.env`, modelos, audios generados, `.venv` ni claves al repositorio. El `.gitignore` de esta carpeta excluye estos elementos.

## Licencias

El paquete oficial `piper-tts` se distribuye bajo GPL-3.0; el servicio lo invoca como proceso externo. Cada modelo de voz tiene su propia licencia y ficha de datos. El modelo inicial `es_MX-ald-medium` indica Unlicense para su conjunto de datos. Antes de redistribuir binarios/modelos o publicar un servicio, revisa las licencias vigentes y obligaciones de avisos.

## Límites de esta versión

- Una sola voz configurada por instancia; no hay selector multivoz todavía.
- WAV es el formato de salida; MP3 no está implementado.
- No hay clonación de voz, entrenamiento, emociones avanzadas ni editor de pronunciación.
- El servicio funciona en el PC que ejecuta Piper; todavía no está desplegado en la nube.
- No se ha instalado ni ejecutado en el PC del usuario desde este cambio. El código y scripts están en GitHub, pero la prueba real de audio requiere ejecutar la instalación y generar un WAV.

## Seguridad y operación

La clave es obligatoria para las rutas de síntesis y voces. El servidor escucha en `127.0.0.1`, limita peticiones a una generación simultánea y borra el WAV temporal después de transmitirlo. Si el proceso se interrumpe, revisa el directorio `generated/` ocasionalmente. No publiques `.env` ni cambies el host para permitir conexiones externas sin una revisión de seguridad.
