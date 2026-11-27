"""Pydantic schemas for RAG query API."""

from typing import Optional, List
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class RetrievedChunk(BaseModel):
    """Schema for a retrieved chunk with similarity score."""

    id: UUID
    document_id: UUID
    chunk_index: int
    content: str
    token_count: int
    chunk_metadata: Optional[dict] = None
    similarity_score: float
    document_title: str
    subject_name: str
    topic_name: Optional[str] = None

    model_config = ConfigDict(from_attributes=True)


class RagQueryRequest(BaseModel):
    """Schema for RAG query request."""

    query: str = Field(..., min_length=1, max_length=2000)
    tutor_id: UUID
    subject_id: Optional[UUID] = None
    topic_id: Optional[UUID] = None
    language: str = Field(default="en", max_length=10)
    top_k: int = Field(default=5, ge=1, le=20)
    similarity_threshold: float = Field(default=0.7, ge=0.0, le=1.0)
    include_metadata: bool = Field(default=True)


class RagQueryResponse(BaseModel):
    """Schema for RAG query response."""

    query: str
    results: List[RetrievedChunk]
    total_found: int
    retrieval_time_ms: float