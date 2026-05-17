"""Input validation and sanitization helpers."""

import re
from html import escape


PHONE_PATTERN = re.compile(r"^\+?[\d\s\-()]{8,20}$")
MAX_MESSAGE_LENGTH = 4096


def sanitize_text(text: str | None, max_length: int = MAX_MESSAGE_LENGTH) -> str:
    """Strip and escape user-provided message text."""
    if not text:
        return ""
    cleaned = str(text).strip()
    if len(cleaned) > max_length:
        cleaned = cleaned[:max_length]
    return escape(cleaned, quote=False)


def is_valid_phone(phone: str | None) -> bool:
    """Basic phone number format check."""
    if not phone:
        return False
    return bool(PHONE_PATTERN.match(phone.strip()))


def normalize_phone(phone: str) -> str:
    """Normalize WhatsApp sender identifier."""
    return phone.strip().replace(" ", "")
