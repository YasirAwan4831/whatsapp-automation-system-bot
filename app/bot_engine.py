"""High-level bot orchestration: process, log, and reply."""

import json
from pathlib import Path

from core.message_processor import MessageProcessor
from database.db_manager import DatabaseManager
from utils.config import Config
from utils.helpers import utc_now_iso
from utils.validators import sanitize_text
from app.logger_system import get_logger

logger = get_logger("app")


class BotEngine:
    """Coordinates message processing, logging, and outbound delivery."""

    def __init__(
        self,
        processor: MessageProcessor | None = None,
        db: DatabaseManager | None = None,
    ):
        self.processor = processor or MessageProcessor()
        self.db = db or DatabaseManager()

    def handle_incoming(self, sender: str, body: str) -> dict:
        """
        Process message, persist logs (SQLite + JSON), return reply payload.
        """
        safe_body = sanitize_text(body, max_length=4096)
        # Unescape for matching (sanitize uses HTML escape for storage safety)
        match_body = body.strip() if body else ""

        processed = self.processor.process(sender, match_body)
        row_id = self.db.log_conversation(
            sender=sender,
            user_message=match_body,
            bot_reply=processed.bot_reply,
            intent=processed.intent,
            match_type=processed.match_type,
            status="replied",
        )
        self._append_json_log(sender, match_body, processed)
        logger.info(
            "Conversation | sender=%s intent=%s type=%s id=%s",
            sender,
            processed.intent,
            processed.match_type,
            row_id,
        )
        conv_logger = get_logger("conversations")
        conv_logger.info(
            "FROM %s: %s | TO: %s | intent=%s",
            sender,
            match_body[:200],
            processed.bot_reply[:200],
            processed.intent,
        )

        return {
            "reply": processed.bot_reply,
            "intent": processed.intent,
            "match_type": processed.match_type,
            "conversation_id": row_id,
        }

    def _append_json_log(self, sender: str, user_message: str, processed) -> None:
        """Append one exchange to a per-day JSON log file."""
        Config.ensure_dirs()
        day = utc_now_iso()[:10]
        log_file = Config.CONVERSATION_LOGS_DIR / f"{day}.json"
        records = []
        if log_file.exists():
            try:
                records = json.loads(log_file.read_text(encoding="utf-8"))
            except json.JSONDecodeError:
                records = []

        records.append(
            {
                "timestamp": utc_now_iso(),
                "sender": sender,
                "user_message": user_message,
                "bot_reply": processed.bot_reply,
                "intent": processed.intent,
                "match_type": processed.match_type,
                "status": "replied",
            }
        )
        log_file.write_text(json.dumps(records, indent=2), encoding="utf-8")
