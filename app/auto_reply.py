"""Custom auto-reply template management."""

from typing import Any

from utils.config import Config
from utils.file_manager import read_json, write_json


class AutoReplyManager:
    """Manages keyword-triggered auto-reply templates."""

    def __init__(self, path=None):
        self.path = path or Config.AUTO_REPLIES_JSON

    def _load(self) -> dict:
        return read_json(
            self.path,
            {"version": 1, "default_unknown": "", "entries": []},
        )

    def get_enabled_entries(self) -> list[dict[str, Any]]:
        return [e for e in self._load().get("entries", []) if e.get("enabled", True)]

    def get_all_entries(self) -> list[dict[str, Any]]:
        return list(self._load().get("entries", []))

    def get_default_unknown(self) -> str:
        return self._load().get("default_unknown", "")

    def save_data(self, data: dict) -> bool:
        return write_json(self.path, data)

    def save_entries(self, entries: list[dict]) -> bool:
        data = self._load()
        data["entries"] = entries
        return self.save_data(data)
