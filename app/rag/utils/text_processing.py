from typing import List
"""Text processing utilities for educational RAG."""

import re
import unicodedata


def clean_text(text: str) -> str:
    """Clean text by removing artifacts and normalizing."""
    if not text:
        return ""

    # Normalize unicode
    text = unicodedata.normalize("NFKC", text)

    # Remove zero-width characters
    text = re.sub(r'[​-‏﻿]', '', text)

    # Remove excessive whitespace
    text = normalize_whitespace(text)

    return text.strip()


def normalize_whitespace(text: str) -> str:
    """Normalize whitespace in text."""
    if not text:
        return ""

    # Replace various whitespace with single space
    text = re.sub(r'\s+', ' ', text)

    # Normalize newlines
    text = re.sub(r'\n\s*\n\s*\n+', '\n\n', text)

    return text


def extract_headings(text: str) -> List[tuple[str, int]]:
    """Extract headings and their positions from text."""
    heading_patterns = [
        r'(?:\n|^)(Chapter\s+\d+[.:]?\s*.*?)(?:\n|$)',
        r'(?:\n|^)(Section\s+\d+[.:]?\s*.*?)(?:\n|$)',
        r'(?:\n|^)(Unit\s+\d+[.:]?\s*.*?)(?:\n|$)',
        r'(?:\n|^)(Lesson\s+\d+[.:]?\s*.*?)(?:\n|$)',
        r'(?:\n|^)(\d+\.\d+\s+.*?)(?:\n|$)',
        r'(?:\n|^)(\d+\.\s+.*?)(?:\n|$)',
    ]

    headings = []
    for pattern in heading_patterns:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            headings.append((match.group(1).strip(), match.start()))

    # Sort by position
    headings.sort(key=lambda x: x[1])
    return headings


def split_by_headings(text: str) -> List[dict]:
    """Split text by detected headings."""
    headings = extract_headings(text)

    if not headings:
        return [{"heading": None, "content": text.strip(), "start": 0, "end": len(text)}]

    sections = []
    for i, (heading, start) in enumerate(headings):
        end = headings[i + 1][1] if i + 1 < len(headings) else len(text)
        content = text[start:end].strip()
        sections.append({
            "heading": heading,
            "content": content,
            "start": start,
            "end": end,
        })

    return sections


def remove_page_numbers(text: str) -> str:
    """Remove common page number patterns."""
    # Remove standalone numbers on lines
    text = re.sub(r'\n\s*\d+\s*\n', '\n', text)
    # Remove "Page X" patterns
    text = re.sub(r'(?i)page\s+\d+', '', text)
    return text


def extract_key_terms(text: str, max_terms: int = 10) -> List[str]:
    """Extract key terms from educational text (simple frequency-based)."""
    # Remove common stop words
    stop_words = {
        'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
        'of', 'with', 'by', 'from', 'as', 'is', 'was', 'are', 'were', 'be',
        'been', 'being', 'have', 'has', 'had', 'do', 'does', 'did', 'will',
        'would', 'could', 'should', 'may', 'might', 'must', 'can', 'this',
        'that', 'these', 'those', 'i', 'you', 'he', 'she', 'it', 'we', 'they',
        'my', 'your', 'his', 'her', 'its', 'our', 'their', 'me', 'him', 'us',
        'them', 'what', 'which', 'who', 'whom', 'whose', 'where', 'when',
        'why', 'how', 'all', 'each', 'every', 'some', 'any', 'no', 'not',
        'only', 'own', 'same', 'so', 'than', 'too', 'very', 'just', 'now'
    }

    # Extract words
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())

    # Filter stop words and count
    word_freq = {}
    for word in words:
        if word not in stop_words and len(word) > 2:
            word_freq[word] = word_freq.get(word, 0) + 1

    # Sort by frequency
    sorted_terms = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)

    return [term for term, _ in sorted_terms[:max_terms]]


def detect_language(text: str) -> str:
    """Simple language detection for Hindi/English/Hinglish."""
    if not text:
        return "en"

    # Count Devanagari characters
    devanagari_count = sum(1 for c in text if 'ऀ' <= c <= 'ॿ')
    total_chars = sum(1 for c in text if c.isalpha())

    if total_chars == 0:
        return "en"

    devanagari_ratio = devanagari_count / total_chars

    if devanagari_ratio > 0.5:
        return "hi"
    elif devanagari_ratio > 0.1:
        return "hinglish"
    else:
        return "en"