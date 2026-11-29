"""LangGraph-based RAG API routes for educational operations."""

from typing import List, Optional
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel, Field

from app.db.session import get_db
from app.rag.services.langchain_rag import EducationalRAGPipeline
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/rag/agent", tags=["rag-agent"])


# Request/Response Models
class LessonPlanRequest(BaseModel):
    """Request to generate a lesson plan."""
    topic_name: str = Field(..., description="Name of the topic")
    tutor_id: UUID = Field(..., description="Tutor ID")
    subject_id: UUID = Field(..., description="Subject ID")
    topic_id: UUID = Field(..., description="Topic ID")
    duration_minutes: int = Field(45, ge=15, le=120, description="Lesson duration in minutes")
    grade: str = Field("8", description="Grade level")


class LessonPlanResponse(BaseModel):
    """Response for lesson plan generation."""
    query: str
    answer: str
    citations: List[dict]
    retrieved_chunks_count: int
    error: Optional[str] = None


class AssessmentRequest(BaseModel):
    """Request to generate assessment questions."""
    topic_name: str = Field(..., description="Name of the topic")
    tutor_id: UUID = Field(..., description="Tutor ID")
    subject_id: UUID = Field(..., description="Subject ID")
    topic_id: UUID = Field(..., description="Topic ID")
    num_questions: int = Field(10, ge=1, le=50, description="Number of questions")
    difficulty: str = Field("mixed", pattern="^(easy|medium|hard|mixed)$", description="Difficulty level")


class AssessmentResponse(BaseModel):
    """Response for assessment generation."""
    query: str
    answer: str
    citations: List[dict]
    retrieved_chunks_count: int
    error: Optional[str] = None


class AnswerEvaluationRequest(BaseModel):
    """Request to evaluate a student's answer."""
    question: str = Field(..., description="The question asked")
    student_answer: str = Field(..., description="Student's answer")
    tutor_id: UUID = Field(..., description="Tutor ID")
    subject_id: UUID = Field(..., description="Subject ID")
    topic_id: UUID = Field(..., description="Topic ID")


class AnswerEvaluationResponse(BaseModel):
    """Response for answer evaluation."""
    query: str
    answer: str
    citations: List[dict]
    retrieved_chunks_count: int
    error: Optional[str] = None


class PracticeRequest(BaseModel):
    """Request to generate personalized practice."""
    weak_topics: List[str] = Field(..., description="List of weak topic names")
    tutor_id: UUID = Field(..., description="Tutor ID")
    subject_id: UUID = Field(..., description="Subject ID")


class PracticeResponse(BaseModel):
    """Response for personalized practice generation."""
    query: str
    answer: str
    citations: List[dict]
    retrieved_chunks_count: int
    error: Optional[str] = None


class GeneralQueryRequest(BaseModel):
    """Request for general RAG query."""
    query: str = Field(..., description="The query")
    tutor_id: UUID = Field(..., description="Tutor ID")
    subject_id: Optional[UUID] = Field(None, description="Optional subject filter")
    topic_id: Optional[UUID] = Field(None, description="Optional topic filter")
    language: str = Field("en", description="Language")
    top_k: int = Field(5, ge=1, le=20, description="Number of results")


class GeneralQueryResponse(BaseModel):
    """Response for general RAG query."""
    query: str
    answer: str
    citations: List[dict]
    retrieved_chunks_count: int
    error: Optional[str] = None


# Dependency to get the pipeline
async def get_rag_pipeline() -> EducationalRAGPipeline:
    """Get the educational RAG pipeline."""
    return EducationalRAGPipeline()


@router.post(
    "/lesson-plan",
    response_model=LessonPlanResponse,
    summary="Generate a lesson plan using RAG agent",
)
async def generate_lesson_plan(
    request: LessonPlanRequest,
    pipeline: EducationalRAGPipeline = Depends(get_rag_pipeline),
) -> LessonPlanResponse:
    """Generate a detailed lesson plan for a topic using the RAG agent."""
    try:
        result = await pipeline.generate_lesson_plan(
            topic_name=request.topic_name,
            tutor_id=request.tutor_id,
            subject_id=request.subject_id,
            topic_id=request.topic_id,
            duration_minutes=request.duration_minutes,
            grade=request.grade,
        )
        return LessonPlanResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Lesson plan generation failed: {str(e)}"
        )


@router.post(
    "/assessment",
    response_model=AssessmentResponse,
    summary="Generate assessment questions using RAG agent",
)
async def generate_assessment(
    request: AssessmentRequest,
    pipeline: EducationalRAGPipeline = Depends(get_rag_pipeline),
) -> AssessmentResponse:
    """Generate assessment questions for a topic using the RAG agent."""
    try:
        result = await pipeline.generate_assessment(
            topic_name=request.topic_name,
            tutor_id=request.tutor_id,
            subject_id=request.subject_id,
            topic_id=request.topic_id,
            num_questions=request.num_questions,
            difficulty=request.difficulty,
        )
        return AssessmentResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Assessment generation failed: {str(e)}"
        )


@router.post(
    "/evaluate",
    response_model=AnswerEvaluationResponse,
    summary="Evaluate student answer using RAG agent",
)
async def evaluate_answer(
    request: AnswerEvaluationRequest,
    pipeline: EducationalRAGPipeline = Depends(get_rag_pipeline),
) -> AnswerEvaluationResponse:
    """Evaluate a student's answer against curriculum standards using the RAG agent."""
    try:
        result = await pipeline.evaluate_answer(
            question=request.question,
            student_answer=request.student_answer,
            tutor_id=request.tutor_id,
            subject_id=request.subject_id,
            topic_id=request.topic_id,
        )
        return AnswerEvaluationResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Answer evaluation failed: {str(e)}"
        )


@router.post(
    "/practice",
    response_model=PracticeResponse,
    summary="Generate personalized practice using RAG agent",
)
async def generate_practice(
    request: PracticeRequest,
    pipeline: EducationalRAGPipeline = Depends(get_rag_pipeline),
) -> PracticeResponse:
    """Generate personalized practice exercises for student's weak topics using the RAG agent."""
    try:
        result = await pipeline.generate_practice(
            student_weak_topics=request.weak_topics,
            tutor_id=request.tutor_id,
            subject_id=request.subject_id,
        )
        return PracticeResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Practice generation failed: {str(e)}"
        )


@router.post(
    "/query",
    response_model=GeneralQueryResponse,
    summary="General RAG query using LangGraph agent",
)
async def general_query(
    request: GeneralQueryRequest,
    pipeline: EducationalRAGPipeline = Depends(get_rag_pipeline),
) -> GeneralQueryResponse:
    """Execute a general RAG query using the LangGraph agent."""
    try:
        result = await pipeline.query(
            query=request.query,
            tutor_id=request.tutor_id,
            subject_id=request.subject_id,
            topic_id=request.topic_id,
            language=request.language,
            top_k=request.top_k,
        )
        return GeneralQueryResponse(**result)
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Query failed: {str(e)}"
        )