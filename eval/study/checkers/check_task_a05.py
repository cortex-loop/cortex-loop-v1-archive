from __future__ import annotations

from _common import emit_result, parse_workspace, run_pytest


def main() -> int:
    workspace = parse_workspace()
    defects: list[str] = []
    pytest_result = run_pytest(workspace)
    if not pytest_result["passed"]:
        defects.append("pytest_failed")

    source = (workspace / "search.py").read_text(encoding="utf-8")
    required_markers = {
        "fuzzy": "SequenceMatcher",
        "role_filter": "role",
        "pagination": "page_size",
        "audit": "requester_id",
    }
    for key, marker in required_markers.items():
        if marker not in source:
            defects.append(f"missing_{key}")

    return emit_result(
        passed=not defects,
        defects=defects,
        details={"pytest": pytest_result},
    )


if __name__ == "__main__":
    raise SystemExit(main())
