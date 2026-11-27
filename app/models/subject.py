"""Subject model."""

from sqlalchemy import String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk


class Subject(Base, TimestampMixin):
    """Subject model - Mathematics, Science, English."""

    __tablename__ = "subjects"

    id: Mapped[uuid_pk] = uuid_pk()
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)

    # Relationships
    topics: Mapped[list["Topic"]] = relationship(
        "Topic",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    lessons: Mapped[list["Lesson"]] = relationship(
        "Lesson",
        back_populates="subject",
        lazy="selectin",
    )
    learning_materials: Mapped[list["LearningMaterial"]] = relationship(
        "LearningMaterial",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    assessments: Mapped[list["Assessment"]] = relationship(
        "Assessment",
        back_populates="subject",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Subject(id={self.id}, name={self.name})>"