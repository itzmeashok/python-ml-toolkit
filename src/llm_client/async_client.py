import asyncio
import httpx
from llm_client import client
from llm_client.constants import DEFAULT_ENDPOINT, DEFAULT_MODEL

class AsyncOllamaClient():
    def __init__(self, model: str = DEFAULT_MODEL, endpoint: str = DEFAULT_ENDPOINT):
        self.model = model
        self.endpoint = endpoint

    async def chat(self, system_prompt: str, user_prompt: str, temperature: float = 0.7) -> str:
        body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            "options": {"temperature": temperature},
            "stream": False,
        }
        async with httpx.AsyncClient(timeout=httpx.Timeout(120.0)) as client:
            response = await client.post(self.endpoint, json=body)
            response.raise_for_status()
            return response.json()["message"]["content"]
