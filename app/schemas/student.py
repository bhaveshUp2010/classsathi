"""Pydantic schemas for Student API."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StudentBase(BaseModel):
    """Base student schema with common fields."""

    name: str = Field(..., min_length=1, max_length=100)
    grade: str = Field(default="8", max_length=10)
    preferred_language: str = Field(default="en", max_length=10)


class StudentCreate(StudentBase):
    """Schema for creating a student."""

    pass


class StudentUpdate(BaseModel):
    """Schema for updating a student (all fields optional)."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    grade: Optional[str] = Field(None, max_length=10)
    preferred_language: Optional[str] = Field(None, max_length=10)


class StudentResponse(StudentBase):
    """Schema for student response."""

    id: UUID
    tutor_id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class StudentListResponse(BaseModel):
    """Schema for paginated student list response."""

    students: list[StudentResponse]
    total: int
    page: int
    page_size: int