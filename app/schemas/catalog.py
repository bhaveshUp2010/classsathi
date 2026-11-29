"""Response schemas for the shared subject and topic catalog."""

from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict


class SubjectResponse(BaseModel):
    id: UUID
    name: str
    description: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class SubjectListResponse(BaseModel):
    subjects: list[SubjectResponse]
    total: int
    page: int
    page_size: int


class TopicResponse(BaseModel):
    id: UUID
    subject_id: UUID
    parent_topic_id: UUID | None
    name: str
    grade: str
    description: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class TopicListResponse(BaseModel):
    topics: list[TopicResponse]
    total: int
    page: int
    page_size: int
