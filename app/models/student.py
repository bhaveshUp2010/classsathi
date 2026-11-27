"""Student model."""

from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class Student(Base, TimestampMixin):
    """Student model - owned by a tutor."""

    __tablename__ = "students"

    id: Mapped[uuid_pk] = uuid_pk()
    tutor_id: Mapped[uuid_fk] = uuid_fk("tutors.id", nullable=False)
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
    attempts: Mapped[list["StudentAttempt"]] = relationship(
        "StudentAttempt",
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