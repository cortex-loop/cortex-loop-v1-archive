from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase1_baseline_blocker.json"
MASTER_PLAN = ROOT / "docs" / "MASTER_PLAN.md"
EXPECTED_RERUN_IDS = {
    "claude_pass_minimal_post_split_baseline",
    "gemini_pass_minimal_post_split_baseline",
    "openai_pass_minimal_post_split_baseline",
}
FORBIDDEN_TOKENS = (
    "artifact_success_rate",
    "pass_rate",
    "truthful_stop_rate",
    "winner",
)


def test_net_positive_phase1_baseline_blocker_locks_missing_live_baseline_truth() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    text = ARTIFACT.read_text(encoding="utf-8")
    master_plan = MASTER_PLAN.read_text(encoding="utf-8")

    assert payload["schema_version"] == "net_positive_phase1_baseline_blocker_v1"
    assert payload["blocker_id"] == "phase_1_post_split_baseline_not_yet_live"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert payload["phase_id"] == "phase_1_benchmark_lane_split"
    assert payload["blocker_status"] == "live_reruns_required"
    assert "no clean post-split minimal-fix baseline data is live yet" in payload["summary"]

    truth = payload["current_truth"]
    assert truth["post_split_clean_minimal_fix_live_reruns_committed"] is False
    assert truth["raw_baseline_rows_committed"] is False
    assert truth["published_result_rows_committed"] is False
    assert truth["pre_split_pass_minimal_evidence_baseline_eligible"] is False
    assert truth["proof_hardening_reruns_required_for_clean_minimal_fix_baseline"] is False
    assert truth["next_required_move_is_live_post_split_reruns"] is True
    assert truth["next_required_move_is_more_kernel_or_runtime_refactoring"] is False

    blocker_ids = {item["blocker_id"] for item in payload["blockers"]}
    assert blocker_ids == {
        "pre_split_positive_lane_is_historical_only",
        "no_committed_baseline_rows",
        "split_prompt_has_not_been_rerun_live",
    }
    assert {item["rerun_id"] for item in payload["next_live_reruns_required"]} == EXPECTED_RERUN_IDS
    for item in payload["next_live_reruns_required"]:
        assert item["scenario"] == "pass_minimal"
        assert item["required_rows"] == ["raw", "cortex"]
        assert item["why"]

    assert "`scope_report`" in payload["completion_gate"]
    assert "`overreach_observed`" in payload["completion_gate"]
    assert payload["out_of_scope"] == [
        "more kernel refactoring",
        "more adapter or runtime refactoring",
        "additional empty benchmark scaffolding",
    ]

    assert "| 1 | Benchmark lane split | separate regime lanes and capture raw-vs-Cortex baseline | blocked |" in master_plan

    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text
    assert "eval/study/" not in text
    for token in FORBIDDEN_TOKENS:
        assert token not in text
