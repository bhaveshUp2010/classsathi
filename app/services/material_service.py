"""Business logic for shared learning materials."""

from uuid import UUID

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.material import LearningMaterial
from app.models.subject import Subject
from app.models.topic import Topic
from app.schemas.material import MaterialCreate, MaterialListResponse


class MaterialService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def list_materials(
        self,
        page: int,
        page_size: int,
        subject_id: UUID | None = None,
        topic_id: UUID | None = None,
        language: str | None = None,
    ) -> MaterialListResponse:
        filters = []
        if subject_id is not None:
            filters.append(LearningMaterial.subject_id == subject_id)
        if topic_id is not None:
            filters.append(LearningMaterial.topic_id == topic_id)
        if language is not None:
            filters.append(LearningMaterial.language == language)

        count_result = await self.db.execute(
            select(func.count(LearningMaterial.id)).where(*filters)
        )
        total = count_result.scalar_one()
        result = await self.db.execute(
            select(LearningMaterial)
            .where(*filters)
            .order_by(LearningMaterial.created_at.desc())
            .offset((page - 1) * page_size)
            .limit(page_size)
        )
        return MaterialListResponse(
            materials=result.scalars().all(),
            total=total,
            page=page,
            page_size=page_size,
        )

    async def get_material(self, material_id: UUID) -> LearningMaterial | None:
        return await self.db.get(LearningMaterial, material_id)

    async def create_material(self, data: MaterialCreate) -> LearningMaterial:
        subject = await self.db.get(Subject, data.subject_id)
        if subject is None:
            raise ValueError("Subject not found")

        if data.topic_id is not None:
            topic = await self.db.get(Topic, data.topic_id)
            if topic is None or topic.subject_id != data.subject_id:
                raise ValueError("Topic not found for the specified subject")

        material = LearningMaterial(**data.model_dump())
        self.db.add(material)
        await self.db.flush()
        await self.db.refresh(material)
        return material

    async def delete_material(self, material_id: UUID) -> bool:
        material = await self.get_material(material_id)
        if material is None:
            return False
        await self.db.delete(material)
        await self.db.flush()
        return True
