"""Pydantic schemas for RAG document API."""

from datetime import datetime
from typing import Optional, List
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class RagDocumentBase(BaseModel):
    """Base RAG document schema with common fields."""

    title: str = Field(..., min_length=1, max_length=500)
    subject_id: UUID
    topic_id: Optional[UUID] = None
    source_type: str = Field(default="custom", pattern="^(ncert|supplemental|custom)$")
    source_path: Optional[str] = Field(None, max_length=1000)
    language: str = Field(default="en", max_length=10)
    document_metadata: Optional[dict] = None


class RagDocumentCreate(RagDocumentBase):
    """Schema for creating a RAG document."""

    content: str = Field(..., min_length=1)


class RagDocumentUpdate(BaseModel):
    """Schema for updating a RAG document (all fields optional)."""

    title: Optional[str] = Field(None, min_length=1, max_length=500)
    topic_id: Optional[UUID] = None
    language: Optional[str] = Field(None, max_length=10)
    document_metadata: Optional[dict] = None


class RagChunkResponse(BaseModel):
    """Schema for RAG chunk response."""

    id: UUID
    document_id: UUID
    chunk_index: int
    content: str
    token_count: int
    chunk_metadata: Optional[dict] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class RagDocumentResponse(RagDocumentBase):
    """Schema for RAG document response."""

    id: UUID
    tutor_id: UUID
    status: str
    chunk_count: int
    created_at: datetime
    updated_at: datetime
    chunks: List[RagChunkResponse] = []

    model_config = ConfigDict(from_attributes=True)


class RagDocumentListResponse(BaseModel):
    """Schema for paginated RAG document list response."""

    documents: List[RagDocumentResponse]
    total: int
    page: int
    page_size: int