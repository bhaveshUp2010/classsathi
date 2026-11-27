"""Seed script for demo tutors and students."""

import asyncio
from uuid import UUID, uuid4

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import async_session_maker, init_db
from app.models.tutor import Tutor
from app.models.student import Student


async def seed_tutors(db: AsyncSession) -> None:
    """Seed multiple demo tutors with their students."""

    # Demo tutors data - 10 tutors
    tutors_data = [
        {
            "id": UUID("00000000-0000-0000-0000-000000000001"),
            "name": "Priya Sharma",
            "email": "priya.sharma@classsaathi.demo",
            "preferred_language": "hinglish",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000002"),
            "name": "Rajesh Kumar",
            "email": "rajesh.kumar@classsaathi.demo",
            "preferred_language": "hi",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000003"),
            "name": "Anita Desai",
            "email": "anita.desai@classsaathi.demo",
            "preferred_language": "en",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000004"),
            "name": "Vikram Singh",
            "email": "vikram.singh@classsaathi.demo",
            "preferred_language": "hinglish",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000005"),
            "name": "Sunita Patel",
            "email": "sunita.patel@classsaathi.demo",
            "preferred_language": "gu",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000006"),
            "name": "Amit Joshi",
            "email": "amit.joshi@classsaathi.demo",
            "preferred_language": "en",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000007"),
            "name": "Kavita Reddy",
            "email": "kavita.reddy@classsaathi.demo",
            "preferred_language": "te",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000008"),
            "name": "Deepak Agarwal",
            "email": "deepak.agarwal@classsaathi.demo",
            "preferred_language": "hi",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000009"),
            "name": "Meera Nair",
            "email": "meera.nair@classsaathi.demo",
            "preferred_language": "ml",
        },
        {
            "id": UUID("00000000-0000-0000-0000-000000000010"),
            "name": "Sanjay Verma",
            "email": "sanjay.verma@classsaathi.demo",
            "preferred_language": "hinglish",
        },
    ]

    # Students per tutor - different sets for each tutor
    students_by_tutor = {
        UUID("00000000-0000-0000-0000-000000000001"): [
            {"name": "Aarav Patel", "grade": "8", "preferred_language": "hinglish"},
            {"name": "Diya Singh", "grade": "8", "preferred_language": "en"},
            {"name": "Rohan Gupta", "grade": "8", "preferred_language": "hi"},
            {"name": "Ananya Reddy", "grade": "8", "preferred_language": "en"},
            {"name": "Arjun Kumar", "grade": "8", "preferred_language": "hinglish"},
        ],
        UUID("00000000-0000-0000-0000-000000000002"): [
            {"name": "Rahul Sharma", "grade": "7", "preferred_language": "hi"},
            {"name": "Pooja Verma", "grade": "7", "preferred_language": "hinglish"},
            {"name": "Suresh Yadav", "grade": "7", "preferred_language": "hi"},
            {"name": "Lakshmi Devi", "grade": "7", "preferred_language": "hi"},
        ],
        UUID("00000000-0000-0000-0000-000000000003"): [
            {"name": "Emily Chen", "grade": "9", "preferred_language": "en"},
            {"name": "James Wilson", "grade": "9", "preferred_language": "en"},
            {"name": "Sarah Johnson", "grade": "9", "preferred_language": "en"},
        ],
        UUID("00000000-0000-0000-0000-000000000004"): [
            {"name": "Karan Singh", "grade": "10", "preferred_language": "hinglish"},
            {"name": "Priyanka Kaur", "grade": "10", "preferred_language": "hi"},
            {"name": "Harpreet Singh", "grade": "10", "preferred_language": "en"},
            {"name": "Gurpreet Kaur", "grade": "10", "preferred_language": "hinglish"},
        ],
        UUID("00000000-0000-0000-0000-000000000005"): [
            {"name": "Het Patel", "grade": "8", "preferred_language": "gu"},
            {"name": "Dhwani Shah", "grade": "8", "preferred_language": "gu"},
            {"name": "Raj Patel", "grade": "8", "preferred_language": "en"},
        ],
        UUID("00000000-0000-0000-0000-000000000006"): [
            {"name": "Neha Joshi", "grade": "11", "preferred_language": "en"},
            {"name": "Rohan Joshi", "grade": "11", "preferred_language": "en"},
        ],
        UUID("00000000-0000-0000-0000-000000000007"): [
            {"name": "Sai Reddy", "grade": "9", "preferred_language": "te"},
            {"name": "Lakshmi Reddy", "grade": "9", "preferred_language": "te"},
            {"name": "Venkat Rao", "grade": "9", "preferred_language": "en"},
        ],
        UUID("00000000-0000-0000-0000-000000000008"): [
            {"name": "Vikram Agarwal", "grade": "7", "preferred_language": "hi"},
            {"name": "Sita Agarwal", "grade": "7", "preferred_language": "hi"},
            {"name": "Ram Kumar", "grade": "7", "preferred_language": "hinglish"},
        ],
        UUID("00000000-0000-0000-0000-000000000009"): [
            {"name": "Arjun Nair", "grade": "8", "preferred_language": "ml"},
            {"name": "Maya Nair", "grade": "8", "preferred_language": "en"},
        ],
        UUID("00000000-0000-0000-0000-000000000010"): [
            {"name": "Amit Verma", "grade": "6", "preferred_language": "hinglish"},
            {"name": "Sunita Verma", "grade": "6", "preferred_language": "hi"},
            {"name": "Rajesh Verma", "grade": "6", "preferred_language": "en"},
            {"name": "Priya Verma", "grade": "6", "preferred_language": "hinglish"},
        ],
    }

    for tutor_data in tutors_data:
        tutor_id = tutor_data["id"]

        # Check if tutor exists
        tutor = await db.get(Tutor, tutor_id)
        if not tutor:
            tutor = Tutor(
                id=tutor_id,
                name=tutor_data["name"],
                email=tutor_data["email"],
                preferred_language=tutor_data["preferred_language"],
            )
            db.add(tutor)
            await db.flush()
            print(f"Created tutor: {tutor.name} ({tutor.email})")
        else:
            print(f"Tutor already exists: {tutor.name}")

        # Add students for this tutor
        students_data = students_by_tutor.get(tutor_id, [])
        for student_data in students_data:
            stmt = select(Student).where(
                Student.name == student_data["name"],
                Student.tutor_id == tutor_id,
            )
            result = await db.execute(stmt)
            student = result.scalar_one_or_none()

            if not student:
                student = Student(
                    tutor_id=tutor_id,
                    name=student_data["name"],
                    grade=student_data["grade"],
                    preferred_language=student_data["preferred_language"],
                )
                db.add(student)
                print(f"  Created student: {student.name} (Grade {student.grade}, {student.preferred_language})")
            else:
                print(f"  Student already exists: {student.name}")

    await db.commit()
    print("\nAll tutors and students seeded successfully!")


async def main():
    """Main entry point."""
    await init_db()
    async with async_session_maker() as db:
        await seed_tutors(db)


if __name__ == "__main__":
    asyncio.run(main())