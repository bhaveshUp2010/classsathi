import asyncio
from uuid import UUID

from sqlalchemy import select

from app.db.session import get_db_context
from app.models.tutor import Tutor


DEMO_TUTOR_ID = UUID("00000000-0000-0000-0000-000000000001")


async def seed_demo_tutor():
    async with get_db_context() as db:

        result = await db.execute(
            select(Tutor).where(Tutor.id == DEMO_TUTOR_ID)
        )

        tutor = result.scalar_one_or_none()

        if tutor:
            print("Demo tutor already exists.")
            return

        tutor = Tutor(
            id=DEMO_TUTOR_ID,
            name="Demo Tutor",
            email="demo@classsaathi.com",
            preferred_language="en",
        )

        db.add(tutor)

        print("Demo tutor created successfully.")


if __name__ == "__main__":
    asyncio.run(seed_demo_tutor())