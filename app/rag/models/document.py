from typing import List
"""RAG Document and Chunk models for educational content retrieval."""

import enum
from sqlalchemy import ForeignKey, String, Text, JSON, Integer, Enum as SQLEnum
from pgvector.sqlalchemy import Vector
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, TimestampMixin, uuid_pk, uuid_fk


class DocumentStatus(str, enum.Enum):
    """Processing status of a RAG document."""

    PENDING = "pending"
    PROCESSING = "processing"
    PROCESSED = "processed"
    FAILED = "failed"


class SourceType(str, enum.Enum):
    """Type of source document."""

    NCERT = "ncert"
    SUPPLEMENTAL = "supplemental"
    CUSTOM = "custom"


class RagDocument(Base, TimestampMixin):
    """RagDocument model - source document metadata for educational RAG."""

    __tablename__ = "rag_documents"

    id: Mapped[uuid_pk] = uuid_pk()
    tutor_id: Mapped[uuid_fk] = uuid_fk("tutors.id", nullable=False)
    subject_id: Mapped[uuid_fk] = uuid_fk("subjects.id", nullable=False)
    topic_id: Mapped[uuid_fk] = uuid_fk("topics.id", nullable=True)
    title: Mapped[str] = mapped_column(String(500), nullable=False)
    source_type: Mapped[SourceType] = mapped_column(
        SQLEnum(SourceType), default=SourceType.CUSTOM, nullable=False
    )
    source_path: Mapped[str | None] = mapped_column(String(1000), nullable=True)
    language: Mapped[str] = mapped_column(String(10), default="en", nullable=False)
    status: Mapped[DocumentStatus] = mapped_column(
        SQLEnum(DocumentStatus), default=DocumentStatus.PENDING, nullable=False
    )
    chunk_count: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    document_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    tutor: Mapped["Tutor"] = relationship("Tutor", back_populates="rag_documents", lazy="selectin")
    subject: Mapped["Subject"] = relationship("Subject", back_populates="rag_documents", lazy="selectin")
    topic: Mapped["Topic | None"] = relationship("Topic", back_populates="rag_documents", lazy="selectin")
    chunks: Mapped[List["RagChunk"]] = relationship(
        "RagChunk",
        back_populates="document",
        cascade="all, delete-orphan",
        lazy="selectin",
    )

    def __repr__(self) -> str:
        return f"<RagDocument(id={self.id}, title={self.title}, status={self.status}, chunks={self.chunk_count})>"


class RagChunk(Base, TimestampMixin):
    """RagChunk model - embedded text chunks for retrieval."""

    __tablename__ = "rag_chunks"

    id: Mapped[uuid_pk] = uuid_pk()
    document_id: Mapped[uuid_fk] = uuid_fk("rag_documents.id", nullable=False)
    chunk_index: Mapped[int] = mapped_column(Integer, nullable=False)
    content: Mapped[str] = mapped_column(Text, nullable=False)
    embedding: Mapped[List[float] | None] = mapped_column(Vector(3072), nullable=True)
    token_count: Mapped[int] = mapped_column(Integer, nullable=False)
    chunk_metadata: Mapped[dict | None] = mapped_column(JSON, nullable=True)

    # Relationships
    document: Mapped[RagDocument] = relationship("RagDocument", back_populates="chunks", lazy="selectin")

    def __repr__(self) -> str:
        return f"<RagChunk(id={self.id}, document_id={self.document_id}, index={self.chunk_index}, tokens={self.token_count})>"