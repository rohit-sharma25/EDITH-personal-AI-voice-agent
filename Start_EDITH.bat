@echo off
title E.D.I.T.H. Local Assistant
echo Initializing E.D.I.T.H. Environment...

:: Navigate to the script's directory
cd /d "%~dp0"

:: Check if virtual environment exists
if not exist "venv\Scripts\python.exe" (
    echo Error: Virtual environment not found in venv
    pause
    exit /b 1
)

:: Run the python script
"venv\Scripts\python.exe" -u "run_edith.py"

pause
