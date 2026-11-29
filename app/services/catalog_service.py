"""Business logic for the shared subject and topic catalog."""

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.subject import Subject
from app.models.topic import Topic
from app.schemas.catalog import SubjectListResponse, TopicListResponse


class CatalogService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_subjects(self, page: int, page_size: int) -> SubjectListResponse:
        count_result = await self.db.execute(select(func.count(Subject.id)))
        total = count_result.scalar_one()

        result = await self.db.execute(
            select(Subject)
            .order_by(Subject.name)
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        return SubjectListResponse(
            subjects=result.scalars().all(),
            total=total,
            page=page,
            page_size=page_size,
        )

    async def get_subject(self, subject_id: UUID) -> Subject | None:
        return await self.db.get(Subject, subject_id)

    async def list_subject_topics(
        self,
        subject_id: UUID,
        page: int,
        page_size: int,
    ) -> TopicListResponse | None:
        if await self.db.get(Subject, subject_id) is None:
            return None

        count_result = await self.db.execute(
            select(func.count(Topic.id)).where(Topic.subject_id == subject_id)
        )
        total = count_result.scalar_one()

        result = await self.db.execute(
            select(Topic)
            .where(Topic.subject_id == subject_id)
            .order_by(Topic.grade, Topic.name)
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        return TopicListResponse(
            topics=result.scalars().all(),
            total=total,
            page=page,
            page_size=page_size,
        )

    async def get_topic(self, topic_id: UUID) -> Topic | None:
        return await self.db.get(Topic, topic_id)
