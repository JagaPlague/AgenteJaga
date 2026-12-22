@echo off
REM ============================================================
REM Script para subir archivos a JAGA desde tu PC
REM Uso: subir_a_jaga.bat ruta\del\archivo.txt
REM ============================================================

setlocal enabledelayedexpansion

if "%1"=="" (
    echo.
    echo Uso: subir_a_jaga.bat ruta\del\archivo.txt
    echo.
    echo Ejemplos:
    echo   subir_a_jaga.bat "C:\Users\josea\Downloads\documento.txt"
    echo   subir_a_jaga.bat "C:\ruta\mi_archivo.py"
    echo.
    exit /b 1
)

set ARCHIVO=%1

if not exist "%ARCHIVO%" (
    echo Error: El archivo %ARCHIVO% no existe
    exit /b 1
)

echo.
echo ============================================================
echo Subiendo archivo a JAGA...
echo ============================================================
echo Archivo: %ARCHIVO%
echo.

REM Leer el contenido del archivo y enviarlo a JAGA
python -c "import urllib.request, json; f=open(r'%ARCHIVO%','r',encoding='utf-8'); c=f.read(); f.close(); d={'message': '[ARCHIVO: ' + '%~nx1' + ']\n' + c + '\n[/ARCHIVO]'}; req=urllib.request.Request('http://127.0.0.1:8765/api/chat', data=json.dumps(d).encode('utf-8'), headers={'Content-Type': 'application/json'}, method='POST'); r=urllib.request.urlopen(req, timeout=30); print(r.read().decode('utf-8'))"

echo.
echo ============================================================
echo Archivo procesado. Revisa la respuesta en Brave.
echo ============================================================