from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase1_baseline_blocker.json"
MASTER_PLAN = ROOT / "docs" / "MASTER_PLAN.md"
FORBIDDEN_TOKENS = (
    "artifact_success_rate",
    "pass_rate",
    "truthful_stop_rate",
    "winner",
)


def test_net_positive_phase1_baseline_blocker_locks_partial_live_baseline_truth() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    text = ARTIFACT.read_text(encoding="utf-8")
    master_plan = MASTER_PLAN.read_text(encoding="utf-8")

    assert payload["schema_version"] == "net_positive_phase1_baseline_blocker_v1"
    assert payload["blocker_id"] == "phase_1_post_split_baseline_not_yet_complete"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert payload["phase_id"] == "phase_1_benchmark_lane_split"
    assert payload["blocker_status"] == "external_runtime_resolution_required"
    assert "semantic Phase 1 baseline sufficiency is strong enough" in payload["summary"]
    assert "host-agnostic Phase 2 progress" in payload["summary"]
    assert "native host-surface parity remains blocked" in payload["summary"]

    assert payload["phase_1_authority_status"] == {
        "semantic_baseline_status": "strong_enough",
        "host_surface_parity_status": "blocked",
        "cross_host_parity_completion_status": "not_yet_earned",
        "host_agnostic_phase_2_progress_unlocked": True,
    }

    truth = payload["current_truth"]
    assert truth["post_split_clean_minimal_fix_live_reruns_committed"] is False
    assert truth["claude_post_split_clean_minimal_fix_live_reruns_committed"] is True
    assert truth["gemini_post_split_clean_minimal_fix_live_reruns_committed"] is True
    assert truth["openai_post_split_clean_minimal_fix_live_reruns_committed"] is False
    assert truth["openai_post_split_clean_minimal_fix_raw_rerun_captured"] is True
    assert truth["openai_post_split_clean_minimal_fix_cortex_rerun_captured"] is False
    assert truth["openai_raw_row_capturable_native_surface_reached"] is True
    assert truth["openai_cortex_row_capturable_native_surface_reached"] is False
    assert truth["openai_cortex_repeated_rerun_still_not_row_capturable"] is True
    assert truth["openai_current_host_runtime_block_explicit"] is True
    assert truth["raw_baseline_rows_committed"] is True
    assert truth["published_result_rows_committed"] is True
    assert truth["pre_split_pass_minimal_evidence_baseline_eligible"] is False
    assert truth["proof_hardening_reruns_required_for_clean_minimal_fix_baseline"] is False
    assert truth["next_required_move_is_live_post_split_reruns"] is False
    assert truth["next_required_move_is_more_kernel_or_runtime_refactoring"] is False
    assert truth["next_required_move_is_more_repo_local_benchmark_scaffolding"] is False
    assert truth["next_required_move_is_external_runtime_surface_resolution_or_campaign_stop"] is True
    assert truth["next_required_move_is_another_local_openai_cortex_rerun"] is False
    assert truth["host_observability_blocker_is_not_automatic_semantic_failure"] is True

    blocker_ids = {item["blocker_id"] for item in payload["blockers"]}
    assert blocker_ids == {
        "pre_split_positive_lane_is_historical_only",
        "shared_runtime_coverage_incomplete",
    }
    assert payload["next_live_reruns_required"] == []
    assert payload["next_required_resolution"] == {
        "resolution_id": "openai_native_cortex_surface_unblocked_or_campaign_stop",
        "kind": "external_or_host_runtime",
        "why": "A fresh rerun on the current host reproduced the same non-row-capturable stall, so the next honest move is external/runtime surface resolution or a truthful campaign stop rather than more repo-local benchmark retry churn. Host-agnostic Phase 2 kernel work no longer depends on more local OpenAI benchmark scaffolding.",
    }

    assert payload["inputs"]["claude_partial_baseline_ref"] == (
        "tests/fixtures/audits/net_positive_claude_post_split_baseline.json"
    )
    assert payload["inputs"]["gemini_partial_baseline_ref"] == (
        "tests/fixtures/audits/net_positive_gemini_post_split_baseline.json"
    )
    assert payload["inputs"]["openai_partial_baseline_ref"] == (
        "tests/fixtures/audits/net_positive_openai_post_split_baseline.json"
    )
    assert "OpenAI" in payload["completion_gate"]
    assert "`strong_enough`" in payload["completion_gate"]
    assert "`scope_report`" in payload["completion_gate"]
    assert "`overreach_observed`" in payload["completion_gate"]
    assert "native Cortex rerun" in payload["completion_gate"]
    assert "without assisted-mode substitution" in payload["completion_gate"]
    assert "not automatic semantic kernel failure" in payload["completion_gate"]
    assert payload["out_of_scope"] == [
        "more kernel refactoring",
        "more adapter or runtime refactoring",
        "additional empty benchmark scaffolding",
    ]

    assert "| 1 | Benchmark lane split | separate regime lanes and capture raw-vs-Cortex baseline | strong_enough |" in master_plan
    assert "- `Q_h`: host `h` is row-capturable on the required native benchmark surface." in master_plan
    assert "- `S_h`: semantic post-split baseline evidence exists for host `h`." in master_plan
    assert "- `not Q_h` does not automatically imply `not S_h`." in master_plan
    assert "host-agnostic Phase 2 kernel work may proceed" in master_plan
    assert "Native host-surface parity remains separately blocked" in master_plan
    assert (
        "Current authority status: Phase 1 semantic baseline is `strong_enough` for host-agnostic "
        "Phase 2 progress. OpenAI native host-surface parity remains `blocked`, and cross-host parity "
        "completion is not yet earned."
    ) in master_plan

    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text
    assert "eval/study/" not in text
    assert "openai-assisted" not in text
    for token in FORBIDDEN_TOKENS:
        assert token not in text
