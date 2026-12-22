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

SECURITY_TOKEN = "Jaga2003041510"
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
    
    # Lógica de respuesta y autorización
    if "autorizar" in msg.lower():
        response_text = "Acción autorizada correctamente desde tu iPhone."
    else:
        response_text = f"Comando '{msg}' recibido y en ejecución en tu PC."
        
    return {"response": response_text}

@app.post("/api/authorize")
async def authorize_action(token: str = Security(verify_token)):
    print("[MÓVIL SEGURO] Solicitud de autorización recibida.")
    return {"status": "success", "response": "Última acción crítica autorizada desde tu iPhone."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)