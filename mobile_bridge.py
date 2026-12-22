from fastapi import FastAPI, Request, HTTPException, Security, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SECURITY_TOKEN = "c403ca68066950d6785e3439dd80e98373cf2e22ba179f2ab2da12d757bbe7a7"
security = HTTPBearer()

def verify_token(credentials: HTTPAuthorizationCredentials = Security(security)):
    if credentials.credentials != SECURITY_TOKEN:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Token inválido o no autorizado para este ecosistema",
        )
    return credentials.credentials

class ChatMessage(BaseModel):
    message: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/api/chat")
async def chat(data: ChatMessage, token: str = Security(verify_token)):
    msg = data.message.strip()
    print(f"[MÓVIL SEGURO] Comando recibido: {msg}")
    
    # Enviar la instrucción al núcleo de JAGA local (puerto 8765 o la API interna)
    try:
        # Aquí conectamos con el agente local de JAGA si está disponible
        resp = requests.post("http://127.0.0.1:8765/api/chat", json={"message": msg}, timeout=10)
        if resp.status_code == 200:
            jaga_data = resp.json()
            response_text = jaga_data.get("response", f"Comando '{msg}' procesado por JAGA.")
        else:
            response_text = f"Comando '{msg}' recibido en el PC. Ejecutando en local."
    except Exception as e:
        response_text = f"Comando '{msg}' recibido. (Modo autónomo local: {e})"

    return {"response": response_text}

@app.post("/api/authorize")
async def authorize_action(token: str = Security(verify_token)):
    print("[MÓVIL SEGURO] Solicitud de autorización recibida.")
    return {"status": "success", "response": "Última acción crítica autorizada desde tu iPhone."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
