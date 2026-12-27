Set-Location $PSScriptRoot
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
  Write-Host "Python not found. Install Python 3.11+ from https://www.python.org/downloads/ (tick 'Add python.exe to PATH')."
  exit 1
}
Write-Host "Starting TradeBrain backend on http://127.0.0.1:8765 — keep this window open. Ctrl+C stops it."
python server.py
