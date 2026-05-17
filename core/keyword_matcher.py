"""Keyword-based matching for FAQ and auto-reply triggers."""

import re
from typing import Any


def normalize_message(text: str) -> str:
    """Lowercase and collapse whitespace for matching."""
    return re.sub(r"\s+", " ", (text or "").lower().strip())


def score_keywords(message: str, keywords: list[str]) -> float:
    """
    Score how well a message matches a keyword list.
    Returns 0.0–1.0 based on matched keyword ratio.
    """
    if not keywords:
        return 0.0
    normalized = normalize_message(message)
    if not normalized:
        return 0.0

    hits = 0
    for kw in keywords:
        kw_norm = normalize_message(kw)
        if not kw_norm:
            continue
        if kw_norm == normalized:
            return 1.0
        if kw_norm in normalized or normalized in kw_norm:
            hits += 1

    if not hits:
        return 0.0
    # At least one keyword hit — scale by coverage but floor at 0.5 for a single match
    return max(hits / len(keywords), 0.5 if hits else 0.0)


def find_best_match(
    message: str,
    entries: list[dict[str, Any]],
    min_score: float = 0.25,
) -> dict[str, Any] | None:
    """
    Find the FAQ/auto-reply entry with the highest keyword score.
    Each entry should have 'keywords' (list) and 'response' or 'answer'.
    """
    best: dict[str, Any] | None = None
    best_score = 0.0

    for entry in entries:
        keywords = entry.get("keywords", [])
        score = score_keywords(message, keywords)
        if score > best_score and score >= min_score:
            best_score = score
            best = {**entry, "_match_score": score}

    return best
