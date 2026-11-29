"""Learning material and knowledge search API routes."""

from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.material import (
    KnowledgeSearchRequest,
    MaterialCreate,
    MaterialListResponse,
    MaterialResponse,
)
from app.services.material_service import MaterialService

router = APIRouter(tags=["learning materials"])


@router.post(
    "/materials",
    response_model=MaterialResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create shared learning material",
)
async def create_material(
    data: MaterialCreate,
    db: AsyncSession = Depends(get_db),
) -> MaterialResponse:
    try:
        material = await MaterialService(db).create_material(data)
    except ValueError as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    return MaterialResponse.model_validate(material)


@router.get(
    "/materials",
    response_model=MaterialListResponse,
    summary="List shared learning materials",
)
async def list_materials(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    subject_id: UUID | None = None,
    topic_id: UUID | None = None,
    language: str | None = Query(default=None, min_length=2, max_length=10),
    db: AsyncSession = Depends(get_db),
) -> MaterialListResponse:
    return await MaterialService(db).list_materials(
        page,
        page_size,
        subject_id,
        topic_id,
        language,
    )


@router.get(
    "/materials/{material_id}",
    response_model=MaterialResponse,
    summary="Get learning material",
)
async def get_material(
    material_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> MaterialResponse:
    material = await MaterialService(db).get_material(material_id)
    if material is None:
        raise HTTPException(status_code=404, detail="Learning material not found")
    return MaterialResponse.model_validate(material)


@router.delete(
    "/materials/{material_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    summary="Delete learning material",
)
async def delete_material(
    material_id: UUID,
    db: AsyncSession = Depends(get_db),
) -> Response:
    deleted = await MaterialService(db).delete_material(material_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Learning material not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/knowledge/search",
    status_code=status.HTTP_501_NOT_IMPLEMENTED,
    summary="Search educational knowledge (not implemented)",
    responses={
        501: {
            "description": "Embedding and retrieval service is not configured",
            "content": {
                "application/json": {
                    "example": {
                        "detail": (
                            "Knowledge search is not implemented; no embedding or "
                            "retrieval service is configured."
                        )
                    }
                }
            },
        }
    },
)
async def search_knowledge(_request: KnowledgeSearchRequest) -> None:
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Knowledge search is not implemented; no embedding or retrieval service is configured.",
    )
