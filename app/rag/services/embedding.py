"""Gemini Embedding Service for educational RAG."""

import os
from typing import List

from google import genai
from google.genai import types

from app.core.config import get_settings


class GeminiEmbeddingService:
    """Service for generating embeddings using Google Gemini."""

    def __init__(self, api_key: str | None = None, model: str = "gemini-embedding-001"):
        self.model = model
        self.dimension = 3072
        self.api_key = api_key or get_settings().GEMINI_API_KEY or os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY")

        if not self.api_key:
            raise ValueError("GEMINI_API_KEY or GOOGLE_API_KEY must be set in environment or settings")

        self.client = genai.Client(api_key=self.api_key)

    async def embed_text(self, text: str) -> List[float]:
        """Generate embedding for a single text."""
        result = await self.client.aio.models.embed_content(
            model=self.model,
            contents=text,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
        )
        return result.embeddings[0].values

    async def embed_batch(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for a batch of texts."""
        if not texts:
            return []

        # Process in batches to avoid API limits
        batch_size = 100
        all_embeddings = []

        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            result = await self.client.aio.models.embed_content(
                model=self.model,
                contents=batch,
                config=types.EmbedContentConfig(task_type="RETRIEVAL_DOCUMENT"),
            )
            batch_embeddings = [emb.values for emb in result.embeddings]
            all_embeddings.extend(batch_embeddings)

        return all_embeddings

    async def embed_query(self, query: str) -> List[float]:
        """Generate embedding for a query (uses RETRIEVAL_QUERY task type)."""
        result = await self.client.aio.models.embed_content(
            model=self.model,
            contents=query,
            config=types.EmbedContentConfig(task_type="RETRIEVAL_QUERY"),
        )
        return result.embeddings[0].values