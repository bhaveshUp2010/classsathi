"""Student mastery and learning recommendations models."""

from datetime import datetime
from typing import Optional

from sqlalchemy import ForeignKey, Float, Integer, String, Text, UniqueConstraint, JSON
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class StudentMastery(Base, TimestampMixin):
    """StudentMastery model - topic-level mastery scores with evidence."""

    __tablename__ = "student_mastery"

    __table_args__ = (
        UniqueConstraint("student_id", "topic_id", name="uq_student_topic_mastery"),
    )

    id: Mapped[uuid_pk] = uuid_pk()
    student_id: Mapped[uuid_fk] = uuid_fk("students.id", nullable=False)
    topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=False)
    mastery_score: Mapped[float] = mapped_column(Float, default=0.0, nullable=False)
    evidence_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    last_assessed_at: Mapped[Optional[datetime]] = mapped_column(nullable=True)
    misconceptions: Mapped[list[str] | None] = mapped_column(JSON, nullable=True)

    # Relationships
    student: Mapped["Student"] = relationship("Student", back_populates="mastery_records", lazy="selectin")
    topic: Mapped["Topic"] = relationship("Topic", back_populates="mastery_records", lazy="selectin")

    def __repr__(self) -> str:
        return f"<StudentMastery(student_id={self.student_id}, topic_id={self.topic_id}, score={self.mastery_score:.2f})>"


class LearningRecommendation(Base, TimestampMixin):
    """LearningRecommendation model - personalized next steps for students."""

    __tablename__ = "learning_recommendations"

    id: Mapped[uuid_pk] = uuid_pk()
    student_id: Mapped[uuid_fk] = uuid_fk("students.id", nullable=False)
    topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=False)
    action: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(Text, nullable=False)
    priority: Mapped[int] = mapped_column(Integer, default=1, nullable=False)
    status: Mapped[str] = mapped_column(String(20), default="pending", nullable=False)
    source_assessment_id: Mapped[uuid_fk] = uuid_fk("assessments.id", nullable=True)
    recommendation_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    student: Mapped["Student"] = relationship("Student", back_populates="recommendations", lazy="selectin")
    topic: Mapped["Topic"] = relationship("Topic", back_populates="recommendations", lazy="selectin")

    def __repr__(self) -> str:
        return f"<LearningRecommendation(student_id={self.student_id}, topic_id={self.topic_id}, action={self.action})>"