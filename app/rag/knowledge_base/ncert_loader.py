"""NCERT textbook loader for educational RAG knowledge base."""

import os
import re
from pathlib import Path
from typing import List
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.rag.services.ingestion import DocumentIngestionService
from app.rag.utils.text_processing import clean_text, remove_page_numbers, split_by_headings
from app.models.subject import Subject
from app.models.topic import Topic


class NCERTLoader:
    """Loader for NCERT textbook content."""

    # NCERT Class 8 chapter mappings
    MATH_CHAPTERS = {
        1: "Rational Numbers",
        2: "Linear Equations in One Variable",
        3: "Understanding Quadrilaterals",
        4: "Practical Geometry",
        5: "Data Handling",
        6: "Squares and Square Roots",
        7: "Cubes and Cube Roots",
        8: "Comparing Quantities",
        9: "Algebraic Expressions and Identities",
        10: "Visualising Solid Shapes",
        11: "Mensuration",
        12: "Exponents and Powers",
        13: "Direct and Inverse Proportions",
        14: "Factorisation",
        15: "Introduction to Graphs",
        16: "Playing with Numbers",
    }

    SCIENCE_CHAPTERS = {
        1: "Crop Production and Management",
        2: "Microorganisms: Friend and Foe",
        3: "Synthetic Fibres and Plastics",
        4: "Materials: Metals and Non-Metals",
        5: "Coal and Petroleum",
        6: "Combustion and Flame",
        7: "Conservation of Plants and Animals",
        8: "Cell - Structure and Functions",
        9: "Reproduction in Animals",
        10: "Reaching the Age of Adolescence",
        11: "Force and Pressure",
        12: "Friction",
        13: "Sound",
        14: "Chemical Effects of Electric Current",
        15: "Some Natural Phenomena",
        16: "Light",
        17: "Stars and the Solar System",
        18: "Pollution of Air and Water",
    }

    ENGLISH_HONEYDEW_CHAPTERS = {
        1: "The Best Christmas Present in the World",
        2: "The Tsunami",
        3: "Glimpses of the Past",
        4: "Bepin Choudhury's Lapse of Memory",
        5: "The Summit Within",
        6: "This is Jody's Fawn",
        7: "A Visit to Cambridge",
        8: "A Short Monsoon Diary",
        9: "The Great Stone Face I",
        10: "The Great Stone Face II",
    }

    ENGLISH_SUPPLEMENTARY_CHAPTERS = {
        1: "How the Camel Got His Hump",
        2: "Children at Work",
        3: "The Selfish Giant",
        4: "The Treasure Within",
        5: "Princess September",
        6: "The Fight",
        7: "The Open Window",
        8: "Jalebis",
        9: "The Comet I",
        10: "The Comet II",
    }

    def __init__(self, db: AsyncSession, ncert_base_path: str | None = None):
        self.db = db
        self.ingestion_service = DocumentIngestionService(db)
        self.ncert_base_path = Path(ncert_base_path) if ncert_base_path else Path("data/ncert")

    async def load_math_textbook(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        language: str = "en",
    ) -> List[UUID]:
        """Load NCERT Class 8 Mathematics textbook."""
        document_ids = []

        for chapter_num, chapter_name in self.MATH_CHAPTERS.items():
            # Try to find PDF or text file
            content = await self._load_chapter_content("mathematics", chapter_num, chapter_name, language)
            if content:
                # Find or create topic
                topic = await self._get_or_create_topic(subject_id, chapter_name)

                document = await self.ingestion_service.ingest_from_text(
                    tutor_id=tutor_id,
                    subject_id=subject_id,
                    topic_id=topic.id if topic else None,
                    title=f"NCERT Class 8 Mathematics - Chapter {chapter_num}: {chapter_name}",
                    content=content,
                    source_type="ncert",
                    source_path=f"ncert/class8/math/chapter_{chapter_num}.pdf",
                    language=language,
                    document_metadata={
                        "chapter_number": chapter_num,
                        "chapter_name": chapter_name,
                        "subject": "Mathematics",
                        "grade": "8",
                        "board": "CBSE",
                    },
                )
                document_ids.append(document.id)

        return document_ids

    async def load_science_textbook(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        language: str = "en",
    ) -> List[UUID]:
        """Load NCERT Class 8 Science textbook."""
        document_ids = []

        for chapter_num, chapter_name in self.SCIENCE_CHAPTERS.items():
            content = await self._load_chapter_content("science", chapter_num, chapter_name, language)
            if content:
                topic = await self._get_or_create_topic(subject_id, chapter_name)

                document = await self.ingestion_service.ingest_from_text(
                    tutor_id=tutor_id,
                    subject_id=subject_id,
                    topic_id=topic.id if topic else None,
                    title=f"NCERT Class 8 Science - Chapter {chapter_num}: {chapter_name}",
                    content=content,
                    source_type="ncert",
                    source_path=f"ncert/class8/science/chapter_{chapter_num}.pdf",
                    language=language,
                    document_metadata={
                        "chapter_number": chapter_num,
                        "chapter_name": chapter_name,
                        "subject": "Science",
                        "grade": "8",
                        "board": "CBSE",
                    },
                )
                document_ids.append(document.id)

        return document_ids

    async def load_english_textbook(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        language: str = "en",
    ) -> List[UUID]:
        """Load NCERT Class 8 English textbooks (Honeydew + It So Happened)."""
        document_ids = []

        # Honeydew (main textbook)
        for chapter_num, chapter_name in self.ENGLISH_HONEYDEW_CHAPTERS.items():
            content = await self._load_chapter_content("english/honeydew", chapter_num, chapter_name, language)
            if content:
                topic = await self._get_or_create_topic(subject_id, chapter_name)

                document = await self.ingestion_service.ingest_from_text(
                    tutor_id=tutor_id,
                    subject_id=subject_id,
                    topic_id=topic.id if topic else None,
                    title=f"NCERT Class 8 English (Honeydew) - Chapter {chapter_num}: {chapter_name}",
                    content=content,
                    source_type="ncert",
                    source_path=f"ncert/class8/english/honeydew/chapter_{chapter_num}.pdf",
                    language=language,
                    document_metadata={
                        "chapter_number": chapter_num,
                        "chapter_name": chapter_name,
                        "book": "Honeydew",
                        "subject": "English",
                        "grade": "8",
                        "board": "CBSE",
                    },
                )
                document_ids.append(document.id)

        # It So Happened (supplementary reader)
        for chapter_num, chapter_name in self.ENGLISH_SUPPLEMENTARY_CHAPTERS.items():
            content = await self._load_chapter_content("english/it_so_happened", chapter_num, chapter_name, language)
            if content:
                topic = await self._get_or_create_topic(subject_id, chapter_name)

                document = await self.ingestion_service.ingest_from_text(
                    tutor_id=tutor_id,
                    subject_id=subject_id,
                    topic_id=topic.id if topic else None,
                    title=f"NCERT Class 8 English (It So Happened) - Chapter {chapter_num}: {chapter_name}",
                    content=content,
                    source_type="ncert",
                    source_path=f"ncert/class8/english/it_so_happened/chapter_{chapter_num}.pdf",
                    language=language,
                    document_metadata={
                        "chapter_number": chapter_num,
                        "chapter_name": chapter_name,
                        "book": "It So Happened",
                        "subject": "English",
                        "grade": "8",
                        "board": "CBSE",
                    },
                )
                document_ids.append(document.id)

        return document_ids

    async def _load_chapter_content(
        self,
        subject_dir: str,
        chapter_num: int,
        chapter_name: str,
        language: str,
    ) -> str | None:
        """Load chapter content from file (PDF or text)."""
        # Try multiple file formats
        possible_paths = [
            self.ncert_base_path / subject_dir / f"chapter_{chapter_num}.pdf",
            self.ncert_base_path / subject_dir / f"chapter_{chapter_num}.txt",
            self.ncert_base_path / subject_dir / f"{chapter_num}_{chapter_name.lower().replace(' ', '_')}.pdf",
            self.ncert_base_path / subject_dir / f"{chapter_num}_{chapter_name.lower().replace(' ', '_')}.txt",
        ]

        for path in possible_paths:
            if path.exists():
                if path.suffix == ".pdf":
                    return await self._extract_pdf_text(path)
                elif path.suffix == ".txt":
                    return path.read_text(encoding="utf-8")

        # If no file found, return placeholder content for development
        return self._get_placeholder_content(subject_dir, chapter_num, chapter_name)

    async def _extract_pdf_text(self, pdf_path: Path) -> str:
        """Extract text from PDF using pypdf."""
        try:
            import pypdf
            reader = pypdf.PdfReader(str(pdf_path))
            text_parts = []
            for page in reader.pages:
                text = page.extract_text()
                if text:
                    text_parts.append(text)
            full_text = "\n\n".join(text_parts)
            # Clean up
            full_text = remove_page_numbers(full_text)
            full_text = clean_text(full_text)
            return full_text
        except Exception as e:
            print(f"Error extracting PDF {pdf_path}: {e}")
            return ""

    def _get_placeholder_content(self, subject_dir: str, chapter_num: int, chapter_name: str) -> str:
        """Return placeholder content for development when PDFs not available."""
        placeholders = {
            "mathematics": f"""Chapter {chapter_num}: {chapter_name}

This is placeholder content for NCERT Class 8 Mathematics Chapter {chapter_num}: {chapter_name}.

Key Concepts:
1. Introduction to {chapter_name}
2. Fundamental principles and definitions
3. Solved examples with step-by-step solutions
4. Practice exercises with varying difficulty levels
5. Real-world applications of {chapter_name}

Learning Objectives:
- Understand the core concepts of {chapter_name}
- Apply mathematical reasoning to solve problems
- Develop problem-solving strategies
- Connect mathematical concepts to real-life situations

Examples:
Example 1: Basic problem demonstrating {chapter_name} concept
Example 2: Intermediate application
Example 3: Advanced problem with multiple steps

Exercises:
Exercise 1.1: Basic practice questions
Exercise 1.2: Application-based questions
Exercise 1.3: Higher-order thinking questions

Summary:
This chapter covers the essential concepts of {chapter_name} that form the foundation for higher mathematics.""",

            "science": f"""Chapter {chapter_num}: {chapter_name}

This is placeholder content for NCERT Class 8 Science Chapter {chapter_num}: {chapter_name}.

Key Concepts:
1. Introduction to {chapter_name}
2. Scientific principles and phenomena
3. Experimental observations and evidence
4. Real-world applications and implications
5. Environmental and societal connections

Learning Objectives:
- Understand scientific concepts behind {chapter_name}
- Develop scientific thinking and inquiry skills
- Conduct simple experiments and observations
- Apply scientific knowledge to daily life

Activities and Experiments:
Activity 1: Simple demonstration of {chapter_name} concept
Activity 2: Observation-based experiment
Activity 3: Group discussion on applications

Exercises:
- Multiple choice questions
- Short answer questions
- Long answer questions
- Higher-order thinking questions

Summary:
This chapter explores {chapter_name} through scientific inquiry, helping students understand the natural world.""",

            "english/honeydew": f"""Chapter {chapter_num}: {chapter_name}

This is placeholder content for NCERT Class 8 English (Honeydew) Chapter {chapter_num}: {chapter_name}.

Text Summary:
{chapter_name} is a {("story" if "Story" in chapter_name or "Giant" in chapter_name else "poem" if "Poem" in chapter_name else "prose piece")} that explores themes of {("friendship and kindness" if "Giant" in chapter_name else "courage and determination" if "Summit" in chapter_name else "memory and identity" if "Memory" in chapter_name else "human experiences and emotions")}.

Key Themes:
1. Theme 1: Human values and emotions
2. Theme 2: Personal growth and learning
3. Theme 3: Social awareness and empathy

Vocabulary:
- Key words and phrases from the text
- Meanings and usage in context
- Synonyms and antonyms

Comprehension:
- Literal comprehension questions
- Inferential comprehension questions
- Critical appreciation questions

Grammar and Writing:
- Grammar topics covered in this chapter
- Writing exercises (story writing, letter writing, etc.)
- Creative expression activities

Summary:
This chapter helps develop reading comprehension, vocabulary, grammar, and creative writing skills through engaging literature.""",
        }

        # Determine subject directory key
        if "mathematics" in subject_dir:
            key = "mathematics"
        elif "science" in subject_dir:
            key = "science"
        elif "english" in subject_dir:
            key = "english/honeydew"
        else:
            key = "mathematics"

        return placeholders.get(key, f"Chapter {chapter_num}: {chapter_name}\n\nPlaceholder content for development.")

    async def _get_or_create_topic(self, subject_id: UUID, chapter_name: str) -> Topic | None:
        """Find existing topic or return None (will create via seeder)."""
        from sqlalchemy import select
        stmt = select(Topic).where(Topic.subject_id == subject_id, Topic.name.ilike(f"%{chapter_name}%"))
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()