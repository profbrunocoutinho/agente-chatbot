from fastapi import FastAPI
from pydantic import BaseModel

from apps.tools.ollama_client import ollama_client


class ChatRequest(BaseModel):
    message: str


app = FastAPI()


@app.get("/health")
def health():
    return {"ok": True}


@app.post("/chat")
def chat_endpoint(req: ChatRequest):
    # Aqui ainda é um "agente" bem simples: só joga o prompt pro modelo.
    system_prompt = (
        "Você é um assistente técnico. Responda de forma objetiva, em português,"
        " sem inventar informação."
    )
    answer = ollama_client.generate(req.message, system_prompt=system_prompt)
    return {"answer": answer}
