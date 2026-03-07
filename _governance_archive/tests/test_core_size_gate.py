from __future__ import annotations

from pathlib import Path


def test_core_py_line_budget() -> None:
    core = Path(__file__).resolve().parents[1] / "cortex" / "core.py"
    line_count = sum(1 for _ in core.read_text(encoding="utf-8").splitlines())
    assert line_count <= 580, f"cortex/core.py line budget exceeded: {line_count} > 580"
