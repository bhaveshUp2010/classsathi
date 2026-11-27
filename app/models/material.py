"""Learning material model for RAG."""

from sqlalchemy import ForeignKey, String, Text, JSON
from sqlalchemy.dialects.postgresql import VECTOR
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDMixin


class LearningMaterial(Base, UUIDMixin, TimestampMixin):
    """LearningMaterial model - educational content for RAG retrieval."""

    __tablename__ = "learning_materials"

    subject_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("subjects.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    topic_id: Mapped[UUIDMixin.id.type | None] = mapped_column(  # type: ignore[assignment]
        ForeignKey("topics.id", ondelete="SET NULL"),
        nullable=True,
        index=True,
    )
    content: Mapped[str] = mapped_column(Text, nullable=False)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    source: Mapped[str | None] = mapped_column(String(200), nullable=True)
    embedding: Mapped[list[float] | None] = mapped_column(VECTOR(768), nullable=True)
    material_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    subject: Mapped["Subject"] = relationship("Subject", back_populates="learning_materials", lazy="selectin")
    topic: Mapped["Topic | None"] = relationship("Topic", back_populates="learning_materials", lazy="selectin")

    def __repr__(self) -> str:
        return f"<LearningMaterial(id={self.id}, subject_id={self.subject_id}, topic_id={self.topic_id}, language={self.language})>"