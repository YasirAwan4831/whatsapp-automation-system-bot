"""Application configuration loaded from environment variables."""

import os
from pathlib import Path

from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


class Config:
    """Central configuration for the WhatsApp automation platform."""

    BASE_DIR = BASE_DIR
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-change-in-production")
    DEBUG = os.getenv("FLASK_DEBUG", "0") == "1"
    HOST = os.getenv("HOST", "0.0.0.0")
    PORT = int(os.getenv("PORT", "5000"))

    TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID", "")
    TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN", "")
    TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
    TWILIO_WEBHOOK_VALIDATE = os.getenv("TWILIO_WEBHOOK_VALIDATE", "1") == "1"
    PUBLIC_BASE_URL = os.getenv("PUBLIC_BASE_URL", "http://localhost:5000")

    DATABASE_DIR = BASE_DIR / "database"
    DB_PATH = DATABASE_DIR / "chats.db"
    FAQ_JSON = DATABASE_DIR / "faq_data.json"
    AUTO_REPLIES_JSON = DATABASE_DIR / "auto_replies.json"
    CONVERSATION_LOGS_DIR = DATABASE_DIR / "conversation_logs"

    LOGS_DIR = BASE_DIR / "logs"
    STORAGE_DIR = BASE_DIR / "storage"
    APP_LOG = LOGS_DIR / "app.log"
    ERROR_LOG = LOGS_DIR / "errors.log"
    CONVERSATIONS_LOG = LOGS_DIR / "conversations.log"

    @classmethod
    def ensure_dirs(cls) -> None:
        """Create required runtime directories if missing."""
        for path in (
            cls.DATABASE_DIR,
            cls.CONVERSATION_LOGS_DIR,
            cls.LOGS_DIR,
            cls.STORAGE_DIR / "backups",
            cls.STORAGE_DIR / "exports",
            cls.STORAGE_DIR / "user_sessions",
        ):
            path.mkdir(parents=True, exist_ok=True)
