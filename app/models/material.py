"""Learning material model for RAG."""

from sqlalchemy import ForeignKey, String, Text, JSON
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class LearningMaterial(Base, TimestampMixin):
    """LearningMaterial model - educational content for RAG retrieval."""

    __tablename__ = "learning_materials"

    id: Mapped[uuid_pk] = uuid_pk()
    subject_id: Mapped[uuid_fk] = uuid_fk("subjects.id", nullable=False)
    topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=True)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    source: Mapped[str | None] = mapped_column(String(200), nullable=True)
    embedding: Mapped[list[float] | None] = mapped_column(Vector(768), nullable=True)
    material_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    subject: Mapped["Subject"] = relationship("Subject", back_populates="learning_materials", lazy="selectin")
    topic: Mapped["Topic | None"] = relationship("Topic", back_populates="learning_materials", lazy="selectin")

    def __repr__(self) -> str:
        return f"<LearningMaterial(id={self.id}, subject_id={self.subject_id}, topic_id={self.topic_id}, language={self.language})>"