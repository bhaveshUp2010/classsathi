from typing import List
"""Document Ingestion Service for educational RAG."""

import time
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.rag.models.document import RagDocument, RagChunk, DocumentStatus, SourceType
from app.rag.schemas.ingestion import IngestionRequest
from app.rag.services.chunking import TextChunkingService
from app.rag.services.embedding import GeminiEmbeddingService
from app.models.subject import Subject
from app.models.topic import Topic


class DocumentIngestionService:
    """Service for ingesting documents into the RAG system."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.chunking_service = TextChunkingService()
        self.embedding_service = GeminiEmbeddingService()

    async def ingest_document(self, request: IngestionRequest) -> RagDocument:
        """Ingest a document: chunk, embed, and store."""
        start_time = time.time()

        # Validate subject exists
        subject = await self.db.get(Subject, request.subject_id)
        if not subject:
            raise ValueError(f"Subject {request.subject_id} not found")

        # Validate topic if provided
        if request.topic_id:
            topic = await self.db.get(Topic, request.topic_id)
            if not topic:
                raise ValueError(f"Topic {request.topic_id} not found")
            if topic.subject_id != request.subject_id:
                raise ValueError(f"Topic {request.topic_id} does not belong to subject {request.subject_id}")

        # Configure chunking
        self.chunking_service.chunk_size = request.chunk_size
        self.chunking_service.chunk_overlap = request.chunk_overlap

        # Create document record
        document = RagDocument(
            tutor_id=request.tutor_id,
            subject_id=request.subject_id,
            topic_id=request.topic_id,
            title=request.title,
            source_type=SourceType(request.source_type),
            source_path=request.source_path,
            language=request.language,
            status=DocumentStatus.PROCESSING,
            document_metadata=request.document_metadata,
        )
        self.db.add(document)
        await self.db.flush()

        try:
            # Chunk the content
            chunks_data = self.chunking_service.chunk_with_metadata(
                request.content,
                base_metadata=request.document_metadata,
                chunk_size=request.chunk_size,
                chunk_overlap=request.chunk_overlap,
            )

            if not chunks_data:
                document.status = DocumentStatus.FAILED
                document.chunk_count = 0
                await self.db.flush()
                return document

            # Extract texts for embedding
            chunk_texts = [chunk["content"] for chunk in chunks_data]

            # Generate embeddings
            embeddings = await self.embedding_service.embed_batch(chunk_texts)

            # Create chunk records
            for i, (chunk_data, embedding) in enumerate(zip(chunks_data, embeddings)):
                chunk = RagChunk(
                    document_id=document.id,
                    chunk_index=i,
                    content=chunk_data["content"],
                    embedding=embedding,
                    token_count=chunk_data["metadata"]["token_count"],
                    chunk_metadata=chunk_data["metadata"],
                )
                self.db.add(chunk)

            # Update document status
            document.status = DocumentStatus.PROCESSED
            document.chunk_count = len(chunks_data)
            await self.db.flush()
            await self.db.refresh(document)

            processing_time_ms = (time.time() - start_time) * 1000
            return document

        except Exception as e:
            document.status = DocumentStatus.FAILED
            document.chunk_count = 0
            await self.db.flush()
            raise e

    async def ingest_from_text(
        self,
        tutor_id: UUID,
        subject_id: UUID,
        title: str,
        content: str,
        topic_id: UUID | None = None,
        source_type: str = "custom",
        source_path: str | None = None,
        language: str = "en",
        document_metadata: dict | None = None,
        chunk_size: int = 500,
        chunk_overlap: int = 50,
    ) -> RagDocument:
        """Convenience method to ingest from raw text."""
        request = IngestionRequest(
            tutor_id=tutor_id,
            subject_id=subject_id,
            topic_id=topic_id,
            title=title,
            content=content,
            source_type=source_type,
            source_path=source_path,
            language=language,
            document_metadata=document_metadata,
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
        )
        return await self.ingest_document(request)

    async def get_document(self, tutor_id: UUID, document_id: UUID) -> RagDocument | None:
        """Get a document by ID, scoped to tutor."""
        stmt = select(RagDocument).where(
            RagDocument.id == document_id,
            RagDocument.tutor_id == tutor_id,
        )
        result = await self.db.execute(stmt)
        return result.scalar_one_or_none()

    async def list_documents(
        self,
        tutor_id: UUID,
        subject_id: UUID | None = None,
        topic_id: UUID | None = None,
        status: DocumentStatus | None = None,
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[List[RagDocument], int]:
        """List documents for a tutor with filters and pagination."""
        stmt = select(RagDocument).where(RagDocument.tutor_id == tutor_id)

        if subject_id:
            stmt = stmt.where(RagDocument.subject_id == subject_id)
        if topic_id:
            stmt = stmt.where(RagDocument.topic_id == topic_id)
        if status:
            stmt = stmt.where(RagDocument.status == status)

        # Count total
        count_stmt = select(RagDocument.id).where(RagDocument.tutor_id == tutor_id)
        if subject_id:
            count_stmt = count_stmt.where(RagDocument.subject_id == subject_id)
        if topic_id:
            count_stmt = count_stmt.where(RagDocument.topic_id == topic_id)
        if status:
            count_stmt = count_stmt.where(RagDocument.status == status)

        from sqlalchemy import func
        total_result = await self.db.execute(select(func.count()).select_from(count_stmt.subquery()))
        total = total_result.scalar_one()

        # Get paginated results
        stmt = stmt.order_by(RagDocument.created_at.desc()).offset((page - 1) * page_size).limit(page_size)
        result = await self.db.execute(stmt)
        documents = result.scalars().all()

        return list(documents), total

    async def delete_document(self, tutor_id: UUID, document_id: UUID) -> bool:
        """Delete a document and all its chunks."""
        document = await self.get_document(tutor_id, document_id)
        if not document:
            return False

        await self.db.delete(document)
        await self.db.flush()
        return True

    async def reprocess_document(self, tutor_id: UUID, document_id: UUID) -> RagDocument | None:
        """Reprocess a document (re-chunk and re-embed)."""
        document = await self.get_document(tutor_id, document_id)
        if not document:
            return None

        # Get all chunks content
        from app.rag.models.document import RagChunk
        stmt = select(RagChunk).where(RagChunk.document_id == document_id).order_by(RagChunk.chunk_index)
        result = await self.db.execute(stmt)
        chunks = result.scalars().all()

        if not chunks:
            return document

        # Reconstruct content
        content = "\n\n".join(chunk.content for chunk in chunks)

        # Delete old chunks
        for chunk in chunks:
            await self.db.delete(chunk)
        await self.db.flush()

        # Re-ingest
        document.status = DocumentStatus.PROCESSING
        document.chunk_count = 0
        await self.db.flush()

        request = IngestionRequest(
            tutor_id=tutor_id,
            subject_id=document.subject_id,
            topic_id=document.topic_id,
            title=document.title,
            content=content,
            source_type=document.source_type.value,
            source_path=document.source_path,
            language=document.language,
            document_metadata=document.document_metadata,
        )

        return await self.ingest_document(request)