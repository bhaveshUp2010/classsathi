"""Lesson and Assessment models."""

import enum
from typing import Optional

from sqlalchemy import ForeignKey, String, Text, Integer, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDMixin


class LessonStatus(str, enum.Enum):
    """Lesson status enum."""

    DRAFT = "draft"
    PUBLISHED = "published"
    ARCHIVED = "archived"


class Lesson(Base, UUIDMixin, TimestampMixin):
    """Lesson model - generated lesson plans."""

    __tablename__ = "lessons"

    tutor_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("tutors.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    subject_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("subjects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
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


class Assessment(Base, UUIDMixin, TimestampMixin):
    """Assessment model - quiz/test definitions."""

    __tablename__ = "assessments"

    lesson_id: Mapped[UUIDMixin.id.type | None] = mapped_column(  # type: ignore[assignment]
        ForeignKey("lessons.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    tutor_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("tutors.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    total_marks: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    difficulty: Mapped[str] = mapped_column(String(20), default="adaptive", nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)

    # Relationships
    lesson: Mapped[Optional["Lesson"]] = relationship("Lesson", back_populates="assessments", lazy="selectin")
    tutor: Mapped["Tutor"] = relationship("Tutor", lazy="selectin")
    questions: Mapped[list["QuizQuestion"]] = relationship(
        "QuizQuestion",
        back_populates="assessment",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    assignments: Mapped[list["AssessmentAssignment"]] = relationship(
        "AssessmentAssignment",
        back_populates="assessment",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Assessment(id={self.id}, title={self.title}, total_marks={self.total_marks})>"