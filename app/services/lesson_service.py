"""Business logic for tutor-owned lessons."""

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.lesson import Lesson, LessonStatus
from app.models.subject import Subject
from app.models.tutor import Tutor
from app.schemas.lesson import LessonCreate, LessonListResponse, LessonUpdate


class LessonService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_lessons(
        self,
        tutor_id: UUID,
        page: int,
        page_size: int,
        subject_id: UUID | None = None,
        lesson_status: LessonStatus | None = None,
    ) -> LessonListResponse:
        filters = [Lesson.tutor_id == tutor_id]
        if subject_id is not None:
            filters.append(Lesson.subject_id == subject_id)
        if lesson_status is not None:
            filters.append(Lesson.status == lesson_status)

        count_result = await self.db.execute(
            select(func.count(Lesson.id)).where(*filters)
        )
        total = count_result.scalar_one()
        result = await self.db.execute(
            select(Lesson)
            .where(*filters)
            .order_by(Lesson.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        return LessonListResponse(
            lessons=result.scalars().all(),
            total=total,
            page=page,
            page_size=page_size,
        )

    async def get_lesson(self, tutor_id: UUID, lesson_id: UUID) -> Lesson | None:
        result = await self.db.execute(
            select(Lesson).where(
                Lesson.id == lesson_id,
                Lesson.tutor_id == tutor_id,
            )
        )
        return result.scalar_one_or_none()

    async def create_lesson(self, tutor_id: UUID, data: LessonCreate) -> Lesson:
        if await self.db.get(Tutor, tutor_id) is None:
            raise ValueError("Tutor not found")
        if await self.db.get(Subject, data.subject_id) is None:
            raise ValueError("Subject not found")

        lesson = Lesson(tutor_id=tutor_id, **data.model_dump())
        self.db.add(lesson)
        await self.db.flush()
        await self.db.refresh(lesson)
        return lesson

    async def update_lesson(
        self,
        tutor_id: UUID,
        lesson_id: UUID,
        data: LessonUpdate,
    ) -> Lesson | None:
        lesson = await self.get_lesson(tutor_id, lesson_id)
        if lesson is None:
            return None

        update_data = data.model_dump(exclude_unset=True)
        subject_id = update_data.get("subject_id")
        if subject_id is not None and await self.db.get(Subject, subject_id) is None:
            raise ValueError("Subject not found")

        for field, value in update_data.items():
            setattr(lesson, field, value)
        await self.db.flush()
        await self.db.refresh(lesson)
        return lesson

    async def delete_lesson(self, tutor_id: UUID, lesson_id: UUID) -> bool:
        lesson = await self.get_lesson(tutor_id, lesson_id)
        if lesson is None:
            return False
        await self.db.delete(lesson)
        await self.db.flush()
        return True
