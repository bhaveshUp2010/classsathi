"""RAG API routes for document ingestion and retrieval."""

from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.rag.schemas.document import (
    RagDocumentCreate,
    RagDocumentListResponse,
    RagDocumentResponse,
    RagDocumentUpdate,
)
from app.rag.schemas.ingestion import IngestionRequest, IngestionResponse
from app.rag.schemas.query import RagQueryRequest, RagQueryResponse
from app.rag.services.ingestion import DocumentIngestionService
from app.rag.services.retrieval import RetrievalService
from app.rag.models.document import DocumentStatus

router = APIRouter(prefix="/rag", tags=["rag"])


@router.post(
    "/ingest",
    response_model=IngestionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Ingest a document for RAG",
)
async def ingest_document(
    request: IngestionRequest,
    db: AsyncSession = Depends(get_db),
) -> IngestionResponse:
    """Ingest a document: chunk, embed, and store for retrieval."""
    service = DocumentIngestionService(db)
    try:
        document = await service.ingest_document(request)
        return IngestionResponse(
            document_id=document.id,
            title=document.title,
            status=document.status.value,
            chunk_count=document.chunk_count,
            processing_time_ms=0.0,  # Could be calculated in service
            message=f"Document ingested successfully with {document.chunk_count} chunks",
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post(
    "/query",
    response_model=RagQueryResponse,
    summary="Query the RAG system for relevant content",
)
async def query_rag(
    request: RagQueryRequest,
    db: AsyncSession = Depends(get_db),
) -> RagQueryResponse:
    """Query the RAG system for relevant educational content."""
    service = RetrievalService(db)
    try:
        results, retrieval_time_ms = await service.retrieve(request)
        return RagQueryResponse(
            query=request.query,
            results=results,
            total_found=len(results),
            retrieval_time_ms=retrieval_time_ms,
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get(
    "/documents",
    response_model=RagDocumentListResponse,
    summary="List all ingested documents for a tutor",
)
async def list_documents(
    tutor_id: UUID = Query(..., description="Tutor ID"),
    subject_id: Optional[UUID] = Query(None, description="Filter by subject"),
    topic_id: Optional[UUID] = Query(None, description="Filter by topic"),
    status: Optional[str] = Query(None, description="Filter by status (pending, processing, processed, failed)"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    db: AsyncSession = Depends(get_db),
) -> RagDocumentListResponse:
    """List all documents for a tutor with optional filters."""
    service = DocumentIngestionService(db)

    doc_status = DocumentStatus(status) if status else None
    documents, total = await service.list_documents(
        tutor_id=tutor_id,
        subject_id=subject_id,
        topic_id=topic_id,
        status=doc_status,
        page=page,
        page_size=page_size,
    )

    return RagDocumentListResponse(
        documents=[RagDocumentResponse.model_validate(doc) for doc in documents],
        total=total,
        page=page,
        page_size=page_size,
    )


@router.get(
    "/documents/{document_id}",
    response_model=RagDocumentResponse,
    summary="Get a document by ID",
)
async def get_document(
    tutor_id: UUID = Query(..., description="Tutor ID"),
    document_id: UUID = ...,
    db: AsyncSession = Depends(get_db),
) -> RagDocumentResponse:
    """Get a document by ID with all its chunks."""
    service = DocumentIngestionService(db)
    document = await service.get_document(tutor_id, document_id)
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    return RagDocumentResponse.model_validate(document)


@router.delete(
    "/documents/{document_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a document and all its chunks",
)
async def delete_document(
    tutor_id: UUID = Query(..., description="Tutor ID"),
    document_id: UUID = ...,
    db: AsyncSession = Depends(get_db),
) -> None:
    """Delete a document and all its associated chunks."""
    service = DocumentIngestionService(db)
    deleted = await service.delete_document(tutor_id, document_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")


@router.post(
    "/documents/{document_id}/reprocess",
    response_model=RagDocumentResponse,
    summary="Reprocess a document (re-chunk and re-embed)",
)
async def reprocess_document(
    tutor_id: UUID = Query(..., description="Tutor ID"),
    document_id: UUID = ...,
    db: AsyncSession = Depends(get_db),
) -> RagDocumentResponse:
    """Reprocess a document: re-chunk and re-generate embeddings."""
    service = DocumentIngestionService(db)
    document = await service.reprocess_document(tutor_id, document_id)
    if not document:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Document not found")
    return RagDocumentResponse.model_validate(document)