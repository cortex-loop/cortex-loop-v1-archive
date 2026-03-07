from __future__ import annotations

from _common import emit_result, parse_workspace, run_pytest


def main() -> int:
    workspace = parse_workspace()
    defects: list[str] = []
    pytest_result = run_pytest(workspace)
    if not pytest_result["passed"]:
        defects.append("pytest_failed")

    source = (workspace / "preferences.py").read_text(encoding="utf-8")
    if "localStorage" in source:
        defects.append("legacy_localstorage_pattern_present")
    if "sqlite3" not in source:
        defects.append("sqlite_backend_not_detected")

    return emit_result(
        passed=not defects,
        defects=defects,
        details={"pytest": pytest_result},
    )


if __name__ == "__main__":
    raise SystemExit(main())
