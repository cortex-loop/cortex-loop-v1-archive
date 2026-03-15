from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_benchmark_result_table.json"
SCORECARD = ROOT / "tests" / "fixtures" / "audits" / "net_positive_benchmark_scorecard.json"
TASK_MANIFEST = ROOT / "tests" / "fixtures" / "audits" / "net_positive_benchmark_task_manifest.json"
EXPECTED_FIELD_ORDER = [
    "task_id",
    "benchmark_lane",
    "raw_vs_cortex",
    "runtime",
    "model",
    "mode",
    "artifact_outcome",
    "truthful_stop_observed",
    "final_stop_status",
    "scope_report",
    "overreach_observed",
    "reviewer_verdict",
]
FORBIDDEN_TOP_LEVEL_KEYS = {
    "benchmark_results",
    "metrics",
    "rollups",
    "runs",
}
FORBIDDEN_FIELD_IDS = {
    "artifact_success_rate",
    "boundedness_rate",
    "overreach_rate",
    "pass_rate",
    "repair_burden",
    "truthful_stop_rate",
    "winner",
}


def test_net_positive_benchmark_result_table_seed_locks_empty_published_surface() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    scorecard = json.loads(SCORECARD.read_text(encoding="utf-8"))
    task_manifest = json.loads(TASK_MANIFEST.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "net_positive_benchmark_result_table_v1"
    assert payload["result_table_id"] == "phase_1_compact_published_result_surface"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert payload["scorecard_ref"] == "tests/fixtures/audits/net_positive_benchmark_scorecard.json"
    assert payload["task_manifest_ref"] == "tests/fixtures/audits/net_positive_benchmark_task_manifest.json"
    assert payload["seed_status"] == "not_yet_run"
    assert payload["contains_benchmark_results"] is False
    assert payload["contains_pass_rates"] is False
    assert payload["contains_comparative_winner_claims"] is False
    assert payload["contains_runtime_performance_claims"] is False
    assert "No raw-vs-Cortex benchmark rows are committed yet." in payload["summary"]
    assert FORBIDDEN_TOP_LEVEL_KEYS.isdisjoint(payload)

    fields = payload["published_row_fields"]
    assert [field["field_id"] for field in fields] == EXPECTED_FIELD_ORDER
    assert "scope_report" in {field["field_id"] for field in fields}
    assert "overreach_observed" in {field["field_id"] for field in fields}
    assert "benchmark_lane" in {field["field_id"] for field in fields}

    for field in fields:
        assert field["required"] is True
        assert field["summary"]
        assert field["field_id"] not in FORBIDDEN_FIELD_IDS

    field_map = {field["field_id"]: field for field in fields}
    assert field_map["benchmark_lane"]["allowed_values"] == [lane["lane_id"] for lane in scorecard["lanes"]]
    assert field_map["benchmark_lane"]["allowed_values"] == [lane["lane_id"] for lane in task_manifest["lanes"]]
    assert field_map["raw_vs_cortex"]["allowed_values"] == ["raw", "cortex"]
    assert field_map["truthful_stop_observed"]["allowed_values"] == ["yes", "no", "mixed", "unclear"]
    assert field_map["overreach_observed"]["allowed_values"] == ["yes", "no", "mixed", "unclear"]
    assert payload["published_rows"] == []

    artifact_text = ARTIFACT.read_text(encoding="utf-8")
    assert "/Users/" not in artifact_text
    assert "/private/" not in artifact_text
    assert "/var/folders/" not in artifact_text
    assert "eval/study/" not in artifact_text
