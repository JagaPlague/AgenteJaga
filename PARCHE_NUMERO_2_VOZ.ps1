# PARCHE NUMERO 2 - Activar la voz de JAGA
# Ejecutar desde PowerShell:
#   Set-ExecutionPolicy -Scope Process Bypass
#   .\PARCHE_NUMERO_2_VOZ.ps1
# Prueba física opcional:
#   .\PARCHE_NUMERO_2_VOZ.ps1 -ProbarAudio

[CmdletBinding()]
param(
    [switch]$ProbarAudio
)

$ErrorActionPreference = "Stop"
$Workspace = Split-Path -Parent $MyInvocation.MyCommand.Path
$ProjectRoot = Split-Path -Parent $Workspace
$Settings = Join-Path $ProjectRoot "data\cortex\settings.json"
$Python = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
$BackupDir = Join-Path $ProjectRoot "data\patches\parche_numero_2"
$Stamp = Get-Date -Format "yyyyMMdd-HHmmss"

Write-Host "=== PARCHE NUMERO 2 - VOZ DE JAGA ===" -ForegroundColor Cyan
Write-Host "Proyecto: $ProjectRoot"

if (-not (Test-Path -LiteralPath $Settings -PathType Leaf)) {
    throw "No se encontró la configuración: $Settings"
}
if (-not (Test-Path -LiteralPath $Python -PathType Leaf)) {
    throw "No se encontró el entorno virtual: $Python. Ejecuta primero JAGA PRIMERA VEZ."
}

# Confirmar que la voz local que ya existe en este equipo está disponible.
$env:JAGA_PROJECT_ROOT = $ProjectRoot
$env:PYTHONPATH = $ProjectRoot
$voiceStatus = & $Python -c "import json, voice; print(json.dumps(voice.voice_status(), ensure_ascii=False))"
if ($LASTEXITCODE -ne 0) {
    throw "No se pudo cargar el módulo de voz local.`n$voiceStatus"
}
$status = $voiceStatus | ConvertFrom-Json
if (-not $status.output_ready) {
    throw "La voz TTS no está lista. Estado: $voiceStatus"
}
Write-Host "Voz detectada: $($status.output_voice) [$($status.tts_engine)]" -ForegroundColor Green

# Copia de seguridad antes de tocar la configuración.
New-Item -ItemType Directory -Path $BackupDir -Force | Out-Null
$Backup = Join-Path $BackupDir "settings-$Stamp.json"
Copy-Item -LiteralPath $Settings -Destination $Backup -Force

$config = Get-Content -LiteralPath $Settings -Raw -Encoding UTF8 | ConvertFrom-Json
$config.tts = $true
$config.ui_mode = "voice"
$config.tts_rate = 1.0
$config | ConvertTo-Json -Depth 10 | Set-Content -LiteralPath $Settings -Encoding UTF8

# Verificar que el cambio quedó escrito.
$check = Get-Content -LiteralPath $Settings -Raw -Encoding UTF8 | ConvertFrom-Json
if (-not $check.tts -or $check.ui_mode -ne "voice") {
    throw "La verificación de configuración falló. Se conserva la copia: $Backup"
}

Write-Host "Configuración aplicada:" -ForegroundColor Green
Write-Host "  - Leer respuestas en voz alta: SI"
Write-Host "  - Interfaz inicial: modo voz"
Write-Host "  - Motor: $($status.tts_engine)"
Write-Host "Copia de seguridad: $Backup"

if ($ProbarAudio) {
    $testFile = Join-Path $ProjectRoot "parche_numero_2_prueba.wav"
    $code = @'
import sys, voice
from pathlib import Path
out = Path(sys.argv[1])
out.write_bytes(voice.synthesize_wav('Hola, soy JAGA. El parche numero dos de voz esta funcionando.'))
print(out)
'@
    & $Python -c $code $testFile
    if ($LASTEXITCODE -ne 0 -or -not (Test-Path -LiteralPath $testFile -PathType Leaf)) {
        throw "No se pudo generar la prueba de audio."
    }
    Write-Host "Audio generado: $testFile" -ForegroundColor Green
    try {
        Add-Type -AssemblyName System.Windows.Forms
        $player = New-Object System.Media.SoundPlayer($testFile)
        $player.PlaySync()
        Write-Host "La prueba terminó. Si no se oyó, revisa la salida de audio de Windows." -ForegroundColor Yellow
    } catch {
        Write-Warning "El WAV se generó correctamente, pero Windows no pudo reproducirlo automáticamente: $($_.Exception.Message)"
    }
}

Write-Host ""
Write-Host "Parche número 2 aplicado correctamente." -ForegroundColor Green
Write-Host "Cierra y vuelve a abrir JAGA, o pulsa Ctrl+F5 en la página local." -ForegroundColor Cyan
Write-Host "Para deshacerlo, restaura este archivo sobre data\cortex\settings.json:`n  $Backup"
