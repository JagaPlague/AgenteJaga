# JAGA Parche 1 - Subida de Archivos
## Versión optimizada para OMNIROUTE

### 📋 CAMBIOS REALIZADOS

1. **Agregado endpoint `/api/file/upload`**
   - Permite subir archivos desde tu PC
   - Procesa contenido y lo integra al chat

2. **Optimización de modelos**
   - Configuración predeterminada para velocidad máxima
   - Modelo rápido: qwen3.5:0.8b
   - Temperature: 0.3 (más asertivo)
   - Max tokens: 128 (respuestas concises)

3. **Mejoras de rendimiento**
   - Logging reducido a WARNING
   - Keep-alive: 10 minutos
   - Contexto: 2048 tokens

### 📁 ARCHIVOS DEL PARTE

```
JAGA_PATCH_1/
├── server_patch.py          # Servidor con nuevas funcionalidades
├── upload_handler.py        # Handler para subida de archivos
├── web/
│   └── js/
│       └── upload_interface.js  # Interfaz de usuario
├── .env.example             # Configuración optimizada
└── INSTALL_PATCH_1.md       # Instrucciones de instalación
```

### ⚡ INSTALACIÓN RÁPIDA

1. **Detén JAGA actual** (Ctrl+C en la consola)
2. **Copia los archivos** a la carpeta JAGA:
   ```cmd
   cd C:\Users\josea\JAGA-cortex-omniroute-voz\JAGA-cortex-omniroute\JAGA
   copy "C:\Users\josea\JAGA-cortex-omniroute-voz\JAGA-cortex-omniroute\JAGA\workspace\server_patch.py" server.py
   ```
3. **Reinicia JAGA:**
   ```cmd
   Iniciar-JAGA.cmd
   ```
4. **En Brave, refresca:** Ctrl+F5

### 📤 SUBIR ARCHIVOS

**Opción 1 - Script:**
```cmd
subir_a_jaga.bat "C:\ruta\archivo.txt"
```

**Opción 2 - Consola:**
```
python main.py --tool-console
> filesystem_read {"path": "C:/ruta/archivo.txt"}
```

**Opción 3 - Chat directo:**
Pega el contenido del archivo en el chat.

### ✅ VERIFICAR INSTALACIÓN

1. Abre Brave → http://localhost:8765
2. Busca el botón 📎 "Adjuntar Archivo"
3. Haz clic y selecciona un archivo
4. ¡Listo! El archivo se procesará automáticamente

### 🆘 TROUBLESHOOTING

**Problema:** No aparece el botón de subida
- Solución: Refresca con Ctrl+F5

**Problema:** Error al subir archivo
- Solución: El archivo debe ser < 256KB

**Problema:** Modelo lento
- Solución: Ve a Ajustes → Cambia a "Rápido"

### 📝 NOTAS

- Los archivos se procesan localmente
- No se guardan permanentemente
- Compatible con cualquier tipo de archivo
- Soporta hasta 200 archivos por sesión