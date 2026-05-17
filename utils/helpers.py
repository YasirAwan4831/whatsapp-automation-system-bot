"""General-purpose helper functions."""

from datetime import datetime, timezone


def utc_now_iso() -> str:
    """Return current UTC timestamp as ISO string."""
    return datetime.now(timezone.utc).isoformat()


def format_display_time(iso_timestamp: str) -> str:
    """Format ISO timestamp for dashboard display."""
    try:
        dt = datetime.fromisoformat(iso_timestamp.replace("Z", "+00:00"))
        return dt.strftime("%Y-%m-%d %H:%M:%S UTC")
    except (ValueError, TypeError):
        return iso_timestamp or "—"


def truncate(text: str, length: int = 80) -> str:
    """Truncate long text with ellipsis."""
    if len(text) <= length:
        return text
    return text[: length - 3] + "..."
