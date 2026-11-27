"""Quiz question model."""

from sqlalchemy import ForeignKey, String, Text, Integer, Float, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class QuizQuestion(Base, TimestampMixin):
    """QuizQuestion model - questions with rubrics for assessment."""

    __tablename__ = "quiz_questions"

    id: Mapped[uuid_pk] = uuid_pk()
    assessment_id: Mapped[uuid_fk] = uuid_fk("assessments.id", nullable=False)
    topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=False)
    question: Mapped[str] = mapped_column(Text, nullable=False)
    expected_answer: Mapped[str] = mapped_column(Text, nullable=False)
    rubric: Mapped[dict] = mapped_column(JSON, nullable=False, default=dict)
    marks: Mapped[float] = mapped_column(Float, default=1.0, nullable=False)
    difficulty: Mapped[str] = mapped_column(String(20), default="medium", nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    question_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    assessment: Mapped["Assessment"] = relationship("Assessment", back_populates="questions", lazy="selectin")
    topic: Mapped["Topic"] = relationship("Topic", back_populates="quiz_questions", lazy="selectin")
    evaluations: Mapped[list["AnswerEvaluation"]] = relationship(
        "AnswerEvaluation",
        back_populates="question",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<QuizQuestion(id={self.id}, assessment_id={self.assessment_id}, marks={self.marks})>"