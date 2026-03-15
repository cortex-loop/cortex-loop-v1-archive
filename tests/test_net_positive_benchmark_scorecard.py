from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_benchmark_scorecard.json"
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


def test_net_positive_benchmark_scorecard_seed_locks_phase_1_shape() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "net_positive_benchmark_scorecard_v1"
    assert payload["scorecard_id"] == "phase_1_benchmark_lane_split"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert {lane["lane_id"] for lane in payload["lanes"]} == REQUIRED_LANES
    assert {field["field_id"] for field in payload["per_run_metadata_fields"]} == REQUIRED_METADATA_FIELDS
    assert {metric["metric_id"] for metric in payload["core_metrics"]} == REQUIRED_CORE_METRICS

    baseline = payload["baseline"]
    assert baseline["status"] == "not_yet_run"
    assert baseline["runs"] == []
    assert "No raw-vs-Cortex benchmark runs are committed yet." in baseline["summary"]
    assert {rollup["lane_id"] for rollup in baseline["lane_rollups"]} == REQUIRED_LANES

    for rollup in baseline["lane_rollups"]:
        assert rollup["run_count"] == 0
        assert rollup["raw_run_count"] == 0
        assert rollup["cortex_run_count"] == 0
        assert set(rollup["metrics"]) == REQUIRED_CORE_METRICS
        assert all(value is None for value in rollup["metrics"].values())

    artifact_text = ARTIFACT.read_text(encoding="utf-8")
    assert "/Users/" not in artifact_text
    assert "/private/" not in artifact_text
    assert "/var/folders/" not in artifact_text
