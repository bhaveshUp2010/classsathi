"""Seed script for demo tutor and students."""

import asyncio
from uuid import UUID, uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import async_session_maker, init_db
from app.models.tutor import Tutor
from app.models.student import Student


async def seed_demo_data(db: AsyncSession) -> None:
    """Seed demo tutor and students."""

    # Demo tutor ID (fixed for MVP)
    DEMO_TUTOR_ID = UUID("00000000-0000-0000-0000-000000000001")

    # Check if demo tutor exists
    tutor = await db.get(Tutor, DEMO_TUTOR_ID)
    if not tutor:
        tutor = Tutor(
            id=DEMO_TUTOR_ID,
            name="Priya Sharma",
            email="priya.sharma@classsaathi.demo",
            preferred_language="hinglish",
        )
        db.add(tutor)
        await db.flush()
        print(f"Created demo tutor: {tutor.name} ({tutor.email})")
    else:
        print(f"Demo tutor already exists: {tutor.name}")

    # Demo students data
    students_data = [
        {"name": "Aarav Patel", "grade": "8", "preferred_language": "hinglish"},
        {"name": "Diya Singh", "grade": "8", "preferred_language": "en"},
        {"name": "Rohan Gupta", "grade": "8", "preferred_language": "hi"},
        {"name": "Ananya Reddy", "grade": "8", "preferred_language": "en"},
        {"name": "Arjun Kumar", "grade": "8", "preferred_language": "hinglish"},
        {"name": "Meera Joshi", "grade": "8", "preferred_language": "hi"},
        {"name": "Kabir Shah", "grade": "8", "preferred_language": "en"},
        {"name": "Ishita Verma", "grade": "8", "preferred_language": "hinglish"},
        {"name": "Vivaan Agarwal", "grade": "8", "preferred_language": "hi"},
        {"name": "Saanvi Nair", "grade": "8", "preferred_language": "en"},
    ]

    for student_data in students_data:
        # Check if student already exists (by name + tutor)
        from sqlalchemy import select
        stmt = select(Student).where(
            Student.name == student_data["name"],
            Student.tutor_id == DEMO_TUTOR_ID,
        )
        result = await db.execute(stmt)
        student = result.scalar_one_or_none()

        if not student:
            student = Student(
                tutor_id=DEMO_TUTOR_ID,
                name=student_data["name"],
                grade=student_data["grade"],
                preferred_language=student_data["preferred_language"],
            )
            db.add(student)
            print(f"Created student: {student.name} (Grade {student.grade}, {student.preferred_language})")
        else:
            print(f"Student already exists: {student.name}")

    await db.commit()
    print("Demo data seeded successfully!")


async def main():
    """Main entry point."""
    await init_db()
    async with async_session_maker() as db:
        await seed_demo_data(db)


if __name__ == "__main__":
    asyncio.run(main())