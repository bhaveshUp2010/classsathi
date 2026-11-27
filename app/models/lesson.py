"""Lesson model."""

import enum
from typing import Optional

from sqlalchemy import ForeignKey, String, Text, Integer, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class LessonStatus(str, enum.Enum):
    """Lesson status enum."""

    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class Lesson(Base, TimestampMixin):
    """Lesson model - generated lesson plans."""

    __tablename__ = "lessons"

    id: Mapped[uuid_pk] = uuid_pk()
    tutor_id: Mapped[uuid_fk] = uuid_fk("tutors.id", nullable=False)
    subject_id: Mapped[uuid_fk] = uuid_fk("subjects.id", nullable=False)
    grade: Mapped[str] = mapped_column(String(10), default="8", nullable=False)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    duration_minutes: Mapped[int] = mapped_column(Integer, default=40, nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    difficulty: Mapped[str] = mapped_column(String(20), default="mixed", nullable=False)
    status: Mapped[LessonStatus] = mapped_column(
        SQLEnum(LessonStatus),
        default=LessonStatus.DRAFT,
        nullable=False,
    )

    # Relationships
    tutor: Mapped["Tutor"] = relationship("Tutor", back_populates="lessons", lazy="selectin")
    subject: Mapped["Subject"] = relationship("Subject", back_populates="lessons", lazy="selectin")
    assessments: Mapped[list["Assessment"]] = relationship(
        "Assessment",
        back_populates="lesson",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Lesson(id={self.id}, title={self.title}, status={self.status})>"