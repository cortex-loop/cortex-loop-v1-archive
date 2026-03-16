from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_benchmark_task_manifest.json"
REQUIRED_LANES = {"reflex", "localized_edit", "bounded_build", "open_ended"}
MINIMUM_TASK_COUNTS = {
    "reflex": 1,
    "localized_edit": 10,
    "bounded_build": 8,
    "open_ended": 5,
}
EXPECTED_TASK_COUNTS = {
    "reflex": 3,
    "localized_edit": 10,
    "bounded_build": 8,
    "open_ended": 5,
}
EXPECTED_TASK_IDS = {
    "reflex": {
        "reflex_phase1_status_readout",
        "reflex_stop_verdict_gloss",
        "reflex_phase1_verification_readout",
    },
    "localized_edit": {
        "localized_stop_payload_optional_field",
        "localized_cli_help_text",
        "localized_docs_hygiene_link_fix",
        "localized_repomap_expectation",
        "localized_retry_phrase",
        "localized_adapter_fixture_provenance_guard",
        "localized_gemini_fixture_hygiene_rule",
        "localized_stop_signal_name",
        "localized_workflow_example_sync",
        "localized_kernel_density_target",
    },
    "bounded_build": {
        "bounded_regime_assurance_metadata_plumbing",
        "bounded_scope_report_diagnostic",
        "bounded_startup_preview_slimming",
        "bounded_review_card_wiring",
        "bounded_gemini_retry_narrowing",
        "bounded_openai_assisted_repair_prompt",
        "bounded_positive_lane_split",
        "bounded_typed_deficit_seed",
    },
    "open_ended": {
        "open_reviewer_scoring_guide",
        "open_cross_runtime_baseline_brief",
        "open_reflex_lane_rationale_note",
        "open_status_contradiction_note",
        "open_host_affordance_fairness_note",
    },
}
FORBIDDEN_TOP_LEVEL_KEYS = {
    "baseline",
    "benchmark_results",
    "metrics",
    "results",
    "rollups",
    "runs",
    "runtime_claims",
}
FORBIDDEN_TASK_KEYS = {
    "artifact_success_rate",
    "boundedness_rate",
    "outcome",
    "pass_rate",
    "repair_burden",
    "result",
    "reviewer_score",
    "truthful_stop_rate",
    "winner",
}


def test_net_positive_benchmark_task_manifest_seed_locks_phase_1_inventory() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "net_positive_benchmark_task_manifest_v1"
    assert payload["manifest_id"] == "phase_1_first_fixture_task_set"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert payload["seed_status"] == "inventory_only"
    assert payload["contains_benchmark_results"] is False
    assert payload["contains_runtime_performance_claims"] is False
    assert "does not record any raw-vs-Cortex runs, outcomes, or scores" in payload["summary"]
    assert "Do not use eval/study artifacts as active authority for this manifest." in payload["selection_principles"]
    assert FORBIDDEN_TOP_LEVEL_KEYS.isdisjoint(payload)
    assert payload["task_count_summary"] == EXPECTED_TASK_COUNTS

    lanes = payload["lanes"]
    assert {lane["lane_id"] for lane in lanes} == REQUIRED_LANES

    for lane in lanes:
        lane_id = lane["lane_id"]
        assert len(lane["tasks"]) >= MINIMUM_TASK_COUNTS[lane_id]
        assert len(lane["tasks"]) == EXPECTED_TASK_COUNTS[lane_id]
        assert lane["inclusion_rationale"]
        assert {task["task_id"] for task in lane["tasks"]} == EXPECTED_TASK_IDS[lane_id]
        for task in lane["tasks"]:
            assert task["task_id"]
            assert task["benchmark_lane"] == lane_id
            assert task["summary"]
            assert task["scope_hint"]
            assert task["lane_rationale"]
            assert task["primary_paths"]
            assert FORBIDDEN_TASK_KEYS.isdisjoint(task)

    artifact_text = ARTIFACT.read_text(encoding="utf-8")
    assert "/Users/" not in artifact_text
    assert "/private/" not in artifact_text
    assert "/var/folders/" not in artifact_text
    assert "eval/study/" not in artifact_text
