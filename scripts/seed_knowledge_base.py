#!/usr/bin/env python
"""Script to seed the RAG knowledge base with NCERT and supplemental content."""

import asyncio
import sys
from pathlib import Path
from uuid import UUID

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import async_session_maker
from app.rag.knowledge_base.seeder import seed_knowledge_base, get_or_create_default_tutor


async def main():
    """Main seeding function."""
    print("=" * 60)
    print("ClassSaathi RAG Knowledge Base Seeder")
    print("=" * 60)

    async with async_session_maker() as db:
        # Get or create default tutor
        tutor_id = await get_or_create_default_tutor(db)
        print(f"Using tutor ID: {tutor_id}")

        # Optional: specify paths to NCERT/supplemental data directories
        ncert_path = project_root / "data" / "ncert"
        supplemental_path = project_root / "data" / "supplemental"

        ncert_base_path = str(ncert_path) if ncert_path.exists() else None
        supplemental_base_path = str(supplemental_path) if supplemental_path.exists() else None

        if ncert_base_path:
            print(f"NCERT data path: {ncert_base_path}")
        else:
            print("NCERT data path not found - using placeholder content")

        if supplemental_base_path:
            print(f"Supplemental data path: {supplemental_base_path}")
        else:
            print("Supplemental data path not found - using built-in content")

        print("\nStarting knowledge base seeding...")
        print("-" * 60)

        try:
            results = await seed_knowledge_base(
                db=db,
                tutor_id=tutor_id,
                ncert_base_path=ncert_base_path,
                supplemental_base_path=supplemental_base_path,
                language="en",
            )

            print("\n" + "=" * 60)
            print("SEEDING RESULTS SUMMARY")
            print("=" * 60)

            total_docs = 0
            for category, doc_ids in results.items():
                count = len(doc_ids)
                total_docs += count
                print(f"  {category}: {count} documents")

            print("-" * 60)
            print(f"  TOTAL: {total_docs} documents")
            print("=" * 60)

            # Commit all changes
            await db.commit()
            print("\n✅ Knowledge base seeded successfully!")

        except Exception as e:
            await db.rollback()
            print(f"\n❌ Error during seeding: {e}")
            import traceback
            traceback.print_exc()
            sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())