"""Tutor model."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk


class Tutor(Base, TimestampMixin):
    """Tutor model - primary authenticated user."""

    __tablename__ = "tutors"

    id: Mapped[uuid_pk] = uuid_pk()
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    email: Mapped[str] = mapped_column(String(255), unique=True, nullable=False, index=True)
    preferred_language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)

    # Relationships
    students: Mapped[list["Student"]] = relationship(
        "Student",
        back_populates="tutor",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    lessons: Mapped[list["Lesson"]] = relationship(
        "Lesson",
        back_populates="tutor",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Tutor(id={self.id}, name={self.name}, email={self.email})>"