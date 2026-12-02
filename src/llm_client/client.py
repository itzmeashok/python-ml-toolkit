from __future__ import annotations 
import httpx
from llm_client.constants import DEFAULT_ENDPOINT, DEFAULT_MODEL

class OllamaClient:
    def __init__(self, model: str = DEFAULT_MODEL, endpoint: str = DEFAULT_ENDPOINT):
        self.model = model
        self.endpoint = endpoint

    def chat(
            self, 
            system_prompt: str, 
            user_prompt: str, 
            temperature: float = 0.7,
            keep_alive: str | int | None = None,
            ) -> str:
        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "options": {"temperature": temperature},
            "stream": False,
        }
        if keep_alive:
            body["keep_alive"] = keep_alive
        response = httpx.post(self.endpoint, json=body, timeout=httpx.Timeout(120.0))
        response.raise_for_status()
        return response.json()["message"]["content"]
