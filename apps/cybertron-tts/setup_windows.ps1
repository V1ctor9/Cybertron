$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

Write-Host "Cybertron TTS - instalacion local" -ForegroundColor Cyan
$python = Get-Command python -ErrorAction SilentlyContinue
if (-not $python) { throw "Python no esta instalado. Instala Python 3.11 o 3.12 y vuelve a ejecutar este script." }

$version = & python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
if ($version -notin @("3.11", "3.12")) {
  throw "Se requiere Python 3.11 o 3.12. Version detectada: $version"
}

if (-not (Test-Path ".venv\Scripts\python.exe")) {
  python -m venv .venv
}
$py = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"

& $py -m pip install --upgrade pip
& $py -m pip install -r requirements.txt
# Piper is installed as a separate executable dependency; its own distribution is GPL-3.0.
& $py -m pip install piper-tts

New-Item -ItemType Directory -Force -Path "models","generated" | Out-Null
if (-not (Test-Path ".env")) {
  $secret = & $py -c "import secrets; print(secrets.token_urlsafe(40))"
  @"
PIPER_BIN=$PSScriptRoot\.venv\Scripts\piper.exe
PIPER_MODEL=$PSScriptRoot\models\es_MX-ald-medium.onnx
CYBERTRON_TTS_API_KEY=$secret
MAX_TEXT_CHARS=12000
SYNTHESIS_TIMEOUT_SECONDS=240
TTS_OUTPUT_DIR=$PSScriptRoot\generated
"@ | Set-Content -Encoding ASCII ".env"
  Write-Host "Se creo .env con una clave privada. No la compartas ni la subas a GitHub." -ForegroundColor Yellow
}

& $py -m piper.download_voices es_MX-ald-medium --download-dir "$PSScriptRoot\models"
if ($LASTEXITCODE -ne 0) { throw "No se pudo descargar la voz es_MX-ald-medium." }

Write-Host "Instalacion terminada. Ejecuta .\run_windows.ps1 para iniciar Cybertron TTS." -ForegroundColor Green
