from __future__ import annotations
import httpx

DEFAULT_ENDPOINT = "http://localhost:11434/api/chat"
DEFAULT_MODEL = "llama3.2:3b"

class OllamaClient:
    def __init__(self, model: str = DEFAULT_MODEL, endpoint: str = DEFAULT_ENDPOINT):
        self.model = model
        self.endpoint = endpoint

    def chat(
            self,
            messages: list[dict[str, str]],
            temperature: float = 0.7,
            keep_alive: str | int | None = None,
            ) -> tuple[str, int, int]:
        body = {
            "model": self.model,
            "messages": messages,
            "options": {"temperature": temperature},
            "stream": False,
        }
        if keep_alive:
            body["keep_alive"] = keep_alive
        response = httpx.post(self.endpoint, json=body, timeout=httpx.Timeout(120.0))
        response.raise_for_status()
        data = response.json()
        return (
            data["message"]["content"],
            data.get("prompt_eval_count", 0),
            data.get("eval_count", 0),
        )   
