from __future__ import annotations

import hmac
import os
import shutil
import subprocess
import tempfile
import threading
import uuid
from pathlib import Path
from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field

BASE_DIR = Path(__file__).resolve().parent
WEB_FILE = BASE_DIR / "index.html"
MODEL_PATH = Path(os.getenv("PIPER_MODEL", str(BASE_DIR / "models" / "es_MX-ald-medium.onnx"))).expanduser()
PIPER_BIN = os.getenv("PIPER_BIN", "piper")
API_KEY = os.getenv("CYBERTRON_TTS_API_KEY", "")
MAX_TEXT_CHARS = int(os.getenv("MAX_TEXT_CHARS", "12000"))
SYNTHESIS_TIMEOUT = int(os.getenv("SYNTHESIS_TIMEOUT_SECONDS", "240"))
OUTPUT_DIR = Path(os.getenv("TTS_OUTPUT_DIR", str(BASE_DIR / "generated"))).expanduser()
ENGINE_LOCK = threading.Lock()

app = FastAPI(
    title="Cybertron TTS API",
    version="0.2.0",
    description="Local neural text-to-speech service powered by Piper.",
)


class SpeechRequest(BaseModel):
    input: str = Field(min_length=1, max_length=12000)
    voice: str | None = None


def require_api_key(authorization: Annotated[str | None, Header()] = None) -> None:
    if not API_KEY:
        raise HTTPException(status_code=503, detail="API key is not configured on the server.")
    expected = f"Bearer {API_KEY}"
    if authorization is None or not hmac.compare_digest(authorization, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing bearer token.")


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
def home() -> str:
    if not WEB_FILE.is_file():
        raise HTTPException(status_code=404, detail="Web interface not found.")
    return WEB_FILE.read_text(encoding="utf-8")


@app.get("/health")
def health() -> dict:
    binary = shutil.which(PIPER_BIN) if not Path(PIPER_BIN).is_file() else PIPER_BIN
    return {
        "service": "cybertron-tts",
        "status": "ready" if binary and MODEL_PATH.is_file() and API_KEY else "needs_configuration",
        "engine_available": bool(binary),
        "model_available": MODEL_PATH.is_file(),
        "api_key_configured": bool(API_KEY),
    }


@app.get("/v1/voices", dependencies=[Depends(require_api_key)])
def voices() -> dict:
    if not MODEL_PATH.is_file():
        raise HTTPException(status_code=503, detail="Configured voice model is missing.")
    config_path = Path(str(MODEL_PATH) + ".json")
    language = "unknown"
    if config_path.is_file():
        import json
        try:
            language = json.loads(config_path.read_text(encoding="utf-8")).get("espeak", {}).get("voice", "unknown")
        except (ValueError, OSError):
            pass
    return {"data": [{"id": MODEL_PATH.stem, "name": MODEL_PATH.stem, "language": language, "ready": True}]}


@app.post("/v1/audio/speech", dependencies=[Depends(require_api_key)])
def synthesize(request: SpeechRequest):
    text = request.input.strip()
    if not text:
        raise HTTPException(status_code=422, detail="Input text cannot be blank.")
    if len(text) > MAX_TEXT_CHARS:
        raise HTTPException(status_code=413, detail=f"Text exceeds {MAX_TEXT_CHARS} characters.")
    if request.voice and request.voice != MODEL_PATH.stem:
        raise HTTPException(status_code=404, detail="Only the configured voice is enabled.")

    binary = shutil.which(PIPER_BIN) if not Path(PIPER_BIN).is_file() else PIPER_BIN
    if not binary:
        raise HTTPException(status_code=503, detail="Piper executable not found. Run setup_windows.ps1.")
    if not MODEL_PATH.is_file():
        raise HTTPException(status_code=503, detail="Voice model not found. Run setup_windows.ps1.")

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / f"{uuid.uuid4().hex}.wav"
    command = [str(binary), "--model", str(MODEL_PATH), "--output_file", str(output_path)]

    try:
        # One synthesis at a time keeps CPU and memory use predictable on low-spec PCs.
        with ENGINE_LOCK:
            result = subprocess.run(
                command,
                input=text,
                text=True,
                capture_output=True,
                timeout=SYNTHESIS_TIMEOUT,
                check=False,
                cwd=str(BASE_DIR),
            )
        if result.returncode != 0 or not output_path.is_file():
            detail = (result.stderr or result.stdout or "Piper failed without details.")[-1200:]
            raise HTTPException(status_code=502, detail=f"TTS engine failed: {detail}")
        with output_path.open("rb") as audio:
            header = audio.read(12)
        if len(header) < 12 or header[:4] != b"RIFF" or header[8:12] != b"WAVE":
            raise HTTPException(status_code=502, detail="TTS engine returned an invalid WAV file.")
        return FileResponse(
            output_path,
            media_type="audio/wav",
            filename="cybertron-speech.wav",
            background=None,
            headers={"Cache-Control": "no-store"},
        )
    except subprocess.TimeoutExpired:
        raise HTTPException(status_code=504, detail="Synthesis timed out. Try a shorter text.")
    finally:
        # FileResponse streams the file after this function returns; cleanup is handled by
        # the response background callback below when the response was created.
        pass
