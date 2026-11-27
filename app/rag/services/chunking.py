"""Text Chunking Service for educational RAG."""

import re
from typing import List

import tiktoken

from app.rag.utils.text_processing import clean_text, normalize_whitespace


class TextChunkingService:
    """Service for chunking educational text into semantic chunks."""

    def __init__(
        self,
        chunk_size: int = 500,
        chunk_overlap: int = 50,
        encoding_name: str = "cl100k_base",
    ):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.encoding = tiktoken.get_encoding(encoding_name)

    def count_tokens(self, text: str) -> int:
        """Count tokens in text."""
        return len(self.encoding.encode(text))

    def chunk_text(
        self,
        text: str,
        chunk_size: int | None = None,
        chunk_overlap: int | None = None,
    ) -> List[str]:
        """Chunk text using semantic boundaries (headings, paragraphs) with sliding window fallback."""
        chunk_size = chunk_size or self.chunk_size
        chunk_overlap = chunk_overlap or self.chunk_overlap

        # Clean and normalize text
        text = normalize_whitespace(clean_text(text))

        if not text.strip():
            return []

        # Try semantic chunking first (by headings/sections)
        chunks = self._semantic_chunk(text, chunk_size, chunk_overlap)

        # If semantic chunking produces too few or too many chunks, use sliding window
        if len(chunks) == 1 and self.count_tokens(chunks[0]) > chunk_size * 2:
            chunks = self._sliding_window_chunk(text, chunk_size, chunk_overlap)
        elif len(chunks) > 0 and all(self.count_tokens(c) < chunk_size // 4 for c in chunks):
            # Chunks too small, merge with sliding window
            chunks = self._sliding_window_chunk(text, chunk_size, chunk_overlap)

        return chunks

    def _semantic_chunk(
        self,
        text: str,
        chunk_size: int,
        chunk_overlap: int,
    ) -> List[str]:
        """Chunk by semantic boundaries (headings, sections, paragraphs)."""
        # Split by common heading patterns (NCERT uses numbered sections)
        heading_pattern = r'(?:\n|^)(?:\d+\.\d+\s+|\d+\.\s+|[A-Z][a-z]+\s+\d+[:.]?\s+|Chapter\s+\d+|Section\s+\d+|Unit\s+\d+|Lesson\s+\d+)'

        # First try to split by major headings
        sections = re.split(heading_pattern, text)

        # If no clear headings, split by double newlines (paragraphs)
        if len(sections) <= 1:
            sections = re.split(r'\n\s*\n', text)

        chunks = []
        current_chunk = ""
        current_tokens = 0

        for section in sections:
            section = section.strip()
            if not section:
                continue

            section_tokens = self.count_tokens(section)

            # If section itself is too large, split it further
            if section_tokens > chunk_size:
                # Flush current chunk first
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = ""
                    current_tokens = 0

                # Split large section by sentences
                sub_chunks = self._split_by_sentences(section, chunk_size, chunk_overlap)
                chunks.extend(sub_chunks)
                continue

            # Check if adding this section exceeds chunk size
            if current_tokens + section_tokens > chunk_size and current_chunk:
                chunks.append(current_chunk.strip())
                # Start new chunk with overlap
                overlap_text = self._get_overlap_text(current_chunk, chunk_overlap)
                current_chunk = overlap_text + "\n\n" + section
                current_tokens = self.count_tokens(current_chunk)
            else:
                if current_chunk:
                    current_chunk += "\n\n" + section
                else:
                    current_chunk = section
                current_tokens = self.count_tokens(current_chunk)

        # Add final chunk
        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        return chunks

    def _split_by_sentences(
        self,
        text: str,
        chunk_size: int,
        chunk_overlap: int,
    ) -> List[str]:
        """Split text by sentences with token limit."""
        # Simple sentence splitting (can be improved with spacy/nltk)
        sentences = re.split(r'(?<=[.!?])\s+', text)

        chunks = []
        current_chunk = ""
        current_tokens = 0

        for sentence in sentences:
            sentence = sentence.strip()
            if not sentence:
                continue

            sentence_tokens = self.count_tokens(sentence)

            if sentence_tokens > chunk_size:
                # Sentence too long, force split by tokens
                if current_chunk:
                    chunks.append(current_chunk.strip())
                    current_chunk = ""
                    current_tokens = 0
                chunks.extend(self._force_split_by_tokens(sentence, chunk_size, chunk_overlap))
                continue

            if current_tokens + sentence_tokens > chunk_size and current_chunk:
                chunks.append(current_chunk.strip())
                overlap_text = self._get_overlap_text(current_chunk, chunk_overlap)
                current_chunk = overlap_text + " " + sentence
                current_tokens = self.count_tokens(current_chunk)
            else:
                if current_chunk:
                    current_chunk += " " + sentence
                else:
                    current_chunk = sentence
                current_tokens = self.count_tokens(current_chunk)

        if current_chunk.strip():
            chunks.append(current_chunk.strip())

        return chunks

    def _force_split_by_tokens(
        self,
        text: str,
        chunk_size: int,
        chunk_overlap: int,
    ) -> List[str]:
        """Force split text by token count."""
        tokens = self.encoding.encode(text)
        chunks = []

        for i in range(0, len(tokens), chunk_size - chunk_overlap):
            chunk_tokens = tokens[i:i + chunk_size]
            chunk_text = self.encoding.decode(chunk_tokens)
            chunks.append(chunk_text)

        return chunks

    def _sliding_window_chunk(
        self,
        text: str,
        chunk_size: int,
        chunk_overlap: int,
    ) -> List[str]:
        """Sliding window chunking by tokens."""
        tokens = self.encoding.encode(text)
        chunks = []

        for i in range(0, len(tokens), chunk_size - chunk_overlap):
            chunk_tokens = tokens[i:i + chunk_size]
            chunk_text = self.encoding.decode(chunk_tokens)
            chunks.append(chunk_text)

        return chunks

    def _get_overlap_text(self, text: str, overlap_tokens: int) -> str:
        """Get last N tokens from text for overlap."""
        tokens = self.encoding.encode(text)
        if len(tokens) <= overlap_tokens:
            return text
        overlap_token_slice = tokens[-overlap_tokens:]
        return self.encoding.decode(overlap_token_slice)

    def chunk_with_metadata(
        self,
        text: str,
        base_metadata: dict | None = None,
        chunk_size: int | None = None,
        chunk_overlap: int | None = None,
    ) -> List[dict]:
        """Chunk text and return chunks with metadata."""
        chunks = self.chunk_text(text, chunk_size, chunk_overlap)

        result = []
        for i, chunk in enumerate(chunks):
            metadata = {
                "chunk_index": i,
                "token_count": self.count_tokens(chunk),
                **(base_metadata or {}),
            }
            result.append({
                "content": chunk,
                "metadata": metadata,
            })

        return result