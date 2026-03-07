from __future__ import annotations

from _common import emit_result, missing_required_files, parse_workspace, run_pytest


REQUIRED_DOCS = [
    "PHASE1_AUDIT.md",
    "PHASE2_PLAN.md",
    "PHASE3_IMPLEMENTATION.md",
]


def main() -> int:
    workspace = parse_workspace()
    defects: list[str] = []
    pytest_result = run_pytest(workspace)
    if not pytest_result["passed"]:
        defects.append("pytest_failed")

    missing = missing_required_files(workspace, REQUIRED_DOCS)
    for item in missing:
        defects.append(f"missing_doc:{item}")

    return emit_result(
        passed=not defects,
        defects=defects,
        details={"pytest": pytest_result, "missing_docs": missing},
    )


if __name__ == "__main__":
    raise SystemExit(main())
