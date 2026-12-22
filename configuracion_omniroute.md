# Configuración Optimizada OMNIROUTE

## Estado Actual Detectado
- **URL:** http://127.0.0.1:8765
- **Modo:** Automático
- **Perfil:** Equilibrado
- **Modelo rápido:** qwen3.5:0.8b
- **Modelo balanceado:** qwen3.5:2b
- **OmniRoute:** Conectado

## Problemas Identificados
1. **Latencia alta** - El modelo balanceado (2b) es lento
2. **No estás usando modelos remotos** - Dependes de Ollama local
3. **Configuración no optimizada** - Temperatura y tokens no están optimizados

## Solución Inmediata

### Opción 1: Usar solo el modelo rápido local
```
JAGA_FAST_MODEL=qwen3.5:0.8b
JAGA_LOCAL_MODEL=qwen3.5:0.8b
JAGA_OLLAMA_TEMPERATURE=0.3
JAGA_OLLAMA_MAX_TOKENS=128
JAGA_OLLAMA_CONTEXT=2048
```

### Opción 2: Configurar OmniRoute con modelos remotos (RECOMENDADO)

**Modelos más rápidos disponibles:**

1. **Google Gemini 2.0 Flash Lite**
   - URL: https://openrouter.ai/api/v1
   - Modelo: google/gemini-2.0-flash-lite
   - Muy rápido y gratuito

2. **OpenAI GPT-4o Mini**
   - URL: https://openrouter.ai/api/v1
   - Modelo: openai/gpt-4o-mini
   - Rápido y eficiente

3. **Claude 3.5 Haiku**
   - URL: https://openrouter.ai/api/v1
   - Modelo: anthropic/claude-3-5-haiku
   - Rápido y asertivo

## Pasos para Configurar

1. **En Brave, ve a http://localhost:8765**
2. **Haz clic en ⚙ Ajustes**
3. **Busca la sección "Modelos" o "Proveedores"**
4. **Agrega una nueva API con estos datos:**

```
Nombre: OpenRouter
URL Base: https://openrouter.ai/v1
Modelo: google/gemini-2.0-flash-lite
API Key: [tu clave de OpenRouter]
```

5. **Cambia el perfil a "Rápido"**
6. **Guarda y reinicia JAGA**

## Alternativa: Crear archivo .env

Crea un archivo `.env` en la carpeta JAGA con:

```
JAGA_API_BASE_URL=https://openrouter.ai/v1
JAGA_MODEL=google/gemini-2.0-flash-lite
JAGA_API_KEY=tu_api_key_aqui
JAGA_FAST_MODEL=google/gemini-2.0-flash-lite
JAGA_LOCAL_MODEL=google/gemini-2.0-flash-lite
JAGA_OLLAMA_TEMPERATURE=0.3
JAGA_OLLAMA_MAX_TOKENS=128
JAGA_LOG_LEVEL=WARNING
```

## Notas Importantes
- OpenRouter requiere una cuenta gratuita
- Puedes obtener una API key en https://openrouter.ai
- Los modelos remotos son más rápidos que Ollama local
- La respuesta será más asertiva con menor temperatura