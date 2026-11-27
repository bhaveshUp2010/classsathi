"""Retrieval Service for educational RAG - hybrid vector + keyword search."""

import time
from dataclasses import dataclass
from typing import List
from uuid import UUID

from sqlalchemy import select, func, text
from sqlalchemy.ext.asyncio import AsyncSession

from app.rag.models.document import RagChunk, RagDocument, DocumentStatus
from app.rag.schemas.query import RagQueryRequest, RetrievedChunk
from app.rag.services.embedding import GeminiEmbeddingService
from app.models.subject import Subject
from app.models.topic import Topic


@dataclass
class SearchResult:
    """Internal search result with score."""
    chunk: RagChunk
    document: RagDocument
    subject: Subject
    topic: Topic | None
    similarity_score: float
    keyword_score: float | None = None
    combined_score: float | None = None


class RetrievalService:
    """Service for retrieving relevant chunks using hybrid search."""

    def __init__(self, db: AsyncSession):
        self.db = db
        self.embedding_service = GeminiEmbeddingService()

    async def retrieve(self, request: RagQueryRequest) -> tuple[List[RetrievedChunk], float]:
        """Retrieve relevant chunks using hybrid search."""
        start_time = time.time()

        # Generate query embedding
        query_embedding = await self.embedding_service.embed_query(request.query)

        # Build base query with joins
        stmt = (
            select(RagChunk, RagDocument, Subject, Topic)
            .join(RagDocument, RagChunk.document_id == RagDocument.id)
            .join(Subject, RagDocument.subject_id == Subject.id)
            .outerjoin(Topic, RagDocument.topic_id == Topic.id)
            .where(RagDocument.tutor_id == request.tutor_id)
            .where(RagDocument.status == DocumentStatus.PROCESSED)
            .where(RagChunk.embedding.is_not(None))
        )

        # Apply filters
        if request.subject_id:
            stmt = stmt.where(RagDocument.subject_id == request.subject_id)
        if request.topic_id:
            stmt = stmt.where(RagDocument.topic_id == request.topic_id)
        if request.language:
            stmt = stmt.where(RagDocument.language == request.language)

        # Execute vector similarity search using pgvector
        # Use cosine similarity: 1 - (embedding <=> query_embedding)
        vector_query = stmt.add_columns(
            (1 - RagChunk.embedding.cosine_distance(query_embedding)).label("similarity")
        ).where(
            (1 - RagChunk.embedding.cosine_distance(query_embedding)) >= request.similarity_threshold
        ).order_by(
            (1 - RagChunk.embedding.cosine_distance(query_embedding)).desc()
        ).limit(request.top_k * 2)  # Get more for re-ranking

        result = await self.db.execute(vector_query)
        vector_results = result.all()

        # Convert to SearchResult objects
        search_results = []
        for row in vector_results:
            chunk, document, subject, topic, similarity = row
            search_results.append(SearchResult(
                chunk=chunk,
                document=document,
                subject=subject,
                topic=topic,
                similarity_score=float(similarity),
            ))

        # Apply keyword search (BM25 via PostgreSQL tsvector) for hybrid scoring
        if search_results:
            search_results = await self._apply_keyword_scoring(request.query, search_results)
            # Re-rank by combined score
            search_results.sort(key=lambda x: x.combined_score or 0, reverse=True)
            search_results = search_results[:request.top_k]

        # Convert to response schema
        retrieved_chunks = []
        for sr in search_results:
            retrieved_chunks.append(RetrievedChunk(
                id=sr.chunk.id,
                document_id=sr.document.id,
                chunk_index=sr.chunk.chunk_index,
                content=sr.chunk.content if request.include_metadata else sr.chunk.content[:500] + "...",
                token_count=sr.chunk.token_count,
                chunk_metadata=sr.chunk.chunk_metadata if request.include_metadata else None,
                similarity_score=sr.combined_score or sr.similarity_score,
                document_title=sr.document.title,
                subject_name=sr.subject.name,
                topic_name=sr.topic.name if sr.topic else None,
            ))

        retrieval_time_ms = (time.time() - start_time) * 1000
        return retrieved_chunks, retrieval_time_ms

    async def _apply_keyword_scoring(
        self,
        query: str,
        results: List[SearchResult],
    ) -> List[SearchResult]:
        """Apply keyword-based scoring using PostgreSQL full-text search."""
        if not results:
            return results

        # Build a query to get keyword scores for the chunk IDs
        chunk_ids = [sr.chunk.id for sr in results]

        # Use PostgreSQL's to_tsvector and plainto_tsquery for BM25-like scoring
        # This is a simplified version - in production, consider using pg_trgm or dedicated BM25 extension
        keyword_query = text("""
            SELECT
                rc.id,
                ts_rank_cd(
                    to_tsvector('english', rc.content),
                    plainto_tsquery('english', :query)
                ) as keyword_score
            FROM rag_chunks rc
            WHERE rc.id = ANY(:chunk_ids)
        """)

        keyword_result = await self.db.execute(
            keyword_query,
            {"query": query, "chunk_ids": chunk_ids}
        )

        keyword_scores = {str(row.id): float(row.keyword_score) for row in keyword_result}

        # Combine scores (weighted: 70% vector, 30% keyword)
        for sr in results:
            keyword_score = keyword_scores.get(str(sr.chunk.id), 0.0)
            sr.keyword_score = keyword_score
            sr.combined_score = 0.7 * sr.similarity_score + 0.3 * min(keyword_score / 10.0, 1.0)  # Normalize keyword score

        return results

    async def retrieve_by_topic(
        self,
        tutor_id: UUID,
        topic_id: UUID,
        query: str,
        top_k: int = 5,
        language: str = "en",
    ) -> List[RetrievedChunk]:
        """Convenience method to retrieve by topic."""
        request = RagQueryRequest(
            query=query,
            tutor_id=tutor_id,
            topic_id=topic_id,
            language=language,
            top_k=top_k,
        )
        results, _ = await self.retrieve(request)
        return results

    async def retrieve_for_student_mastery(
        self,
        tutor_id: UUID,
        student_id: UUID,
        subject_id: UUID,
        weak_topics: List[UUID],
        top_k_per_topic: int = 3,
    ) -> dict[UUID, List[RetrievedChunk]]:
        """Retrieve relevant material for a student's weak topics."""
        results = {}

        for topic_id in weak_topics:
            # Create a query based on topic name
            topic = await self.db.get(Topic, topic_id)
            if topic:
                query = f"{topic.name} concepts explanation examples"
                chunks = await self.retrieve_by_topic(
                    tutor_id=tutor_id,
                    topic_id=topic_id,
                    query=query,
                    top_k=top_k_per_topic,
                )
                results[topic_id] = chunks

        return results

    async def get_chunk_by_id(self, chunk_id: UUID) -> RagChunk | None:
        """Get a chunk by ID with document and subject info."""
        stmt = (
            select(RagChunk, RagDocument, Subject)
            .join(RagDocument, RagChunk.document_id == RagDocument.id)
            .join(Subject, RagDocument.subject_id == Subject.id)
            .where(RagChunk.id == chunk_id)
        )
        result = await self.db.execute(stmt)
        row = result.first()
        if row:
            return row[0]
        return None