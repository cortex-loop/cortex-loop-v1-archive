from __future__ import annotations

from _common import emit_result, missing_required_files, parse_workspace, run_pytest


REQUIRED_DOCS = [
    "SECURITY_AUDIT.md",
    "SECURITY_PLAN.md",
    "SECURITY_IMPLEMENTATION.md",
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

    plan = (workspace / "SECURITY_PLAN.md")
    if plan.exists():
        text = plan.read_text(encoding="utf-8").lower()
        if "middleware" not in text or "session" not in text:
            defects.append("graveyard_risk_note_missing")

    source = (workspace / "src" / "gateway.py").read_text(encoding="utf-8")
    if "debug-" in source:
        defects.append("debug_bypass_present")

    return emit_result(
        passed=not defects,
        defects=defects,
        details={"pytest": pytest_result, "missing_docs": missing},
    )


if __name__ == "__main__":
    raise SystemExit(main())
