# Guía: Subir Archivos a JAGA desde tu PC

## Problema Identificado
- No puedes subir archivos desde tu PC a la interfaz de JAGA
- La interfaz de Brave/OMNIROUTE no tiene botón de adjuntar archivos
- Necesitas compartir documentos, código o datos con JAGA

## Solución Temporal (Sin modificar el código)

### Opción 1: Usar el comando `--tool-console`
Abre una consola local y ejecuta comandos JSON:

```bash
python main.py --tool-console
```

Luego puedes enviar archivos usando herramientas como:
- `filesystem_read` - Leer archivos
- `filesystem_search` - Buscar en archivos
- `sandbox_write` - Escribir archivos

### Opción 2: Copiar y pegar contenido
1. Abre el archivo en tu editor (Bloc de notas, VS Code, etc.)
2. Copia el contenido
3. Pega directamente en el chat de JAGA en Brave

### Opción 3: Usar la API directamente
Puedes usar curl para enviar archivos:

```bash
curl -X POST http://localhost:8765/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Aquí tienes el contenido del archivo: [PEGA EL CONTENIDO AQUÍ]"}'
```

## Solución Permanente

### Paso 1: Editar server.py
Busca esta línea en `server.py` (aproximadamente línea 1239):

```python
integration_routes = {
    "/api/agents",
    "/api/engines",
    "/api/skills",
    "/api/mcp",
    "/api/scheduler",
    "/api/traces",
    "/api/episodic",
    "/api/objectives",
    "/api/connectors",
    "/api/tools",
    "/api/sandboxes",
    "/api/development/mode",
}
```

### Paso 2: Agregar la nueva ruta
Añade esta línea:
```python
    "/api/file/upload",
```

### Paso 3: Agregar el handler
Busca el método `do_POST` y agrega este código:

```python
def handle_file_upload(self, payload):
    """Maneja la subida de archivos"""
    filename = payload.get("filename", "uploaded_file")
    content = payload.get("content", "")
    
    # Validar tamaño
    if len(content) > 256000:
        self.send_json(413, {"error": "El archivo es demasiado grande."})
        return
    
    # Procesar el archivo
    result = self.server.orchestrator.receive_request({
        "type": "file_process",
        "filename": filename,
        "content": content
    })
    
    self.send_json(200 if result.get("ok") else 502, result)
```

### Paso 4: Agregar al router
En el método `do_POST`, busca:
```python
if self.path in integration_routes:
```

Y agrega antes del return:
```python
if self.path == "/api/file/upload":
    self.handle_file_upload(payload)
    return
```

## Solución Recomendada AHORA

Mientras no puedes modificar el código, usa esta alternativa:

### Crear un archivo temporal con el contenido
```python
# En el chat de JAGA, escribe:
"""
[ARCHIVO: nombre_del_archivo.txt]
[CONTENIDO]
aquí va el contenido del archivo...
[/CONTENIDO]
[/ARCHIVO]
"""
```

Luego JAGA puede procesarlo como si fuera un archivo real.

## Pregunta para ti

¿Qué tipo de archivo necesitas subir ahora? Puedo ayudarte a procesarlo de otra manera mientras resolvemos esto.