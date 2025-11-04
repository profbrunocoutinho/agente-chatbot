import os
from typing import Optional

import httpx
from dotenv import load_dotenv

# Carrega variáveis do .env, se existir
load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://ollama:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1:8b")


class OllamaClient:
    def __init__(self, base_url: str | None = None, model: str | None = None) -> None:
        self.base_url = base_url or OLLAMA_BASE_URL
        self.model = model or OLLAMA_MODEL
        self._client = httpx.Client(base_url=self.base_url, timeout=120)

    def generate(self, prompt: str, system_prompt: Optional[str] = None) -> str:
        full_prompt = prompt
        if system_prompt:
            full_prompt = f"{system_prompt.strip()}\n\nUsuário: {prompt.strip()}"

        payload = {
            "model": self.model,
            "prompt": full_prompt,
            "stream": False,
        }

        resp = self._client.post("/api/generate", json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data.get("response", "").strip()


# Instância global simples para uso rápido
ollama_client = OllamaClient()
