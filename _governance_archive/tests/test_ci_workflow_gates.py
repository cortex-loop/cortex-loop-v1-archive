from __future__ import annotations

from pathlib import Path


def test_ci_workflow_includes_maintainer_gates_job() -> None:
    workflow = (Path(__file__).resolve().parents[1] / ".github/workflows/ci.yml").read_text(
        encoding="utf-8"
    )
    assert "resolve-range:" in workflow
    assert "maintainer-gates:" in workflow
    assert "range: ${{ steps.range.outputs.range }}" in workflow
    assert "Image metadata check" in workflow
    assert "python3 tools/image_metadata_check.py" in workflow
    assert "GH_TOKEN: ${{ github.token }}" in workflow
    assert "gh auth status" in workflow
    assert "python3 tools/status_consistency_check.py --root ." in workflow
    assert "python3 tools/status_consistency_check.py --root . --closeout-profile pr7" in workflow
    assert "--snapshot-out /tmp/pr7-closeout-snapshot.json" in workflow
    assert "--required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md" in workflow
    assert "python3 tools/pr7_slo_check.py snapshot --repo example-org/cortex-loop --out /tmp/pr7-slo-snapshot.json" not in workflow
    assert (
        "python3 tools/pr7_slo_check.py evaluate --snapshot /tmp/pr7-slo-snapshot.json --required-from-packet docs/evidence/public-ready/pr7-slo-program-status.md --json"
        not in workflow
    )
    assert "python3 tools/change_gate.py" in workflow
    assert "--cumulative-base-ref-file docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt" in workflow
    assert '--cumulative-base-ref "origin/main"' not in workflow
    assert "needs: resolve-range" in workflow
    assert "needs: [resolve-range, repo-hygiene]" in workflow
    assert "needs: [repo-hygiene, maintainer-gates]" in workflow
    assert workflow.count("Resolve commit range") == 1


def test_pr7_slo_daily_workflow_is_wired() -> None:
    workflow = (
        Path(__file__).resolve().parents[1] / ".github/workflows/pr7-slo-daily.yml"
    ).read_text(encoding="utf-8")
    assert "schedule:" in workflow
    assert "workflow_dispatch:" in workflow
    assert "GH_TOKEN: ${{ github.token }}" in workflow
    assert "gh auth status" in workflow
    assert "tools/pr7_slo_check.py snapshot" in workflow
    assert "tools/pr7_slo_check.py evaluate" in workflow
    assert "--require performance --require security_process --json" in workflow
    assert "actions/upload-artifact@v4" in workflow
