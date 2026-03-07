from __future__ import annotations

from pathlib import Path

# NOTE: These are anti-bloat guardrails for hot-path runtime files.
# Any cap increase must happen in a dedicated governance commit with
# explicit rationale and evidence updates.
_RUNTIME_LINE_BUDGETS = {
    "core.py": 580,
    "cli.py": 975,
    "repomap.py": 1320,
}


def test_runtime_hotpath_size_budgets() -> None:
    runtime_dir = Path(__file__).resolve().parents[1] / "cortex"
    violations: list[str] = []
    for filename, budget in _RUNTIME_LINE_BUDGETS.items():
        path = runtime_dir / filename
        line_count = len(path.read_text(encoding="utf-8").splitlines())
        if line_count > budget:
            violations.append(f"{filename}: {line_count} > {budget}")
    assert not violations, "runtime size budget exceeded: " + ", ".join(violations)
