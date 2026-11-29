"""Subject and topic catalog API routes."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.catalog import (
    SubjectListResponse,
    SubjectResponse,
    TopicListResponse,
    TopicResponse,
)
from app.services.catalog_service import CatalogService

router = APIRouter(tags=["catalog"])


@router.get("/subjects", response_model=SubjectListResponse, summary="List subjects")
async def list_subjects(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> SubjectListResponse:
    return await CatalogService(db).list_subjects(page, page_size)


@router.get(
    "/subjects/{subject_id}",
    response_model=SubjectResponse,
    summary="Get a subject",
)
async def get_subject(
    subject_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> SubjectResponse:
    subject = await CatalogService(db).get_subject(subject_id)
    if subject is None:
        raise HTTPException(status_code=404, detail="Subject not found")
    return SubjectResponse.model_validate(subject)


@router.get(
    "/subjects/{subject_id}/topics",
    response_model=TopicListResponse,
    summary="List topics for a subject",
)
async def list_subject_topics(
    subject_id: UUID,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
) -> TopicListResponse:
    topics = await CatalogService(db).list_subject_topics(subject_id, page, page_size)
    if topics is None:
        raise HTTPException(status_code=404, detail="Subject not found")
    return topics


@router.get("/topics/{topic_id}", response_model=TopicResponse, summary="Get a topic")
async def get_topic(
    topic_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> TopicResponse:
    topic = await CatalogService(db).get_topic(topic_id)
    if topic is None:
        raise HTTPException(status_code=404, detail="Topic not found")
    return TopicResponse.model_validate(topic)
