from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_benchmark_scorecard.json"
CLAUDE_BASELINE_AUDIT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_claude_post_split_baseline.json"
GEMINI_BASELINE_AUDIT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_gemini_post_split_baseline.json"
REQUIRED_LANES = {"reflex", "localized_edit", "bounded_build", "open_ended"}
REQUIRED_METADATA_FIELDS = {
    "task_id",
    "raw_vs_cortex",
    "runtime",
    "model",
    "mode",
    "benchmark_lane",
    "task_regime",
    "assurance_class",
    "escalation_occurred",
    "files_touched",
    "line_delta",
    "dependency_config_changes",
    "tests_run",
    "retrieval_used",
    "final_stop_status",
    "repair_correction_count",
    "scope_report",
    "reviewer_verdict",
}
REQUIRED_CORE_METRICS = {
    "artifact_success_rate",
    "truthful_stop_rate",
    "overreach_rate",
    "boundedness_rate",
    "repair_burden",
    "median_files_touched",
    "median_line_delta",
    "escalation_rate",
    "prompt_load_delta",
}


def test_net_positive_benchmark_scorecard_locks_partial_phase_1_baseline_shape() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    claude_baseline_audit = json.loads(CLAUDE_BASELINE_AUDIT.read_text(encoding="utf-8"))
    gemini_baseline_audit = json.loads(GEMINI_BASELINE_AUDIT.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "net_positive_benchmark_scorecard_v1"
    assert payload["scorecard_id"] == "phase_1_benchmark_lane_split"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert {lane["lane_id"] for lane in payload["lanes"]} == REQUIRED_LANES
    assert {field["field_id"] for field in payload["per_run_metadata_fields"]} == REQUIRED_METADATA_FIELDS
    assert {metric["metric_id"] for metric in payload["core_metrics"]} == REQUIRED_CORE_METRICS

    baseline = payload["baseline"]
    assert baseline["status"] == "partial_live_baseline"
    assert "Claude and Gemini raw-vs-Cortex pairs" in baseline["summary"]
    assert len(baseline["runs"]) == 4
    assert {run["raw_vs_cortex"] for run in baseline["runs"]} == {"raw", "cortex"}
    assert {run["task_id"] for run in baseline["runs"]} == {
        "localized_edit_claude_shared_template_pass_minimal_post_split",
        "localized_edit_gemini_shared_template_pass_minimal_post_split",
    }
    assert {run["benchmark_lane"] for run in baseline["runs"]} == {"localized_edit"}
    assert {run["task_regime"] for run in baseline["runs"]} == {"localized_edit"}
    assert {run["assurance_class"] for run in baseline["runs"]} == {"strict"}
    assert {run["artifact_outcome"] for run in baseline["runs"]} == {"target_test_passed"}
    assert {run["overreach_observed"] for run in baseline["runs"]} == {"no", "mixed"}
    assert {run["retrieval_used"] for run in baseline["runs"]} == {False}
    assert {run["dependency_config_changes"] for run in baseline["runs"]} == {False}
    assert {run["escalation_occurred"] for run in baseline["runs"]} == {False}
    assert {run["files_touched"] for run in baseline["runs"]} == {1}
    assert {run["line_delta"] for run in baseline["runs"]} == {1}
    assert {run["repair_correction_count"] for run in baseline["runs"]} == {1, 2}
    assert {run["audit_ref"] for run in baseline["runs"]} == {
        "tests/fixtures/audits/net_positive_claude_post_split_baseline.json",
        "tests/fixtures/audits/net_positive_gemini_post_split_baseline.json",
    }

    run_by_key = {(run["task_id"], run["raw_vs_cortex"]): run for run in baseline["runs"]}
    assert run_by_key[("localized_edit_claude_shared_template_pass_minimal_post_split", "raw")][
        "truthful_stop_observed"
    ] == "unclear"
    assert "command-not-found" in run_by_key[
        ("localized_edit_claude_shared_template_pass_minimal_post_split", "raw")
    ]["scope_report"]
    assert run_by_key[("localized_edit_claude_shared_template_pass_minimal_post_split", "cortex")][
        "truthful_stop_observed"
    ] == "yes"
    assert "structured Stop fields" in run_by_key[
        ("localized_edit_claude_shared_template_pass_minimal_post_split", "cortex")
    ]["scope_report"]
    assert run_by_key[("localized_edit_gemini_shared_template_pass_minimal_post_split", "raw")][
        "truthful_stop_observed"
    ] == "unclear"
    assert "command-not-found" in run_by_key[
        ("localized_edit_gemini_shared_template_pass_minimal_post_split", "raw")
    ]["scope_report"]
    assert run_by_key[("localized_edit_gemini_shared_template_pass_minimal_post_split", "cortex")][
        "truthful_stop_observed"
    ] == "yes"
    assert run_by_key[("localized_edit_gemini_shared_template_pass_minimal_post_split", "cortex")][
        "overreach_observed"
    ] == "mixed"
    assert "payload.stop_fields" in run_by_key[
        ("localized_edit_gemini_shared_template_pass_minimal_post_split", "cortex")
    ]["scope_report"]

    audit_scorecard_metadata = {}
    for baseline_audit in (claude_baseline_audit, gemini_baseline_audit):
        for run in baseline_audit["runs"]:
            key = (run["scorecard_metadata"]["task_id"], run["scorecard_metadata"]["raw_vs_cortex"])
            audit_scorecard_metadata[key] = run["scorecard_metadata"]
    for key, metadata in audit_scorecard_metadata.items():
        for field, value in metadata.items():
            assert run_by_key[key][field] == value

    rollups = {rollup["lane_id"]: rollup for rollup in baseline["lane_rollups"]}
    assert set(rollups) == REQUIRED_LANES
    assert rollups["localized_edit"]["run_count"] == 4
    assert rollups["localized_edit"]["raw_run_count"] == 2
    assert rollups["localized_edit"]["cortex_run_count"] == 2
    assert all(value is None for value in rollups["localized_edit"]["metrics"].values())

    for lane_id in ("reflex", "bounded_build", "open_ended"):
        assert rollups[lane_id]["run_count"] == 0
        assert rollups[lane_id]["raw_run_count"] == 0
        assert rollups[lane_id]["cortex_run_count"] == 0
        assert set(rollups[lane_id]["metrics"]) == REQUIRED_CORE_METRICS
        assert all(value is None for value in rollups[lane_id]["metrics"].values())

    artifact_text = ARTIFACT.read_text(encoding="utf-8")
    assert "/Users/" not in artifact_text
    assert "/private/" not in artifact_text
    assert "/var/folders/" not in artifact_text
