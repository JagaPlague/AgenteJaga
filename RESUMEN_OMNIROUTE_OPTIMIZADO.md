# Resumen: Optimización OMNIROUTE para Brave

## Estado Actual Detectado
- **URL:** http://127.0.0.1:8765
- **Modo:** Automático
- **Perfil:** Equilibrado
- **Modelo rápido:** qwen3.5:0.8b (1.3GB)
- **Modelo balanceado:** qwen3.5:2b (2.7GB)
- **OmniRoute:** Conectado

## Problemas Identificados
1. **Latencia alta** - Modelo 2b es lento
2. **No usas modelos remotos** - Dependes de Ollama local
3. **No puedes subir archivos** - Falta funcionalidad

## Solución Inmediata

### PASO 1: Configurar modelo rápido
Cambia en Ajustes de JAGA:
- **Modo:** Rápido
- **Modelo:** qwen3.5:0.8b

### PASO 2: Usar modelos remotos (RECOMENDADO)
Regístrate en https://openrouter.ai y obtén API key

**Modelos más rápidos:**
1. `google/gemini-2.0-flash-lite` - Muy rápido y gratuito
2. `openai/gpt-4o-mini` - Rápido y eficiente
3. `anthropic/claude-3-5-haiku` - Rápido y asertivo

### PASO 3: Optimizar configuración
Variables de entorno recomendadas:
```
JAGA_OLLAMA_TEMPERATURE=0.3
JAGA_OLLAMA_MAX_TOKENS=128
JAGA_OLLAMA_CONTEXT=2048
JAGA_LOG_LEVEL=WARNING
```

## Subir Archivos - Soluciones

### Opción A: Copiar y pegar (Inmediata)
1. Abre el archivo en tu editor
2. Copia el contenido
3. Pega en el chat de JAGA

### Opción B: Script de ayuda
Usa `subir_a_jaga.bat`:
```
subir_a_jaga.bat "C:\Users\josea\Downloads\mi_archivo.txt"
```

### Opción C: Consola local
```
python main.py --tool-console
```
Luego usa: `filesystem_read`, `sandbox_write`, etc.

## Archivos Creados
- `CONFIGURACION_OMNIROUTE_RAPIDA.env` - Configuración optimizada
- `subir_a_jaga.bat` - Script para subir archivos
- `subir_archivo.py` - Script Python alternativo
- `GUION_PARA_SUBIR_ARCHIVOS.md` - Guía detallada

## Próximos Pasos
1. Copia `CONFIGURACION_OMNIROUTE_RAPIDA.env` como `.env`
2. Regístrate en OpenRouter y agrega tu API key
3. Reinicia JAGA
4. Usa `subir_a_jaga.bat` para compartir archivos

## Pregunta
¿Qué tipo de archivo necesitas subir ahora? Puedo ayudarte a procesarlo directamente.