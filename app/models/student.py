"""Student model."""

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, UUIDMixin


class Student(Base, UUIDMixin, TimestampMixin):
    """Student model - owned by a tutor."""

    __tablename__ = "students"

    tutor_id: Mapped[UUIDMixin.id.type] = mapped_column(  # type: ignore[assignment]
        ForeignKey("tutors.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    grade: Mapped[str] = mapped_column(String(10), default="8", nullable=False)
    preferred_language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)

    # Relationships
    tutor: Mapped["Tutor"] = relationship("Tutor", back_populates="students", lazy="selectin")
    assessment_assignments: Mapped[list["AssessmentAssignment"]] = relationship(
        "AssessmentAssignment",
        back_populates="student",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    mastery_records: Mapped[list["StudentMastery"]] = relationship(
        "StudentMastery",
        back_populates="student",
        cascade="all, delete-orphan",
        lazy="selectin",
    )
    recommendations: Mapped[list["LearningRecommendation"]] = relationship(
        "LearningRecommendation",
        back_populates="student",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<Student(id={self.id}, name={self.name}, grade={self.grade}, tutor_id={self.tutor_id})>"