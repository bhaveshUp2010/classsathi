"""Assessment-related models: assignments, questions, attempts, evaluations."""

import enum
from typing import Optional

from sqlalchemy import ForeignKey, String, Text, Integer, Enum as SQLEnum, Float, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDMixin


class AssignmentStatus(str, enum.Enum):
    """Assessment assignment status."""

    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    EXPIRED = "expired"


class AssessmentAssignment(Base, UUIDMixin, TimestampMixin):
    """AssessmentAssignment model - links assessment to student."""

    __tablename__ = "assessment_assignments"

    assessment_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("assessments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    student_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    status: Mapped[AssignmentStatus] = mapped_column(
        SQLEnum(AssignmentStatus),
        default=AssignmentStatus.ASSIGNED,
        nullable=False,
    )

    # Relationships
    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="assignments", lazy="selectin")
    student: Mapped["Student"] = relationship("Student", back_populates="assessment_assignments", lazy="selectin")
    attempts: Mapped[list["StudentAttempt"]] = relationship(
        "StudentAttempt",
        back_populates="assignment",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<AssessmentAssignment(id={self.id}, assessment_id={self.assessment_id}, student_id={self.student_id}, status={self.status})>"


class StudentAttempt(Base, UUIDMixin, TimestampMixin):
    """StudentAttempt model - individual student attempt at an assessment."""

    __tablename__ = "student_attempts"

    assessment_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("assessments.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    student_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("students.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    assignment_id: Mapped[UUIDMixin.id.type | None] = mapped_column(  # type: ignore[assignment]
        ForeignKey("assessment_assignments.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    status: Mapped[str] = mapped_column(String(20), default="in_progress", nullable=False)
    total_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    max_possible_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    started_at: Mapped[Optional["datetime"]] = mapped_column(nullable=True)
    completed_at: Mapped[Optional["datetime"]] = mapped_column(nullable=True)

    # Relationships
    assignment: Mapped[Optional["AssessmentAssignment"]] = relationship(
        "AssessmentAssignment",
        back_populates="attempts",
        lazy="selectin",
    )
    evaluations: Mapped[list["AnswerEvaluation"]] = relationship(
        "AnswerEvaluation",
        back_populates="attempt",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<StudentAttempt(id={self.id}, student_id={self.student_id}, assessment_id={self.assessment_id}, score={self.total_score})>"


class AnswerEvaluation(Base, UUIDMixin, TimestampMixin):
    """AnswerEvaluation model - evaluated student answers."""

    __tablename__ = "answer_evaluations"

    attempt_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("student_attempts.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    question_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("quiz_questions.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    answer_text: Mapped[str] = mapped_column(Text, nullable=False)
    score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    max_score: Mapped[float] = mapped_column(Float, nullable=False)
    feedback: Mapped[str | None] = mapped_column(Text, nullable=True)
    is_correct: Mapped[bool] = mapped_column(default=False, nullable=False)
    misconceptions: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)

    # Relationships
    attempt: Mapped["StudentAttempt"] = relationship("StudentAttempt", back_populates="evaluations", lazy="selectin")
    question: Mapped["QuizQuestion"] = relationship("QuizQuestion", lazy="selectin")

    def __repr__(self) -> str:
        return f"<AnswerEvaluation(id={self.id}, question_id={self.question_id}, score={self.score}, correct={self.is_correct})>"