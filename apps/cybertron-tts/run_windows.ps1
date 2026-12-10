$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if (-not (Test-Path ".venv\Scripts\python.exe")) { throw "Primero ejecuta .\setup_windows.ps1" }
if (-not (Test-Path ".env")) { throw "Falta .env. Ejecuta .\setup_windows.ps1" }

Get-Content ".env" | ForEach-Object {
  $line = $_.Trim()
  if ($line -and -not $line.StartsWith("#") -and $line.Contains("=")) {
    $parts = $line.Split("=", 2)
    [Environment]::SetEnvironmentVariable($parts[0].Trim(), $parts[1].Trim(), "Process")
  }
}

Write-Host "Cybertron TTS local: http://127.0.0.1:8000" -ForegroundColor Cyan
Write-Host "Solo accesible desde este PC. Pulsa Ctrl+C para detener." -ForegroundColor Yellow
& ".venv\Scripts\python.exe" -m uvicorn server:app --host 127.0.0.1 --port 8000
