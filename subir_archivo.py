#!/usr/bin/env python3
"""
Script para subir archivos a JAGA desde tu PC
Uso: python subir_archivo.py ruta/al/archivo.txt
"""

import sys
import json
import urllib.request
from pathlib import Path

def subir_archivo(ruta_archivo):
    """Sube un archivo a JAGA vía API"""
    
    # Validar ruta
    archivo = Path(ruta_archivo)
    if not archivo.exists():
        print(f"❌ Error: El archivo {ruta_archivo} no existe")
        return
    
    # Leer contenido
    try:
        contenido = archivo.read_text(encoding="utf-8")
    except Exception as e:
        print(f"❌ Error al leer el archivo: {e}")
        return
    
    # Preparar solicitud
    payload = {
        "type": "file_upload",
        "filename": archivo.name,
        "content": contenido,
        "size": len(contenido)
    }
    
    # Enviar a JAGA
    url = "http://127.0.0.1:8765/api/chat"
    data = json.dumps({"message": f"[ARCHIVO: {archivo.name}]\n{contenido}\n[/ARCHIVO]"}).encode("utf-8")
    
    try:
        req = urllib.request.Request(
            url,
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
            print("✅ Archivo procesado con éxito")
            respuesta = result.get("answer", "Sin respuesta")
            print(f"JAGA: {respuesta[:500]}...")
            
    except Exception as e:
        print(f"❌ Error al enviar a JAGA: {e}")
        print("\n💡 Solución: Pega el contenido directamente en el chat de JAGA")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Uso: python subir_archivo.py ruta/al/archivo.txt")
        print("\nEjemplo:")
        print("  python subir_archivo.py C:/Users/josea/Downloads/documento.txt")
    else:
        subir_archivo(sys.argv[1])