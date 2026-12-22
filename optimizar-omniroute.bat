@echo off
REM ============================================================
REM Script de optimizacion para OMNIROUTE en Brave
REM Configura modelos rapidos y asertivos sin Ollama local
REM ============================================================

echo ============================================
echo OPTIMIZACION OMNIROUTE - Modelos Rapidos
echo ============================================
echo.

REM Opcion 1: Usar modelo local rapido (qwen3.5:0.8b)
echo [1] Modelo local rapido (qwen3.5:0.8b) - ~1.3GB
echo.

REM Opcion 2: Configurar proxy OpenAI-compatible
echo [2] Usar proxy OpenAI-compatible (OmniRoute/Claude/OpenRouter)
echo.

echo.
echo ============================================================
echo CONFIGURACION RECOMENDADA PARA VELOCIDAD MAXIMA
echo ============================================================
echo.

REM Variables de entorno optimizadas
set JAGA_FAST_MODEL=qwen3.5:0.8b
set JAGA_LOCAL_MODEL=qwen3.5:0.8b
set JAGA_OLLAMA_TEMPERATURE=0.3
set JAGA_OLLAMA_MAX_TOKENS=128
set JAGA_OLLAMA_CONTEXT=2048
set JAGA_OLLAMA_KEEP_ALIVE=10m
set JAGA_SHORT_TERM_MESSAGE_LIMIT=6
set JAGA_LOG_LEVEL=WARNING

echo Configuracion aplicada:
echo - Fast Model: qwen3.5:0.8b
echo - Temperature: 0.3 (mas conservador)
echo - Max Tokens: 128 (respuestas concientes)
echo - Context: 2048 (limpio para velocidad)
echo - Keep Alive: 10m
echo.

echo Para usar modelos remotos, ejecuta:
echo   set JAGA_API_BASE_URL=https://api.openrouter.ai/v1
echo   set JAGA_MODEL=google/gemini-2.0-flash-lite
echo   set JAGA_API_KEY=tu_api_key_aqui
echo.

echo ============================================================
echo MODELOS REMOTOS RECOMENDADOS (OpenAI-compatible):
echo ============================================================
echo.
echo 1. Google Gemini 2.0 Flash Lite - Muy rapido y gratuito
echo 2. OpenAI GPT-4o Mini - Rápido y eficiente
echo 3. Claude 3.5 Haiku - Rápido y asertivo
echo 4. Llama 3.1 8B Instruct - Rápido vía OpenRouter
echo.

echo ============================================================
echo PARA ABRIR BRAVE CON ESTA CONFIGURACION:
echo ============================================================
echo.
echo 1. Abre Brave
echo 2. Ve a http://localhost:8765
echo 3. El asistente usara modelos optimizados
echo.

pause