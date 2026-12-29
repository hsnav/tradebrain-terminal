@echo off
cd /d %~dp0
where python >nul 2>nul
if errorlevel 1 (
  echo Python not found. Install Python 3.11+ from https://www.python.org/downloads/
  echo Tick "Add python.exe to PATH" during install, then run this again.
  pause
  exit /b 1
)
echo Starting TradeBrain backend on http://127.0.0.1:8765
echo Keep this window open during market hours. Ctrl+C stops it.
:loop
python server.py
if %errorlevel%==42 goto loop
if %errorlevel% neq 0 pause
