"""Subject model."""

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import List

from app.db.base import Base, TimestampMixin, uuid_pk


class Subject(Base, TimestampMixin):
    """Subject model - Mathematics, Science, English."""

    __tablename__ = "subjects"

    id: Mapped[uuid_pk] = uuid_pk()
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    code: Mapped[str] = mapped_column(String(10), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    topics: Mapped[List["Topic"]] = relationship(
        "Topic",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    lessons: Mapped[List["Lesson"]] = relationship(
        "Lesson",
        back_populates="subject",
        lazy="selectin",
    )
    learning_materials: Mapped[List["LearningMaterial"]] = relationship(
        "LearningMaterial",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    assessments: Mapped[List["Assessment"]] = relationship(
        "Assessment",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    rag_documents: Mapped[List["RagDocument"]] = relationship(
        "RagDocument",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Subject(id={self.id}, name={self.name})>"