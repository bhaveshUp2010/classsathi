"""Pydantic schemas for tutor-owned lessons."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

from app.models.lesson import LessonStatus


class LessonCreate(BaseModel):
    subject_id: UUID
    grade: str = Field(default="8", min_length=1, max_length=10)
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)
    duration_minutes: int = Field(default=40, ge=1, le=1440)
    language: str = Field(default="en", min_length=2, max_length=10)
    difficulty: str = Field(default="mixed", min_length=1, max_length=20)
    status: LessonStatus = LessonStatus.DRAFT

    @field_validator("title", "content")
    @classmethod
    def reject_blank_text(cls, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("Value must not be blank")
        return value


class LessonUpdate(BaseModel):
    subject_id: UUID | None = None
    grade: str | None = Field(default=None, min_length=1, max_length=10)
    title: str | None = Field(default=None, min_length=1, max_length=200)
    content: str | None = Field(default=None, min_length=1)
    duration_minutes: int | None = Field(default=None, ge=1, le=1440)
    language: str | None = Field(default=None, min_length=2, max_length=10)
    difficulty: str | None = Field(default=None, min_length=1, max_length=20)
    status: LessonStatus | None = None

    @field_validator("title", "content")
    @classmethod
    def reject_blank_text(cls, value: str | None) -> str | None:
        if value is None:
            return value
        value = value.strip()
        if not value:
            raise ValueError("Value must not be blank")
        return value

    @model_validator(mode="after")
    def require_update_fields(self) -> "LessonUpdate":
        if not self.model_fields_set:
            raise ValueError("At least one field must be provided")
        if any(getattr(self, field) is None for field in self.model_fields_set):
            raise ValueError("Updated fields must not be null")
        return self


class LessonResponse(BaseModel):
    id: UUID
    tutor_id: UUID
    subject_id: UUID
    grade: str
    title: str
    content: str
    duration_minutes: int
    language: str
    difficulty: str
    status: LessonStatus
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class LessonListResponse(BaseModel):
    lessons: list[LessonResponse]
    total: int
    page: int
    page_size: int
