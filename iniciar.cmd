@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
    echo Execute configurar.cmd primeiro.
    pause
    exit /b 1
)
title CULTURA ESG - Servidor local
echo CULTURA ESG - http://127.0.0.1:8765/
".venv\Scripts\python.exe" manage.py runserver 127.0.0.1:8765
pause
