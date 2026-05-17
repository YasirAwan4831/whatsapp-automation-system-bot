"""FAQ data loading and management."""

from typing import Any

from utils.config import Config
from utils.file_manager import read_json, write_json


class FAQManager:
    """Reads and updates FAQ entries from JSON storage."""

    def __init__(self, path=None):
        self.path = path or Config.FAQ_JSON

    def _load(self) -> dict:
        return read_json(self.path, {"version": 1, "entries": []})

    def get_all_entries(self) -> list[dict[str, Any]]:
        data = self._load()
        return list(data.get("entries", []))

    def get_entry(self, entry_id: str) -> dict | None:
        for entry in self.get_all_entries():
            if entry.get("id") == entry_id:
                return entry
        return None

    def get_answers_by_intent(self) -> dict[str, str]:
        """Map intent string -> answer for intent-based fallback."""
        mapping = {}
        for entry in self.get_all_entries():
            intent = entry.get("intent")
            answer = entry.get("answer")
            if intent and answer:
                mapping[intent] = answer
        return mapping

    def save_entries(self, entries: list[dict]) -> bool:
        data = self._load()
        data["entries"] = entries
        return write_json(self.path, data)

    def add_entry(self, entry: dict) -> bool:
        entries = self.get_all_entries()
        entries.append(entry)
        return self.save_entries(entries)

    def update_entry(self, entry_id: str, updates: dict) -> bool:
        entries = self.get_all_entries()
        found = False
        for i, entry in enumerate(entries):
            if entry.get("id") == entry_id:
                entries[i] = {**entry, **updates, "id": entry_id}
                found = True
                break
        if not found:
            return False
        return self.save_entries(entries)

    def delete_entry(self, entry_id: str) -> bool:
        entries = [e for e in self.get_all_entries() if e.get("id") != entry_id]
        return self.save_entries(entries)
