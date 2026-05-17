"""Tests for bot engine and automation pipeline."""

import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core.automation_engine import AutomationEngine
from core.intent_detector import Intent, detect_intent
from core.keyword_matcher import find_best_match, score_keywords


@pytest.fixture
def engine():
    return AutomationEngine()


def test_detect_greeting_intent():
    assert detect_intent("Hello there!") == Intent.GREETING


def test_detect_pricing_intent():
    assert detect_intent("What is your pricing?") == Intent.PRICING


def test_keyword_score():
    score = score_keywords("tell me about services", ["service", "services"])
    assert score > 0


def test_faq_match_services(engine):
    result = engine.run("What services do you offer?")
    assert result["match_type"] in ("faq_keyword", "intent", "auto_reply")
    assert "service" in result["reply"].lower() or "automation" in result["reply"].lower()


def test_unknown_message_fallback(engine):
    result = engine.run("xyzzy plugh random nonsense 12345")
    assert result["match_type"] == "unknown"
    assert len(result["reply"]) > 10


def test_auto_reply_status(engine):
    result = engine.run("system status ping")
    assert result["match_type"] == "auto_reply"
    assert "online" in result["reply"].lower()
