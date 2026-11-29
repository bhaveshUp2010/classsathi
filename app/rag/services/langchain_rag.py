"""LangChain/LangGraph-based RAG service for educational content."""

import asyncio
from dataclasses import dataclass
from typing import List, Optional, Dict, Any
from uuid import UUID

from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.language_models import BaseChatModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langgraph.graph import StateGraph, END

from app.core.config import get_settings
from app.rag.services.retrieval import RetrievalService, RetrievedChunk
from app.rag.schemas.query import RagQueryRequest
from app.db.session import async_session_maker


@dataclass
class RAGState:
    """State for the RAG LangGraph."""
    query: str
    tutor_id: UUID
    subject_id: Optional[UUID] = None
    topic_id: Optional[UUID] = None
    language: str = "en"
    top_k: int = 5
    retrieved_chunks: List[RetrievedChunk] = None
    context: str = ""
    answer: str = ""
    citations: List[Dict[str, Any]] = None
    error: Optional[str] = None


class LangChainEmbeddingWrapper(Embeddings):
    """Wrapper to use our GeminiEmbeddingService with LangChain interface."""

    def __init__(self):
        from app.rag.services.embedding import GeminiEmbeddingService
        self.embedding_service = GeminiEmbeddingService()

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        """Synchronous version for LangChain compatibility."""
        import asyncio
        loop = asyncio.new_event_loop()
        try:
            return loop.run_until_complete(self.embedding_service.embed_batch(texts))
        finally:
            loop.close()

    def embed_query(self, text: str) -> List[float]:
        """Synchronous version for LangChain compatibility."""
        import asyncio
        loop = asyncio.new_event_loop()
        try:
            return loop.run_until_complete(self.embedding_service.embed_query(text))
        finally:
            loop.close()

    async def aembed_documents(self, texts: List[str]) -> List[List[float]]:
        """Async version for LangChain compatibility."""
        return await self.embedding_service.embed_batch(texts)

    async def aembed_query(self, text: str) -> List[float]:
        """Async version for LangChain compatibility."""
        return await self.embedding_service.embed_query(text)


class LangChainRAGService:
    """LangChain-based RAG service for educational content generation."""

    def __init__(self):
        self.settings = get_settings()
        self.embeddings = LangChainEmbeddingWrapper()
        self.llm = self._create_llm()
        self.retrieval_service = None  # Will be initialized per request with DB session

    def _create_llm(self) -> BaseChatModel:
        """Create the LLM for generation."""
        api_key = self.settings.GEMINI_API_KEY or self.settings.GROQ_API_KEY
        if not api_key:
            raise ValueError("GEMINI_API_KEY or GROQ_API_KEY must be set")

        # Use Gemini for generation
        return ChatGoogleGenerativeAI(
            model="gemini-3.5-flash",
            google_api_key=api_key,
            temperature=0.3,
            max_output_tokens=2048,
        )

    def _create_retrieval_service(self, db) -> RetrievalService:
        """Create retrieval service with DB session."""
        return RetrievalService(db)

    def _format_chunks_for_context(self, chunks: List[RetrievedChunk]) -> str:
        """Format retrieved chunks into context string."""
        context_parts = []
        for i, chunk in enumerate(chunks):
            citation = f"[Source {i+1}: {chunk.document_title}"
            if chunk.topic_name:
                citation += f" - {chunk.topic_name}"
            citation += f" (Similarity: {chunk.similarity_score:.2f})]"
            context_parts.append(f"{citation}\n{chunk.content}")
        return "\n\n---\n\n".join(context_parts)

    def _format_citations(self, chunks: List[RetrievedChunk]) -> List[Dict[str, Any]]:
        """Format chunks as citations."""
        citations = []
        for i, chunk in enumerate(chunks):
            citations.append({
                "id": i + 1,
                "chunk_id": str(chunk.id),
                "document_id": str(chunk.document_id),
                "document_title": chunk.document_title,
                "subject_name": chunk.subject_name,
                "topic_name": chunk.topic_name,
                "similarity_score": chunk.similarity_score,
                "content_preview": chunk.content[:200] + "..." if len(chunk.content) > 200 else chunk.content,
            })
        return citations


# LangGraph Nodes
async def retrieve_node(state: RAGState) -> RAGState:
    """Retrieve relevant chunks for the query."""
    try:
        async with async_session_maker() as db:
            retrieval_service = RetrievalService(db)
            request = RagQueryRequest(
                query=state.query,
                tutor_id=state.tutor_id,
                subject_id=state.subject_id,
                topic_id=state.topic_id,
                language=state.language,
                top_k=state.top_k,
                include_metadata=True,
            )
            chunks, _ = await retrieval_service.retrieve(request)
            state.retrieved_chunks = chunks
            state.context = LangChainRAGService()._format_chunks_for_context(chunks)
            state.citations = LangChainRAGService()._format_citations(chunks)
    except Exception as e:
        state.error = f"Retrieval failed: {str(e)}"
    return state


async def generate_node(state: RAGState) -> RAGState:
    """Generate answer using retrieved context."""
    if state.error or not state.retrieved_chunks:
        state.answer = "I couldn't find relevant information to answer your question."
        return state

    try:
        rag_service = LangChainRAGService()

        # Prompt for educational content generation
        prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert educational tutor for Indian curriculum (CBSE/NCERT).
Answer the student's question using ONLY the provided context from NCERT textbooks and supplemental materials.
Be clear, accurate, and pedagogically sound. Use examples and explanations appropriate for Class 8 level.

Guidelines:
- If the context doesn't contain enough information, say so honestly
- Cite sources using the citation numbers [Source X] in your answer
- Explain concepts step-by-step for educational clarity
- Use simple language appropriate for Class 8 students
- Include relevant examples from the curriculum"""),
            ("human", """Context:
{context}

Question: {query}

Answer the question using the context above. Cite sources as [Source X].""")
        ])

        chain = prompt | rag_service.llm | StrOutputParser()

        answer = await chain.ainvoke({
            "context": state.context,
            "query": state.query
        })

        state.answer = answer
    except Exception as e:
        state.error = f"Generation failed: {str(e)}"
        state.answer = "I encountered an error while generating the answer."

    return state


async def verify_node(state: RAGState) -> RAGState:
    """Verify the answer quality (optional enhancement)."""
    # This could be extended to verify factual accuracy, check for hallucinations, etc.
    # For now, we'll just pass through
    return state


# Build the LangGraph
def build_rag_graph() -> StateGraph:
    """Build the RAG LangGraph workflow."""
    workflow = StateGraph(RAGState)

    workflow.add_node("retrieve", retrieve_node)
    workflow.add_node("generate", generate_node)
    workflow.add_node("verify", verify_node)

    workflow.set_entry_point("retrieve")
    workflow.add_edge("retrieve", "generate")
    workflow.add_edge("generate", "verify")
    workflow.add_edge("verify", END)

    return workflow.compile()


# Compiled graph instance
rag_graph = build_rag_graph()


class EducationalRAGPipeline:
    """High-level pipeline for educational RAG operations."""

    def __init__(self):
        self.graph = rag_graph

    async def query(
        self,
        query: str,
        tutor_id: UUID,
        subject_id: Optional[UUID] = None,
        topic_id: Optional[UUID] = None,
        language: str = "en",
        top_k: int = 5,
    ) -> Dict[str, Any]:
        """Execute the RAG pipeline for a query."""
        initial_state = RAGState(
            query=query,
            tutor_id=tutor_id,
            subject_id=subject_id,
            topic_id=topic_id,
            language=language,
            top_k=top_k,
        )

        final_state = await self.graph.ainvoke(initial_state)

        return {
            "query": query,
            "answer": final_state.get("answer", ""),
            "citations": final_state.get("citations", []),
            "retrieved_chunks_count": len(final_state.get("retrieved_chunks", [])),
            "error": final_state.get("error"),
        }

    async def generate_lesson_plan(
        self,
        topic_name: str,
        tutor_id: UUID,
        subject_id: UUID,
        topic_id: UUID,
        duration_minutes: int = 45,
        grade: str = "8",
    ) -> Dict[str, Any]:
        """Generate a lesson plan for a specific topic."""
        query = f"""Create a detailed lesson plan for "{topic_name}" for Class {grade} {subject_id}.
Duration: {duration_minutes} minutes.
Include: learning objectives, key concepts, teaching activities, assessment questions, and homework.
Base the plan on NCERT curriculum and pedagogical best practices."""

        return await self.query(
            query=query,
            tutor_id=tutor_id,
            subject_id=subject_id,
            topic_id=topic_id,
            top_k=10,  # More context for lesson planning
        )

    async def generate_assessment(
        self,
        topic_name: str,
        tutor_id: UUID,
        subject_id: UUID,
        topic_id: UUID,
        num_questions: int = 10,
        difficulty: str = "mixed",
    ) -> Dict[str, Any]:
        """Generate assessment questions for a topic."""
        query = f"""Create {num_questions} assessment questions for "{topic_name}" for Class 8.
Difficulty: {difficulty}.
Include: multiple choice, short answer, and long answer questions with answer keys and marking scheme.
Base questions on NCERT curriculum and typical exam patterns."""

        return await self.query(
            query=query,
            tutor_id=tutor_id,
            subject_id=subject_id,
            topic_id=topic_id,
            top_k=10,
        )

    async def evaluate_answer(
        self,
        question: str,
        student_answer: str,
        tutor_id: UUID,
        subject_id: UUID,
        topic_id: UUID,
    ) -> Dict[str, Any]:
        """Evaluate a student's answer against the curriculum."""
        query = f"""Evaluate this student answer for the question: "{question}"

Student Answer: {student_answer}

Provide:
1. Score (0-100)
2. Correctness assessment
3. Missing key concepts
4. Constructive feedback
5. Suggested improvement

Base evaluation on NCERT Class 8 curriculum standards."""

        return await self.query(
            query=query,
            tutor_id=tutor_id,
            subject_id=subject_id,
            topic_id=topic_id,
            top_k=8,
        )

    async def generate_practice(
        self,
        student_weak_topics: List[str],
        tutor_id: UUID,
        subject_id: UUID,
    ) -> Dict[str, Any]:
        """Generate personalized practice for student's weak topics."""
        topics_str = ", ".join(student_weak_topics)
        query = f"""Create personalized practice exercises for a Class 8 student struggling with: {topics_str}.
Include: concept review, worked examples, practice problems with solutions, and tips for improvement.
Focus on building conceptual understanding and addressing common misconceptions."""

        return await self.query(
            query=query,
            tutor_id=tutor_id,
            subject_id=subject_id,
            top_k=10,
        )