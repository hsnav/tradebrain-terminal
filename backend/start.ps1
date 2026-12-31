Set-Location $PSScriptRoot
if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
  Write-Host "Python not found. Install Python 3.11+ from https://www.python.org/downloads/ (tick 'Add python.exe to PATH')."
  exit 1
}
Write-Host "Starting TradeBrain backend on http://127.0.0.1:8765 — keep this window open. Ctrl+C stops it."
# Round 218: update restart (code 42) ya crash par khud phir chalao —
# window band nahi hogi. Band karna ho toh window band karo / Ctrl+C.
while ($true) {
  python server.py
  if ($LASTEXITCODE -eq 0) { break }
  if ($LASTEXITCODE -eq 42) {
    Write-Host "TradeBrain is restarting itself with the new version..."
    continue
  }
  Write-Host "TradeBrain stopped unexpectedly (code $LASTEXITCODE). Starting again in 2 seconds..."
  Start-Sleep -Seconds 2
}
