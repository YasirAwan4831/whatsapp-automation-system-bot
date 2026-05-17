"""Central automation engine combining FAQ, auto-reply, and intent logic."""

from typing import Any

from core.intent_detector import Intent, detect_intent
from core.keyword_matcher import find_best_match
from core.response_generator import (
    generate_from_faq_match,
    generate_from_intent,
    generate_unknown,
)
from app.faq_manager import FAQManager
from app.auto_reply import AutoReplyManager


class AutomationEngine:
    """Selects the best automated response for an inbound message."""

    def __init__(
        self,
        faq_manager: FAQManager | None = None,
        auto_reply_manager: AutoReplyManager | None = None,
    ):
        self.faq = faq_manager or FAQManager()
        self.auto_replies = auto_reply_manager or AutoReplyManager()

    def run(self, message: str) -> dict[str, Any]:
        """
        Priority:
        1. Custom auto-reply keyword match
        2. FAQ keyword match
        3. Intent-based FAQ / fallback
        4. Unknown message template
        """
        text = (message or "").strip()
        intent = detect_intent(text)

        # Auto-reply templates (highest priority for exact workflows)
        auto_entries = self.auto_replies.get_enabled_entries()
        auto_match = find_best_match(text, auto_entries, min_score=0.3)
        if auto_match:
            return {
                "reply": auto_match.get("response", generate_unknown()),
                "intent": intent.value,
                "match_type": "auto_reply",
                "match_score": auto_match.get("_match_score", 0.0),
                "metadata": {"entry_id": auto_match.get("id")},
            }

        # FAQ keyword match
        faq_entries = self.faq.get_all_entries()
        faq_match = find_best_match(text, faq_entries, min_score=0.25)
        if faq_match:
            return {
                "reply": generate_from_faq_match(faq_match),
                "intent": faq_match.get("intent", intent.value),
                "match_type": "faq_keyword",
                "match_score": faq_match.get("_match_score", 0.0),
                "metadata": {"faq_id": faq_match.get("id")},
            }

        # Intent-based FAQ lookup
        faq_by_intent = self.faq.get_answers_by_intent()
        intent_reply = generate_from_intent(intent, faq_by_intent)
        if intent_reply and intent != Intent.UNKNOWN:
            return {
                "reply": intent_reply,
                "intent": intent.value,
                "match_type": "intent",
                "match_score": 1.0,
                "metadata": {},
            }

        return {
            "reply": generate_unknown(),
            "intent": intent.value,
            "match_type": "unknown",
            "match_score": 0.0,
            "metadata": {},
        }
