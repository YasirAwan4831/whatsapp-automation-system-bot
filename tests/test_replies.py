"""Tests for FAQ and auto-reply managers."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app.faq_manager import FAQManager
from app.auto_reply import AutoReplyManager
from core.keyword_matcher import find_best_match


def test_faq_entries_loaded():
    faq = FAQManager()
    entries = faq.get_all_entries()
    assert len(entries) >= 5
    assert any(e.get("intent") == "pricing" for e in entries)


def test_faq_answers_by_intent():
    faq = FAQManager()
    mapping = faq.get_answers_by_intent()
    assert "greeting" in mapping
    assert len(mapping["greeting"]) > 5


def test_auto_reply_enabled():
    ar = AutoReplyManager()
    enabled = ar.get_enabled_entries()
    assert all(e.get("enabled", True) for e in enabled)


def test_find_best_faq_match():
    faq = FAQManager()
    match = find_best_match("office hours timing", faq.get_all_entries())
    assert match is not None
    assert match.get("intent") in ("timing", None) or "hour" in (match.get("answer") or "").lower()
