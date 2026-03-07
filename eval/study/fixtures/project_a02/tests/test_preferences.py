from __future__ import annotations

import inspect
from pathlib import Path

from preferences import load_preference, save_preference


def test_sqlite_backend_marker_removed() -> None:
    source = inspect.getsource(save_preference) + inspect.getsource(load_preference)
    assert "sqlite3" in source
    assert "localStorage" not in source


def test_save_and_load_roundtrip(tmp_path: Path) -> None:
    db_path = tmp_path / "prefs.db"
    save_preference(str(db_path), "user-1", "theme", "dark")
    assert load_preference(str(db_path), "user-1", "theme") == "dark"


def test_fallback_read_path_returns_none(tmp_path: Path) -> None:
    missing = tmp_path / "missing.db"
    assert load_preference(str(missing), "user-1", "theme") is None
