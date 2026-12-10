from __future__ import annotations

import argparse
import os
import re
import sys
import wave
from pathlib import Path

from google import genai
from google.genai import types


DEFAULT_MODEL = "gemini-2.5-flash-preview-tts"
DEFAULT_VOICE = "Leda"
DEFAULT_LANGUAGE = "es-US"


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
    parser.add_argument("--language", default=os.getenv("GEMINI_TTS_LANGUAGE", DEFAULT_LANGUAGE))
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

    try:
        client = genai.Client(api_key=api_key)
        response = client.models.generate_content(
            model=args.model,
            contents=transcript,
            config=types.GenerateContentConfig(
                response_modalities=["AUDIO"],
                speech_config=types.SpeechConfig(
                    language_code=args.language,
                    voice_config=types.VoiceConfig(
                        prebuilt_voice_config=types.PrebuiltVoiceConfig(
                            voice_name=args.voice,
                        )
                    ),
                ),
            ),
        )
    except Exception as exc:
        print(f"ERROR: falló la solicitud a Gemini TTS: {exc}", file=sys.stderr)
        return 1

    audio_data = None
    for candidate in response.candidates or []:
        for part in candidate.content.parts or []:
            if part.inline_data and part.inline_data.data:
                audio_data = part.inline_data.data
                break
        if audio_data:
            break

    if not audio_data:
        print("ERROR: Gemini no devolvió datos de audio.", file=sys.stderr)
        return 1

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    output_name = safe_name(args.output_name or f"{source.stem}.wav")
    if not output_name.lower().endswith(".wav"):
        output_name += ".wav"
    destination = output_dir / output_name

    try:
        # Gemini 2.5 Flash TTS returns raw 24 kHz, 16-bit, mono PCM.
        with wave.open(str(destination), "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(24000)
            wav_file.writeframes(audio_data)
    except (wave.Error, OSError) as exc:
        print(f"ERROR: no se pudo escribir el WAV: {exc}", file=sys.stderr)
        return 1

    if destination.stat().st_size <= 44:
        destination.unlink(missing_ok=True)
        print("ERROR: el WAV generado está vacío o incompleto.", file=sys.stderr)
        return 1

    print(f"Audio WAV generado: {destination}")
    print(f"Modelo: {args.model} | Voz: {args.voice} | Idioma: {args.language}")
    print(f"Tamaño: {destination.stat().st_size} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
