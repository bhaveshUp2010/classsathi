"""Pydantic schemas for RAG ingestion API."""

from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class IngestionRequest(BaseModel):
    """Schema for document ingestion request."""

    tutor_id: UUID
    subject_id: UUID
    topic_id: Optional[UUID] = None
    title: str = Field(..., min_length=1, max_length=500)
    content: str = Field(..., min_length=1)
    source_type: str = Field(default="custom", pattern="^(ncert|supplemental|custom)$")
    source_path: Optional[str] = Field(None, max_length=1000)
    language: str = Field(default="en", max_length=10)
    document_metadata: Optional[dict] = None
    chunk_size: int = Field(default=500, ge=100, le=2000)
    chunk_overlap: int = Field(default=50, ge=0, le=500)


class IngestionResponse(BaseModel):
    """Schema for document ingestion response."""

    document_id: UUID
    title: str
    status: str
    chunk_count: int
    processing_time_ms: float
    message: str

    model_config = ConfigDict(from_attributes=True)