#!/usr/bin/env python3
"""
Script para agregar funcionalidad de subida de archivos a JAGA
Ejecuta este script para integrar la nueva funcionalidad
"""

import os
import shutil
from pathlib import Path

def add_upload_feature():
    """Agrega la funcionalidad de subida de archivos al frontend de JAGA"""
    
    # Rutas
    workspace = Path(__file__).parent
    web_root = workspace / "web"
    js_dir = web_root / "js"
    
    # Crear directorio JS si no existe
    js_dir.mkdir(parents=True, exist_ok=True)
    
    # Archivo de funcionalidad de subida
    upload_js = workspace / "upload_interface.js"
    
    # Copiar al directorio web
    dest_file = js_dir / "upload_interface.js"
    shutil.copy(upload_js, dest_file)
    print(f"✓ Copiado: {dest_file}")
    
    # Crear archivo de integración
    integration_html = """
<!-- Subida de archivos JAGA -->
<script src="/js/upload_interface.js"></script>
"""
    
    # Buscar index.html y agregar el script
    index_html = web_root / "index.html"
    if index_html.exists():
        content = index_html.read_text(encoding="utf-8")
        if "upload_interface.js" not in content:
            # Agregar antes del cierre de body
            content = content.replace("</body>", integration_html + "\n</body>")
            index_html.write_text(content, encoding="utf-8")
            print(f"✓ Integrado en: {index_html}")
        else:
            print("✓ Ya integrado en index.html")
    else:
        print("⚠ index.html no encontrado")
    
    # Crear endpoint en el servidor
    print("\n" + "="*50)
    print("PASOS SIGUIENTES:")
    print("="*50)
    print("""
1. Reinicia JAGA para cargar los cambios
2. En el navegador, refresca la página (Ctrl+F5)
3. Verás un botón 📎 'Adjuntar Archivo' en la esquina inferior derecha
4. Haz clic para seleccionar archivos desde tu PC

FUNCIONALIDADES AGREGADAS:
- Subida de archivos desde tu PC
- Procesamiento automático del contenido
- Integración con el chat de JAGA
- Soporte para cualquier tipo de archivo

NOTA: Los archivos se procesan localmente y no se guardan permanentemente.
""")

if __name__ == "__main__":
    add_upload_feature()