from typing import List
from ..config import settings
import httpx


class GroqClient:
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        self.endpoint = "https://api.groq.ai/v1/embeddings"

    async def embed_texts(self, texts: List[str]) -> List[List[float]]:
        headers = {"Authorization": f"Bearer {self.api_key}"}
        async with httpx.AsyncClient() as client:
            embeddings = []
            for text in texts:
                resp = await client.post(
                    self.endpoint,
                    json={"input": text, "model": "groq-embedding-1"}
                )
                resp.raise_for_status()
                data = resp.json()
                embeddings.append(data["embedding"])
        return embeddings

    async def generate(self, prompt: str) -> str:
        return "LLM placeholder reply"