# PLAN: JAGA MÓVIL - Listo para configurar

## Estado actual (verificado)

| Componente | Estado | URL / Archivo |
|------------|--------|---------------|
| GitHub Pages (PWA móvil) | ✅ Activo | https://JagaPlague.github.io/AgenteJaga |
| Túnel ngrok | ✅ Activo | https://rascal-gratify-fabric.ngrok-free.dev |
| mobile_bridge.py (puerto 8000) | ✅ Activo | workspace/mobile_bridge.py |
| Endpoint /api/chat | ✅ Responde 200 | A través del túnel |
| Endpoint /api/authorize | ✅ Responde 200 | A través del túnel |
| Token de seguridad | ✅ Configurado | `Jaga2003041510` |

## Archivos clave en GitHub

- `workspace/index.html` — PWA móvil con holograma Orb, campos de URL y clave, botón "Permitir / Autorizar"
- `workspace/mobile_bridge.py` — Servidor FastAPI en puerto 8000 con autenticación Bearer Token
- `.github/workflows/static.yml` — Despliegue automático de GitHub Pages

## Qué debe hacer el usuario al volver

### Paso 1: Verificar que ngrok esté corriendo
En PowerShell del PC:
```powershell
tasklist /FI "IMAGENAME eq ngrok.exe" /NH
```
Si no aparece, iniciar ngrok:
```powershell
& "$env:TEMP/ngrok3/ngrok.exe" http 8000
```

### Paso 2: Obtener la URL pública del túnel
Abrir en el navegador del PC: `http://localhost:4040`
O verificar con:
```powershell
Invoke-RestMethod http://localhost:4040/api/tunnels | Select-Object -ExpandProperty tunnels | ForEach-Object { $_.public_url }
```

### Paso 3: Configurar en el iPhone
1. Abrir Safari y entrar a: `https://JagaPlague.github.io/AgenteJaga`
2. Tocar el holograma flotante para abrir el panel
3. En **URL del túnel**, pegar la URL de ngrok (ej: `https://xxxx.ngrok-free.app`)
4. En **Clave de acceso remoto**, pegar: `Jaga2003041510`
5. Pulsar "Guardar URL" y "Guardar Clave"
6. Usar **"Permitir / Autorizar"** o escribir comandos

### Paso 4: Si no funciona (troubleshooting)

**Problema: La URL del túnel cambió**
- ngrok gratis genera una URL nueva cada vez que se reinicia
- Solución: Obtener la URL nueva de `http://localhost:4040` y actualizarla en el iPhone

**Problema: Error 401**
- Verificar que la clave sea exactamente: `Jaga2003041510`
- No hay espacios antes o después

**Problema: No se conecta**
- Verificar que ngrok esté corriendo en el PC
- Verificar que mobile_bridge.py esté corriendo (puerto 8000)
- Hacer hard refresh en Safari (mantener pulsado el botón de recargar)

**Problema: Caché antiguo**
- Abrir Safari en modo privado/incógnito
- O borrar historial y datos de sitio web

## Comandos útiles del PC

```powershell
# Verificar si mobile_bridge está corriendo
tasklist /FI "IMAGENAME eq python.exe" /NH

# Verificar si ngrok está corriendo
tasklist /FI "IMAGENAME eq ngrok.exe" /NH

# Iniciar mobile_bridge (si se detuvo)
cd C:\Users\josea\JAGA-cortex-omniroute-voz\JAGA-cortex-omniroute\JAGA\workspace
& "C:\Users\josea\JAGA-cortex-omniroute-voz\JAGA-cortex-omniroute\JAGA\.venv\Scripts\python.exe" mobile_bridge.py

# Iniciar ngrok
& "$env:TEMP/ngrok3/ngrok.exe" http 8000

# Verificar salud del puente
Invoke-RestMethod https://rascal-gratify-fabric.ngrok-free.dev/health
```

## Notas importantes

- El túnel ngrok gratuito **cambia de URL cada vez que se reinicia**. Debe actualizarse en el iPhone cada vez.
- La clave `Jaga2003041510` está hardcodeada en `mobile_bridge.py` y en el `index.html` como valor por defecto.
- Los datos (URL y clave) se guardan en `localStorage` del navegador del iPhone, no en GitHub.
- Si se cierra Safari completamente, los datos persisten en localStorage.

## Próximos pasos opcionales

- Configurar ngrok con dominio fijo (requiere cuenta de pago) para no tener que actualizar la URL cada vez
- Agregar más endpoints a `mobile_bridge.py` para control específico del PC
- Integrar con el núcleo JAGA en el puerto 8765 para comandos reales
