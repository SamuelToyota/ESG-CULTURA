@echo off
cd /d "%~dp0"
where py >nul 2>nul
if errorlevel 1 (
    python scripts\bootstrap.py
) else (
    py -3.11 scripts\bootstrap.py
)
if errorlevel 1 (
    echo Nao foi possivel concluir a configuracao. Verifique o erro acima.
    pause
    exit /b 1
)
echo Configuracao concluida. Execute iniciar.cmd.
pause
