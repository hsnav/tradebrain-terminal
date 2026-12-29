@echo off
setlocal
cd /d %~dp0
where python >nul 2>nul
if errorlevel 1 (
  echo Python not found. Install Python 3.11+ from https://www.python.org/downloads/
  echo Tick "Add python.exe to PATH" during install, then double-click this again.
  pause
  exit /b 1
)
echo Starting TradeBrain Terminal backend on http://127.0.0.1:8765
echo Opening the terminal in your browser in 2 seconds...
start "" /min cmd /c "timeout /t 2 >nul && start http://127.0.0.1:8765"
cd backend
:loop
python server.py
if %errorlevel%==42 goto loop
if %errorlevel% neq 0 pause
