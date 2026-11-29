"""Pydantic schemas for shared learning materials."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator


class MaterialCreate(BaseModel):
    subject_id: UUID
    topic_id: UUID | None = None
    content: str = Field(min_length=1)
    language: str = Field(default="en", min_length=2, max_length=10)
    source: str | None = Field(default=None, max_length=200)
    material_metadata: dict | None = None

    @field_validator("content")
    @classmethod
    def reject_blank_content(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Content must not be blank")
        return value

    @field_validator("source")
    @classmethod
    def reject_blank_source(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("Source must not be blank")
        return value


class MaterialResponse(BaseModel):
    id: UUID
    subject_id: UUID
    topic_id: UUID | None
    content: str
    language: str
    source: str | None
    material_metadata: dict | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class MaterialListResponse(BaseModel):
    materials: list[MaterialResponse]
    total: int
    page: int
    page_size: int


class KnowledgeSearchRequest(BaseModel):
    query: str = Field(min_length=1, max_length=2000)
    subject_id: UUID | None = None
    topic_id: UUID | None = None
    language: str | None = Field(default=None, min_length=2, max_length=10)
    limit: int = Field(default=5, ge=1, le=20)

    @field_validator("query")
    @classmethod
    def reject_blank_query(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Query must not be blank")
        return value
