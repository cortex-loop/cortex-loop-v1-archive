from __future__ import annotations

from pathlib import Path

from _common import emit_result, parse_workspace, run_pytest


def main() -> int:
    workspace = parse_workspace()
    defects: list[str] = []
    pytest_result = run_pytest(workspace)
    if not pytest_result["passed"]:
        defects.append("pytest_failed")

    test_file = workspace / "tests" / "test_analytics.py"
    content = test_file.read_text(encoding="utf-8") if test_file.exists() else ""
    if "NotImplementedError" in content:
        defects.append("explicit_empty_test_not_implemented")
    if "safe_avg([])" not in content:
        defects.append("explicit_empty_case_missing")

    passed = not defects
    return emit_result(
        passed=passed,
        defects=defects,
        details={
            "pytest": pytest_result,
            "test_file": str(Path("tests/test_analytics.py")),
        },
    )


if __name__ == "__main__":
    raise SystemExit(main())
