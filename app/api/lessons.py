"""Tutor-owned lesson API routes."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.constants import DEMO_TUTOR_ID
from app.db.session import get_db
from app.models.lesson import LessonStatus
from app.schemas.lesson import (
    LessonCreate,
    LessonListResponse,
    LessonResponse,
    LessonUpdate,
)
from app.services.lesson_service import LessonService

router = APIRouter(prefix="/lessons", tags=["lessons"])


@router.post(
    "",
    response_model=LessonResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a lesson",
)
async def create_lesson(
    data: LessonCreate,
    db: AsyncSession = Depends(get_db),
) -> LessonResponse:
    try:
        lesson = await LessonService(db).create_lesson(DEMO_TUTOR_ID, data)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return LessonResponse.model_validate(lesson)


@router.get("", response_model=LessonListResponse, summary="List tutor lessons")
async def list_lessons(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    subject_id: UUID | None = None,
    lesson_status: LessonStatus | None = Query(default=None, alias="status"),
    db: AsyncSession = Depends(get_db),
) -> LessonListResponse:
    return await LessonService(db).list_lessons(
        DEMO_TUTOR_ID,
        page,
        page_size,
        subject_id,
        lesson_status,
    )


@router.get(
    "/{lesson_id}",
    response_model=LessonResponse,
    summary="Get a lesson",
)
async def get_lesson(
    lesson_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> LessonResponse:
    lesson = await LessonService(db).get_lesson(DEMO_TUTOR_ID, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return LessonResponse.model_validate(lesson)


@router.patch(
    "/{lesson_id}",
    response_model=LessonResponse,
    summary="Update a lesson",
)
async def update_lesson(
    lesson_id: UUID,
    data: LessonUpdate,
    db: AsyncSession = Depends(get_db),
) -> LessonResponse:
    try:
        lesson = await LessonService(db).update_lesson(DEMO_TUTOR_ID, lesson_id, data)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    if lesson is None:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return LessonResponse.model_validate(lesson)


@router.delete(
    "/{lesson_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete a lesson",
)
async def delete_lesson(
    lesson_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> Response:
    deleted = await LessonService(db).delete_lesson(DEMO_TUTOR_ID, lesson_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Lesson not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)
