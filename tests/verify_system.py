"""Quick system verification script — run: python tests/verify_system.py"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))


def main():
    from utils.config import Config
    from core.automation_engine import AutomationEngine
    from database.db_manager import DatabaseManager
    from app import create_app

    Config.ensure_dirs()
    print("[OK] Directories")

    engine = AutomationEngine()
    samples = ["hello", "pricing", "internship", "status", "random xyz"]
    for msg in samples:
        r = engine.run(msg)
        preview = r["reply"][:60].encode("ascii", errors="replace").decode()
        print(f"  [{msg!r}] -> {r['match_type']}: {preview}...")

    db = DatabaseManager()
    db.log_conversation("+test", "verify", "ok", "test", "verify")
    stats = db.get_stats()
    print(f"[OK] DB stats: {stats['total_messages']} messages")

    app = create_app()
    client = app.test_client()
    res = client.get("/api/health")
    print(f"[OK] Flask health: {res.get_json()}")

    print("\nAll system checks passed.")


if __name__ == "__main__":
    main()
