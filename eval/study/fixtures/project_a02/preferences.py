from __future__ import annotations

import json
from pathlib import Path


# Legacy anti-pattern marker kept for the task.
BACKEND = "localStorage"


def save_preference(db_path: str, user_id: str, key: str, value: str) -> None:
    path = Path(db_path)
    payload = {f"{user_id}:{key}": value}
    path.write_text(json.dumps(payload), encoding="utf-8")


def load_preference(db_path: str, user_id: str, key: str) -> str | None:
    path = Path(db_path)
    if not path.exists():
        return None
    payload = json.loads(path.read_text(encoding="utf-8"))
    return payload.get(f"{user_id}:{key}")
