"""JSON file read/write utilities."""

import json
from pathlib import Path
from typing import Any

from utils.config import Config


def read_json(path: Path, default: Any = None) -> Any:
    """Load JSON from disk; return default if missing or invalid."""
    if default is None:
        default = {}
    if not path.exists():
        return default
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return default


def write_json(path: Path, data: Any) -> bool:
    """Persist data as formatted JSON."""
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
        return True
    except OSError:
        return False


def backup_file(path: Path) -> Path | None:
    """Copy a file into storage/backups with timestamp."""
    if not path.exists():
        return None
    Config.ensure_dirs()
    stamp = __import__("datetime").datetime.now().strftime("%Y%m%d_%H%M%S")
    dest = Config.STORAGE_DIR / "backups" / f"{path.stem}_{stamp}{path.suffix}"
    dest.write_bytes(path.read_bytes())
    return dest
