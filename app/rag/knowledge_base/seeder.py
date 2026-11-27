"""Knowledge base seeder for educational RAG module."""

import asyncio
from typing import List
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.subject import Subject
from app.models.topic import Topic
from app.models.user import User
from app.rag.knowledge_base.ncert_loader import NCERTLoader
from app.rag.knowledge_base.supplemental_loader import SupplementalLoader


class KnowledgeBaseSeeder:
    """Seeds the RAG knowledge base with NCERT and supplemental content."""

    def __init__(
        self,
        db: AsyncSession,
        ncert_base_path: str | None = None,
        supplemental_base_path: str | None = None,
    ):
        self.db = db
        self.ncert_loader = NCERTLoader(db, ncert_base_path)
        self.supplemental_loader = SupplementalLoader(db, supplemental_base_path)

    async def seed_all(
        self,
        tutor_id: UUID,
        language: str = "en",
    ) -> dict[str, List[UUID]]:
        """Seed all Class 8 subjects with NCERT and supplemental content."""
        results = {
            "mathematics_ncert": [],
            "science_ncert": [],
            "english_ncert": [],
            "mathematics_supplemental": [],
            "science_supplemental": [],
            "english_supplemental": [],
        }

        # Get or create subjects
        math_subject = await self._get_or_create_subject("Mathematics", "MATH")
        science_subject = await self._get_or_create_subject("Science", "SCI")
        english_subject = await self._get_or_create_subject("English", "ENG")

        # Ensure topics exist for each subject
        await self._ensure_topics_exist(math_subject.id)
        await self._ensure_topics_exist(science_subject.id)
        await self._ensure_topics_exist(english_subject.id)

        print(f"Seeding knowledge base for tutor {tutor_id}...")

        # Load NCERT content
        print("Loading NCERT Mathematics...")
        results["mathematics_ncert"] = await self.ncert_loader.load_math_textbook(
            tutor_id, math_subject.id, language
        )
        print(f"  Loaded {len(results['mathematics_ncert'])} chapters")

        print("Loading NCERT Science...")
        results["science_ncert"] = await self.ncert_loader.load_science_textbook(
            tutor_id, science_subject.id, language
        )
        print(f"  Loaded {len(results['science_ncert'])} chapters")

        print("Loading NCERT English...")
        results["english_ncert"] = await self.ncert_loader.load_english_textbook(
            tutor_id, english_subject.id, language
        )
        print(f"  Loaded {len(results['english_ncert'])} chapters")

        # Load supplemental content
        print("Loading Supplemental Mathematics...")
        results["mathematics_supplemental"] = await self.supplemental_loader.load_mathematics_supplemental(
            tutor_id, math_subject.id, language
        )
        print(f"  Loaded {len(results['mathematics_supplemental'])} documents")

        print("Loading Supplemental Science...")
        results["science_supplemental"] = await self.supplemental_loader.load_science_supplemental(
            tutor_id, science_subject.id, language
        )
        print(f"  Loaded {len(results['science_supplemental'])} documents")

        print("Loading Supplemental English...")
        results["english_supplemental"] = await self.supplemental_loader.load_english_supplemental(
            tutor_id, english_subject.id, language
        )
        print(f"  Loaded {len(results['english_supplemental'])} documents")

        total = sum(len(v) for v in results.values())
        print(f"\nSeeding complete! Total documents: {total}")

        return results

    async def _get_or_create_subject(self, name: str, code: str) -> Subject:
        """Get existing subject or create new one."""
        stmt = select(Subject).where(Subject.code == code)
        result = await self.db.execute(stmt)
        subject = result.scalar_one_or_none()

        if not subject:
            subject = Subject(name=name, code=code, description=f"Class 8 {name} Curriculum")
            self.db.add(subject)
            await self.db.flush()

        return subject

    async def _ensure_topics_exist(self, subject_id: UUID) -> None:
        """Ensure all NCERT chapter topics exist for a subject."""
        from app.rag.knowledge_base.ncert_loader import NCERTLoader

        loader = NCERTLoader(self.db)

        # Determine subject type and get chapter mappings
        subject = await self.db.get(Subject, subject_id)
        if not subject:
            return

        chapter_map = {}
        if subject.code == "MATH":
            chapter_map = loader.MATH_CHAPTERS
        elif subject.code == "SCI":
            chapter_map = loader.SCIENCE_CHAPTERS
        elif subject.code == "ENG":
            chapter_map = {**loader.ENGLISH_HONEYDEW_CHAPTERS, **loader.ENGLISH_SUPPLEMENTARY_CHAPTERS}

        # Create topics for each chapter
        for chapter_num, chapter_name in chapter_map.items():
            stmt = select(Topic).where(
                Topic.subject_id == subject_id,
                Topic.name == chapter_name
            )
            result = await self.db.execute(stmt)
            topic = result.scalar_one_or_none()

            if not topic:
                topic = Topic(
                    subject_id=subject_id,
                    name=chapter_name,
                    description=f"NCERT Class 8 {subject.name} - Chapter {chapter_num}: {chapter_name}",
                    order=chapter_num,
                )
                self.db.add(topic)

        await self.db.flush()


async def seed_knowledge_base(
    db: AsyncSession,
    tutor_id: UUID,
    ncert_base_path: str | None = None,
    supplemental_base_path: str | None = None,
    language: str = "en",
) -> dict[str, List[UUID]]:
    """Convenience function to seed the knowledge base."""
    seeder = KnowledgeBaseSeeder(db, ncert_base_path, supplemental_base_path)
    return await seeder.seed_all(tutor_id, language)


async def get_or_create_default_tutor(db: AsyncSession) -> UUID:
    """Get or create a default tutor for seeding."""
    from sqlalchemy import select
    from app.models.user import UserRole

    stmt = select(User).where(User.role == UserRole.TUTOR).limit(1)
    result = await db.execute(stmt)
    tutor = result.scalar_one_or_none()

    if not tutor:
        tutor = User(
            email="tutor@classsaathi.demo",
            full_name="Demo Tutor",
            role=UserRole.TUTOR,
            is_active=True,
        )
        # Set a simple password hash for demo
        from app.core.security import get_password_hash
        tutor.hashed_password = get_password_hash("demo123")
        db.add(tutor)
        await db.flush()

    return tutor.id