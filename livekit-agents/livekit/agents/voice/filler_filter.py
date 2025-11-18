"""Filler filter module for filtering out filler words during interruptions.

This module provides functionality to detect and filter filler words (like "uh", "umm", "hmm")
when the agent is speaking, preventing false interruptions while allowing real user commands
to interrupt the agent.
"""

from __future__ import annotations

import os
from typing import Sequence


def _get_ignored_words() -> list[str]:
    """Get the list of ignored filler words from environment variable.

    Returns:
        List of normalized (lowercase, stripped) filler words.
    """
    ignored_words_str = os.getenv("IGNORED_WORDS", "uh,umm,hmm,haan")
    ignored_words = [w.strip().lower() for w in ignored_words_str.split(",") if w.strip()]
    return ignored_words


# Global list of ignored words (can be updated at runtime)
_IGNORED_WORDS: list[str] = _get_ignored_words()


def update_ignored_words(words: Sequence[str]) -> None:
    """Update the list of ignored filler words at runtime.

    Args:
        words: Sequence of filler words to ignore (will be normalized to lowercase).
    """
    global _IGNORED_WORDS
    _IGNORED_WORDS = [w.strip().lower() for w in words if w.strip()]


def get_ignored_words() -> list[str]:
    """Get the current list of ignored filler words.

    Returns:
        Copy of the current ignored words list.
    """
    return _IGNORED_WORDS.copy()


def is_filler_only(
    text: str,
    confidence: float | None = None,
    ignored_words: list[str] | None = None,
    min_confidence_threshold: float = 0.5,
) -> bool:
    """Check if the transcript contains only filler words.

    Args:
        text: The transcript text to check.
        confidence: Confidence score of the transcript (if available).
        ignored_words: Custom list of ignored words. If None, uses the global list.
        min_confidence_threshold: Minimum confidence threshold. Transcripts below this
            are treated as fillers (default: 0.5).

    Returns:
        True if the text contains only filler words (or has low confidence), False otherwise.
    """
    if ignored_words is None:
        ignored_words = _IGNORED_WORDS

    # Treat low-confidence murmurs as filler
    if confidence is not None and confidence < min_confidence_threshold:
        return True

    # Normalize and split the text into words
    words = [w.strip().lower() for w in text.split() if w.strip()]

    # If no words, treat as filler
    if not words:
        return True

    # If ANY non-filler word exists, return False (not filler-only)
    for word in words:
        if word not in ignored_words:
            return False

    # All words are fillers
    return True

