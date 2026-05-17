"""Process incoming WhatsApp messages through the automation pipeline."""

from dataclasses import dataclass
from typing import Any

from core.automation_engine import AutomationEngine


@dataclass
class ProcessedMessage:
    """Result of processing an inbound user message."""

    sender: str
    user_message: str
    bot_reply: str
    intent: str
    match_type: str
    match_score: float
    metadata: dict[str, Any]


class MessageProcessor:
    """Orchestrates validation, intent detection, and response selection."""

    def __init__(self, engine: AutomationEngine | None = None):
        self.engine = engine or AutomationEngine()

    def process(self, sender: str, body: str) -> ProcessedMessage:
        """Run full pipeline for one inbound message."""
        result = self.engine.run(body)

        return ProcessedMessage(
            sender=sender,
            user_message=body,
            bot_reply=result["reply"],
            intent=result["intent"],
            match_type=result["match_type"],
            match_score=result.get("match_score", 0.0),
            metadata=result.get("metadata", {}),
        )
