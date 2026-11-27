"""Tutor service - business logic for tutor operations."""

from typing import Optional
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.tutor import Tutor
from app.schemas.tutor import TutorCreate, TutorUpdate


class TutorService:
    """Service for tutor-related operations."""

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_tutor(self, tutor_data: TutorCreate) -> Tutor:
        """Create a new tutor."""
        tutor = Tutor(
            name=tutor_data.name,
            email=tutor_data.email,
            preferred_language=tutor_data.preferred_language,
        )
        self.db.add(tutor)
        await self.db.flush()
        await self.db.refresh(tutor)
        return tutor

    async def get_tutor(self, tutor_id: UUID) -> Optional[Tutor]:
        """Get a tutor by ID."""
        return await self.db.get(Tutor, tutor_id)

    async def get_tutor_by_email(self, email: str) -> Optional[Tutor]:
        """Get a tutor by email."""
        stmt = select(Tutor).where(Tutor.email == email)
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def update_tutor(
        self,
        tutor_id: UUID,
        tutor_data: TutorUpdate,
    ) -> Optional[Tutor]:
        """Update a tutor's information."""
        tutor = await self.get_tutor(tutor_id)
        if not tutor:
            return None

        update_data = tutor_data.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(tutor, field, value)

        await self.db.flush()
        await self.db.refresh(tutor)
        return tutor