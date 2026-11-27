"""Assessment-related models: assignments, questions, attempts, evaluations."""

import enum
from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, String, Text, Integer, Enum as SQLEnum, Float, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class Assessment(Base, TimestampMixin):
    """Assessment model - quizzes/exams with questions."""

    __tablename__ = "assessments"

    id: Mapped[uuid_pk] = uuid_pk()
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    subject_id: Mapped[uuid_fk] = uuid_fk("subjects.id", nullable=False)
    topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=True)
    lesson_id: Mapped[uuid_fk] = uuid_fk("lessons.id", nullable=True)
    max_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    time_limit_minutes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    is_adaptive: Mapped[bool] = mapped_column(default=False, nullable=False)
    assessment_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    subject: Mapped["Subject"] = relationship("Subject", back_populates="assessments", lazy="selectin")
    topic: Mapped["Topic | None"] = relationship("Topic", back_populates="assessments", lazy="selectin")
    lesson: Mapped["Lesson | None"] = relationship("Lesson", back_populates="assessments", lazy="selectin")
    questions: Mapped[list["QuizQuestion"]] = relationship(
        "QuizQuestion", back_populates="assessment", cascade="all, delete-orphan", lazy="selectin"
    )
    assignments: Mapped[list["AssessmentAssignment"]] = relationship(
        "AssessmentAssignment", back_populates="assessment", cascade="all, delete-orphan", lazy="selectin"
    )
    attempts: Mapped[list["StudentAttempt"]] = relationship(
        "StudentAttempt", back_populates="assessment", cascade="all, delete-orphan", lazy="selectin"
    )

    def __repr__(self) -> str:
        return f"<Assessment(id={self.id}, title={self.title}, subject_id={self.subject_id}, max_score={self.max_score})>"


class AssignmentStatus(str, enum.Enum):
    """Assessment assignment status."""

    ASSIGNED = "assigned"
    IN_PROGRESS = "in_progress"
    COMPLETED = "completed"
    EXPIRED = "expired"


class AssessmentAssignment(Base, TimestampMixin):
    """AssessmentAssignment model - links assessment to student."""

    __tablename__ = "assessment_assignments"

    id: Mapped[uuid_pk] = uuid_pk()
    assessment_id: Mapped[uuid_fk] = uuid_fk("assessments.id", nullable=False)
    student_id: Mapped[uuid_fk] = uuid_fk("students.id", nullable=False)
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


class StudentAttempt(Base, TimestampMixin):
    """StudentAttempt model - individual student attempt at an assessment."""

    __tablename__ = "student_attempts"

    id: Mapped[uuid_pk] = uuid_pk()
    assessment_id: Mapped[uuid_fk] = uuid_fk("assessments.id", nullable=False)
    student_id: Mapped[uuid_fk] = uuid_fk("students.id", nullable=False)
    assignment_id: Mapped[uuid_fk] = uuid_fk("assessment_assignments.id", nullable=True)
    status: Mapped[str] = mapped_column(String(20), default="in_progress", nullable=False)
    total_score: Mapped[float | None] = mapped_column(Float, nullable=True)
    max_possible_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    started_at: Mapped[Optional[datetime]] = mapped_column(nullable=True)
    completed_at: Mapped[Optional[datetime]] = mapped_column(nullable=True)

    # Relationships
    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="attempts", lazy="selectin")
    student: Mapped["Student"] = relationship("Student", back_populates="attempts", lazy="selectin")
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


class AnswerEvaluation(Base, TimestampMixin):
    """AnswerEvaluation model - evaluated student answers."""

    __tablename__ = "answer_evaluations"

    id: Mapped[uuid_pk] = uuid_pk()
    attempt_id: Mapped[uuid_fk] = uuid_fk("student_attempts.id", nullable=False)
    question_id: Mapped[uuid_fk] = uuid_fk("quiz_questions.id", nullable=False)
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