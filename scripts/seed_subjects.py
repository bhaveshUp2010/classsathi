"""Seed script for subjects and topics."""

import asyncio
from uuid import UUID, uuid4

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import async_session_maker, init_db
from app.models.subject import Subject
from app.models.topic import Topic


async def seed_subjects_and_topics(db: AsyncSession) -> None:
    """Seed subjects and topics for Class 8."""

    # Define subjects with their topics
    subjects_data = [
        {
            "name": "Mathematics",
            "description": "Class 8 Mathematics covering algebra, geometry, and data handling",
            "topics": [
                {"name": "Rational Numbers", "grade": "8", "description": "Properties and operations on rational numbers"},
                {"name": "Linear Equations in One Variable", "grade": "8", "description": "Solving linear equations with one variable"},
                {"name": "Understanding Quadrilaterals", "grade": "8", "description": "Properties of quadrilaterals and polygons"},
                {"name": "Practical Geometry", "grade": "8", "description": "Construction of quadrilaterals"},
                {"name": "Data Handling", "grade": "8", "description": "Organizing and interpreting data"},
                {"name": "Squares and Square Roots", "grade": "8", "description": "Finding squares and square roots"},
                {"name": "Cubes and Cube Roots", "grade": "8", "description": "Finding cubes and cube roots"},
                {"name": "Comparing Quantities", "grade": "8", "description": "Ratios, percentages, profit/loss, compound interest"},
                {"name": "Algebraic Expressions and Identities", "grade": "8", "description": "Algebraic expressions, identities, and factorization"},
                {"name": "Visualizing Solid Shapes", "grade": "8", "description": "3D shapes, faces, edges, vertices"},
                {"name": "Mensuration", "grade": "8", "description": "Area and volume of 2D and 3D shapes"},
                {"name": "Exponents and Powers", "grade": "8", "description": "Laws of exponents, negative exponents"},
                {"name": "Direct and Inverse Proportions", "grade": "8", "description": "Understanding proportional relationships"},
                {"name": "Factorization", "grade": "8", "description": "Factorization of algebraic expressions"},
                {"name": "Introduction to Graphs", "grade": "8", "description": "Reading and plotting graphs"},
                {"name": "Playing with Numbers", "grade": "8", "description": "Number patterns and divisibility tests"},
            ],
        },
        {
            "name": "Science",
            "description": "Class 8 Science covering physics, chemistry, and biology",
            "topics": [
                {"name": "Crop Production and Management", "grade": "8", "description": "Agricultural practices and crop management"},
                {"name": "Microorganisms: Friend and Foe", "grade": "8", "description": "Beneficial and harmful microorganisms"},
                {"name": "Synthetic Fibres and Plastics", "grade": "8", "description": "Types and properties of synthetic materials"},
                {"name": "Materials: Metals and Non-Metals", "grade": "8", "description": "Physical and chemical properties of metals and non-metals"},
                {"name": "Coal and Petroleum", "grade": "8", "description": "Formation and uses of fossil fuels"},
                {"name": "Combustion and Flame", "grade": "8", "description": "Process of combustion, types of flames"},
                {"name": "Conservation of Plants and Animals", "grade": "8", "description": "Biodiversity and conservation methods"},
                {"name": "Cell Structure and Functions", "grade": "8", "description": "Cell organelles and their functions"},
                {"name": "Reproduction in Animals", "grade": "8", "description": "Modes of reproduction in animals"},
                {"name": "Reaching the Age of Adolescence", "grade": "8", "description": "Changes during adolescence"},
                {"name": "Force and Pressure", "grade": "8", "description": "Types of forces, pressure in fluids"},
                {"name": "Friction", "grade": "8", "description": "Types of friction, advantages and disadvantages"},
                {"name": "Sound", "grade": "8", "description": "Production and propagation of sound"},
                {"name": "Chemical Effects of Electric Current", "grade": "8", "description": "Electrolysis and electroplating"},
                {"name": "Some Natural Phenomena", "grade": "8", "description": "Lightning, earthquakes, and safety measures"},
                {"name": "Light", "grade": "8", "description": "Reflection, refraction, and optical instruments"},
                {"name": "Stars and the Solar System", "grade": "8", "description": "Celestial bodies and space exploration"},
                {"name": "Pollution of Air and Water", "grade": "8", "description": "Causes and prevention of air and water pollution"},
            ],
        },
        {
            "name": "English",
            "description": "Class 8 English covering grammar, literature, and writing skills",
            "topics": [
                {"name": "Reading Comprehension", "grade": "8", "description": "Understanding and analyzing texts"},
                {"name": "Grammar - Tenses", "grade": "8", "description": "Present, past, future tenses and their uses"},
                {"name": "Grammar - Parts of Speech", "grade": "8", "description": "Nouns, pronouns, verbs, adjectives, adverbs, prepositions, conjunctions, interjections"},
                {"name": "Grammar - Active and Passive Voice", "grade": "8", "description": "Converting between active and passive voice"},
                {"name": "Grammar - Direct and Indirect Speech", "grade": "8", "description": "Reported speech rules and transformations"},
                {"name": "Grammar - Modals", "grade": "8", "description": "Can, could, may, might, must, should, would"},
                {"name": "Grammar - Subject-Verb Agreement", "grade": "8", "description": "Rules for matching subjects and verbs"},
                {"name": "Grammar - Clauses", "grade": "8", "description": "Independent and dependent clauses"},
                {"name": "Vocabulary - Synonyms and Antonyms", "grade": "8", "description": "Building vocabulary through word relationships"},
                {"name": "Vocabulary - Idioms and Phrases", "grade": "8", "description": "Common idiomatic expressions"},
                {"name": "Writing - Formal Letters", "grade": "8", "description": "Structure and format of formal letters"},
                {"name": "Writing - Informal Letters", "grade": "8", "description": "Structure and format of informal letters"},
                {"name": "Writing - Diary Entry", "grade": "8", "description": "Format and style of diary writing"},
                {"name": "Writing - Story Writing", "grade": "8", "description": "Elements of narrative writing"},
                {"name": "Writing - Notice Writing", "grade": "8", "description": "Format and content of notices"},
                {"name": "Literature - Prose", "grade": "8", "description": "Understanding prose texts and themes"},
                {"name": "Literature - Poetry", "grade": "8", "description": "Understanding poems, poetic devices, and themes"},
            ],
        },
    ]

    for subject_data in subjects_data:
        # Check if subject already exists
        from sqlalchemy import select
        stmt = select(Subject).where(Subject.name == subject_data["name"])
        result = await db.execute(stmt)
        subject = result.scalar_one_or_none()

        if not subject:
            subject = Subject(
                name=subject_data["name"],
                description=subject_data["description"],
            )
            db.add(subject)
            await db.flush()

        # Add topics
        for topic_data in subject_data["topics"]:
            stmt = select(Topic).where(
                Topic.name == topic_data["name"],
                Topic.subject_id == subject.id,
            )
            result = await db.execute(stmt)
            topic = result.scalar_one_or_none()

            if not topic:
                topic = Topic(
                    subject_id=subject.id,
                    name=topic_data["name"],
                    grade=topic_data["grade"],
                    description=topic_data["description"],
                )
                db.add(topic)

    await db.commit()
    print("Subjects and topics seeded successfully!")


async def main():
    """Main entry point."""
    await init_db()
    async with async_session_maker() as db:
        await seed_subjects_and_topics(db)


if __name__ == "__main__":
    asyncio.run(main())