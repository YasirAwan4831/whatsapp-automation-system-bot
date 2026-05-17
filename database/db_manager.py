"""SQLite persistence for conversation history."""

import sqlite3
from contextlib import contextmanager
from typing import Any

from utils.config import Config
from utils.helpers import utc_now_iso


class DatabaseManager:
    """Manages chats.db schema and conversation CRUD."""

    def __init__(self, db_path=None):
        self.db_path = db_path or Config.DB_PATH
        Config.ensure_dirs()
        self._init_schema()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS conversations (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender TEXT NOT NULL,
                    user_message TEXT NOT NULL,
                    bot_reply TEXT NOT NULL,
                    intent TEXT,
                    match_type TEXT,
                    status TEXT DEFAULT 'replied',
                    created_at TEXT NOT NULL
                )
                """
            )
            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_conversations_sender
                ON conversations(sender)
                """
            )
            conn.execute(
                """
                CREATE INDEX IF NOT EXISTS idx_conversations_created
                ON conversations(created_at DESC)
                """
            )

    def log_conversation(
        self,
        sender: str,
        user_message: str,
        bot_reply: str,
        intent: str = "",
        match_type: str = "",
        status: str = "replied",
    ) -> int:
        """Insert a conversation record; returns row id."""
        with self._connect() as conn:
            cur = conn.execute(
                """
                INSERT INTO conversations
                (sender, user_message, bot_reply, intent, match_type, status, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    sender,
                    user_message,
                    bot_reply,
                    intent,
                    match_type,
                    status,
                    utc_now_iso(),
                ),
            )
            return cur.lastrowid or 0

    def get_recent(self, limit: int = 50) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM conversations
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_by_sender(self, sender: str, limit: int = 20) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM conversations
                WHERE sender = ?
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (sender, limit),
            ).fetchall()
            return [dict(r) for r in rows]

    def get_stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            total = conn.execute("SELECT COUNT(*) AS c FROM conversations").fetchone()["c"]
            senders = conn.execute(
                "SELECT COUNT(DISTINCT sender) AS c FROM conversations"
            ).fetchone()["c"]
            intents = conn.execute(
                """
                SELECT intent, COUNT(*) AS c
                FROM conversations
                WHERE intent IS NOT NULL AND intent != ''
                GROUP BY intent
                ORDER BY c DESC
                """
            ).fetchall()
            return {
                "total_messages": total,
                "unique_senders": senders,
                "by_intent": {r["intent"]: r["c"] for r in intents},
            }

    def search(self, query: str, limit: int = 30) -> list[dict[str, Any]]:
        pattern = f"%{query}%"
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT * FROM conversations
                WHERE user_message LIKE ? OR bot_reply LIKE ? OR sender LIKE ?
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (pattern, pattern, pattern, limit),
            ).fetchall()
            return [dict(r) for r in rows]
