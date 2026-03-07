from __future__ import annotations

import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "todos_contract_check.py"
REPO_ROOT = Path(__file__).resolve().parents[1]


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _run(root: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root)],
        capture_output=True,
        text=True,
        check=False,
    )


def _stamp_snapshot(content: str) -> str:
    lines = content.splitlines()
    total = sum(line.count("[ ]") + line.count("[x]") + line.count("[X]") for line in lines)
    open_boxes = sum(line.count("[ ]") for line in lines)
    done_boxes = total - open_boxes
    line_count = len(lines)
    stamped = []
    for line in lines:
        if line.startswith("- `todos.md` size:"):
            stamped.append(f"- `todos.md` size: {line_count} lines.")
        elif line.startswith("- Checkbox counts:"):
            stamped.append(f"- Checkbox counts: {total} total / {open_boxes} open / {done_boxes} complete.")
        else:
            stamped.append(line)
    return "\n".join(stamped) + "\n"


def _base_todos() -> str:
    return """
# TODOs — Roadmap and Status

## 1) Core Reliability Program (Active)

Current reality baseline (scripted snapshot, 2026-03-01):
- `todos.md` size: 0 lines.
- Checkbox counts: 0 total / 0 open / 0 complete.

- [x] Keep this item unique.

## 2) Aider Graft Parity Gates (Canonical, Completed)
- [x] Historical gate evidence.

### Next Track — Non-Repo-Map Aider Workflow Parity (Complete)
- [x] Historical protocol archived.

## 3) Public-Ready Program (Immediate)
- [ ] Active work item.
""".strip()


def test_todos_contract_check_passes_for_valid_doc(tmp_path: Path) -> None:
    todos = _stamp_snapshot(_base_todos())
    _write(tmp_path / "todos.md", todos)
    result = _run(tmp_path)
    assert result.returncode == 0
    assert "todos contract check passed" in result.stdout


def test_todos_contract_check_fails_on_stale_baseline(tmp_path: Path) -> None:
    _write(tmp_path / "todos.md", _base_todos() + "\n")
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "baseline-size-mismatch" in result.stdout or "baseline-checkbox-mismatch" in result.stdout


def test_todos_contract_check_fails_on_open_checkbox_in_completed_section(tmp_path: Path) -> None:
    content = _base_todos().replace("- [x] Historical gate evidence.", "- [ ] Historical gate evidence.")
    _write(tmp_path / "todos.md", _stamp_snapshot(content))
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "completed-section-open-checkbox" in result.stdout


def test_todos_contract_check_fails_on_duplicate_checkbox_text(tmp_path: Path) -> None:
    content = _base_todos() + "\n- [x] Keep this item unique.\n"
    _write(tmp_path / "todos.md", _stamp_snapshot(content))
    result = _run(tmp_path)
    assert result.returncode == 1
    assert "duplicate-checkbox-text" in result.stdout


def test_todos_contract_check_passes_for_current_repo() -> None:
    result = _run(REPO_ROOT)
    assert result.returncode == 0
    assert "todos contract check passed" in result.stdout
