"""Student service - business logic for student operations."""

from typing import Optional
from uuid import UUID

from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from app.models.student import Student
from app.models.tutor import Tutor
from app.schemas.student import StudentCreate, StudentUpdate, StudentListResponse


class StudentService:
    """Service for student-related operations."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_student(
        self,
        tutor_id: UUID,
        student_data: StudentCreate,
    ) -> Student:
        """Create a new student for a tutor."""
        # Verify tutor exists
        tutor = await self.db.get(Tutor, tutor_id)
        if not tutor:
            raise ValueError("Tutor not found")

        student = Student(
            tutor_id=tutor_id,
            name=student_data.name,
            grade=student_data.grade,
            preferred_language=student_data.preferred_language,
        )
        self.db.add(student)
        await self.db.flush()
        await self.db.refresh(student)
        return student

    async def get_student(self, tutor_id: UUID, student_id: UUID) -> Optional[Student]:
        """Get a student by ID, scoped to tutor."""
        stmt = select(Student).where(
            Student.id == student_id,
            Student.tutor_id == tutor_id,
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_students(
        self,
        tutor_id: UUID,
        page: int = 1,
        page_size: int = 20,
    ) -> StudentListResponse:
        """List students for a tutor with pagination."""
        # Count total
        count_stmt = select(func.count(Student.id)).where(Student.tutor_id == tutor_id)
        total_result = await self.db.execute(count_stmt)
        total = total_result.scalar_one()

        # Get paginated results
        stmt = (
            select(Student)
            .where(Student.tutor_id == tutor_id)
            .order_by(Student.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        result = await self.db.execute(stmt)
        students = result.scalars().all()

        return StudentListResponse(
            students=students,
            total=total,
            page=page,
            page_size=page_size,
        )

    async def update_student(
        self,
        tutor_id: UUID,
        student_id: UUID,
        student_data: StudentUpdate,
    ) -> Optional[Student]:
        """Update a student's information."""
        student = await self.get_student(tutor_id, student_id)
        if not student:
            return None

        update_data = student_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(student, field, value)

        await self.db.flush()
        await self.db.refresh(student)
        return student

    async def delete_student(self, tutor_id: UUID, student_id: UUID) -> bool:
        """Delete a student."""
        student = await self.get_student(tutor_id, student_id)
        if not student:
            return False

        await self.db.delete(student)
        await self.db.flush()
        return True