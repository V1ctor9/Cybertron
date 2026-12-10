from __future__ import annotations

import argparse
import base64
import os
import re
import sys
from pathlib import Path

from google import genai


DEFAULT_MODEL = "gemini-3.8-flash-tts"
DEFAULT_VOICE = "Leda"
DEFAULT_STYLE = (
    "Narración infantil en español latinoamericano, cálida, cercana y expresiva; "
    "ritmo pausado y claro, pronunciación natural, tono amable de cuentacuentos; "
    "transmite asombro y ternura sin exagerar ni sonar artificial."
)


def safe_name(value: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-._")
    return cleaned or "semillitas-audio"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Genera un WAV de narración con Gemini TTS desde un guion aprobado."
    )
    parser.add_argument("--input", required=True, help="Ruta a un guion .txt aprobado.")
    parser.add_argument("--output-dir", default="generated-audio")
    parser.add_argument("--output-name", help="Nombre del WAV de salida.")
    parser.add_argument("--model", default=os.getenv("GEMINI_TTS_MODEL", DEFAULT_MODEL))
    parser.add_argument("--voice", default=os.getenv("GEMINI_TTS_VOICE", DEFAULT_VOICE))
    parser.add_argument("--style", default=os.getenv("GEMINI_TTS_STYLE", DEFAULT_STYLE))
    args = parser.parse_args()

    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: falta el secreto GEMINI_API_KEY.", file=sys.stderr)
        return 2

    source = Path(args.input)
    if not source.is_file():
        print(f"ERROR: no existe el guion: {source}", file=sys.stderr)
        return 2

    transcript = source.read_text(encoding="utf-8-sig").strip()
    if not transcript:
        print("ERROR: el guion está vacío.", file=sys.stderr)
        return 2

    client = genai.Client(
        api_key=api_key,
        http_options={"api_version": "v1beta"},
    )

    interaction = client.interactions.create(
        model=args.model,
        input=[{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": transcript,
                "annotations": [{
                    "type": "speech_metadata",
                    "style": args.style,
                }],
            }],
        }],
        response_format={"type": "audio"},
        generation_config={
            "speech_config": [
                {"voice": args.voice},
            ],
        },
    )

    audio_data = getattr(getattr(interaction, "output_audio", None), "data", None)
    if not audio_data:
        print("ERROR: Gemini no devolvió datos de audio.", file=sys.stderr)
        return 1

    try:
        audio_bytes = base64.b64decode(audio_data, validate=True)
    except (ValueError, TypeError) as exc:
        print(f"ERROR: respuesta de audio Base64 no válida: {exc}", file=sys.stderr)
        return 1

    if len(audio_bytes) < 44 or audio_bytes[:4] != b"RIFF" or audio_bytes[8:12] != b"WAVE":
        print("ERROR: Gemini devolvió un archivo que no tiene cabecera WAV válida.", file=sys.stderr)
        return 1

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_name = safe_name(args.output_name or f"{source.stem}.wav")
    if not output_name.lower().endswith(".wav"):
        output_name += ".wav"
    destination = output_dir / output_name
    destination.write_bytes(audio_bytes)

    print(f"Audio WAV generado: {destination}")
    print(f"Modelo: {args.model} | Voz: {args.voice}")
    print(f"Tamaño: {len(audio_bytes)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
