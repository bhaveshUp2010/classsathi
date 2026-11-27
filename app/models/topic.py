"""Topic model."""

from sqlalchemy import ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class Topic(Base, TimestampMixin):
    """Topic model - hierarchical topic structure within subjects."""

    __tablename__ = "topics"

    id: Mapped[uuid_pk] = uuid_pk()
    subject_id: Mapped[uuid_fk] = uuid_fk("subjects.id", nullable=False)
    parent_topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    grade: Mapped[str] = mapped_column(String(10), default="8", nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    subject: Mapped["Subject"] = relationship("Subject", back_populates="topics", lazy="selectin")
    parent_topic: Mapped["Topic | None"] = relationship(
        "Topic",
        remote_side="Topic.id",
        back_populates="subtopics",
        lazy="selectin",
    )
    subtopics: Mapped[list["Topic"]] = relationship(
        "Topic",
        back_populates="parent_topic",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    quiz_questions: Mapped[list["QuizQuestion"]] = relationship(
        "QuizQuestion",
        back_populates="topic",
        lazy="selectin",
    )
    mastery_records: Mapped[list["StudentMastery"]] = relationship(
        "StudentMastery",
        back_populates="topic",
        lazy="selectin",
    )
    learning_materials: Mapped[list["LearningMaterial"]] = relationship(
        "LearningMaterial",
        back_populates="topic",
        lazy="selectin",
    )
    recommendations: Mapped[list["LearningRecommendation"]] = relationship(
        "LearningRecommendation",
        back_populates="topic",
        lazy="selectin",
    )
    assessments: Mapped[list["Assessment"]] = relationship(
        "Assessment",
        back_populates="topic",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Topic(id={self.id}, name={self.name}, subject_id={self.subject_id}, grade={self.grade})>"