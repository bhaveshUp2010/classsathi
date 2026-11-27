"""Pydantic schemas for Tutor API."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class TutorBase(BaseModel):
    """Base tutor schema with common fields."""

    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    preferred_language: str = Field(default="en", max_length=10)


class TutorCreate(TutorBase):
    """Schema for creating a tutor."""

    pass


class TutorUpdate(BaseModel):
    """Schema for updating a tutor (all fields optional)."""

    name: Optional[str] = Field(None, min_length=1, max_length=100)
    email: Optional[EmailStr] = None
    preferred_language: Optional[str] = Field(None, max_length=10)


class TutorResponse(TutorBase):
    """Schema for tutor response."""

    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)