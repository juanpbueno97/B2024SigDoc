@echo off
chcp 65001 >nul
title Servidor MkDocs - SigDocs

set "PROYECTO=D:\SigDocs\SigDocs"
set "CONFIG=%PROYECTO%\mkdocs.yml"

if not exist "%CONFIG%" (
    echo [ERROR] No se encontro mkdocs.yml en "%CONFIG%"
    pause
    exit /b 1
)

cd /d "%PROYECTO%"
echo Cargando proyecto desde "%PROYECTO%" ...
echo Abre http://127.0.0.1:8000 en tu navegador.
echo.

mkdocs serve -f "%CONFIG%"

if errorlevel 1 (
    echo.
    echo [ERROR] Fallo al iniciar el servidor. Revisa el mensaje de error arriba.
    pause
)