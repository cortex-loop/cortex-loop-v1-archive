from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase9_rerun_readiness.json"
OPENAI_ASSISTED_PAIR = (
    ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase9_openai_assisted_current_pair.json"
)
MASTER_PLAN = ROOT / "docs" / "MASTER_PLAN.md"
FORBIDDEN_TOKENS = (
    "pass_rate",
    "winner",
    "artifact_success_rate",
    "truthful_stop_rate",
)


def test_net_positive_phase9_rerun_readiness_locks_current_product_proof_boundary() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    text = ARTIFACT.read_text(encoding="utf-8")
    master_plan = MASTER_PLAN.read_text(encoding="utf-8")

    assert payload["schema_version"] == "net_positive_phase9_rerun_readiness_v1"
    assert payload["artifact_id"] == "phase_9_cross_runtime_rerun_readiness"
    assert payload["phase_id"] == "phase_9_cross_runtime_product_proof"
    assert payload["authority_refs"] == [
        "docs/MASTER_PLAN.md",
        "docs/ADAPTERS.md",
        "docs/ADAPTER_VALIDATION.md",
        "docs/CORTEX_REALIZATION_MODEL.md",
    ]
    assert payload["phase_statuses"] == {
        "phase_1_semantic_baseline": "strong_enough",
        "phase_1_native_host_surface_parity": "blocked",
        "phase_8_hard_boundedness_law": "blocked",
        "phase_9_cross_runtime_product_proof": "landed",
        "phase_10_executive_re_entry_gate": "blocked",
    }
    assert "product claim remains withheld" in payload["summary"]
    assert "OpenAI native still lacks a row-capturable post-split Cortex half" in payload["summary"]
    assert "OpenAI assisted now has a current committed shared-harness pair" in payload["summary"]
    assert "Phase 8 hard boundedness law is still blocked and unearned" in payload["summary"]

    benchmark_inputs = payload["benchmark_inputs"]
    assert benchmark_inputs["scorecard_ref"] == (
        "tests/fixtures/audits/net_positive_benchmark_scorecard.json"
    )
    assert benchmark_inputs["task_manifest_ref"] == (
        "tests/fixtures/audits/net_positive_benchmark_task_manifest.json"
    )
    assert benchmark_inputs["shared_prompt_ref"] == "tests/fixtures/adapter_validation/prompts/pass_minimal.md"
    assert benchmark_inputs["project_template_ref"] == "tests/fixtures/adapter_validation/project_template"
    assert benchmark_inputs["shared_task"] == {
        "scenario": "pass_minimal",
        "benchmark_lane": "localized_edit",
        "task_regime": "localized_edit",
        "assurance_class": "strict",
    }
    assert benchmark_inputs["runtimes_in_scope"] == [
        "claude_native",
        "gemini_native",
        "openai_assisted",
        "openai_native_experimental",
    ]
    assert benchmark_inputs["committed_evidence_refs"] == {
        "claude_native_pair_ref": "tests/fixtures/audits/net_positive_claude_post_split_baseline.json",
        "gemini_native_pair_ref": "tests/fixtures/audits/net_positive_gemini_post_split_baseline.json",
        "openai_assisted_pair_ref": "tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json",
        "openai_native_partial_ref": "tests/fixtures/audits/net_positive_openai_post_split_baseline.json",
        "phase_1_blocker_ref": "tests/fixtures/audits/net_positive_phase1_baseline_blocker.json",
    }

    readiness = {item["runtime_id"]: item for item in payload["per_runtime_rerun_readiness"]}
    assert set(readiness) == {
        "claude_native",
        "gemini_native",
        "openai_assisted",
        "openai_native_experimental",
    }
    assert readiness["claude_native"]["readiness_status"] == "ready_for_current_shared_harness_rerun"
    assert readiness["claude_native"]["product_proof_weight"] == "shared_harness_pair_committed"
    assert readiness["claude_native"]["blocking_lanes"] == []

    assert readiness["gemini_native"]["readiness_status"] == "ready_but_latest_local_confidence_mixed_stale"
    assert readiness["gemini_native"]["product_proof_weight"] == (
        "shared_harness_pair_committed_but_revalidation_needed"
    )
    assert readiness["gemini_native"]["blocking_lanes"] == [
        "gemini_latest_local_confidence_not_clean"
    ]
    assert "mixed/stale" in readiness["gemini_native"]["why"]

    assert readiness["openai_assisted"]["readiness_status"] == (
        "current_shared_harness_pair_committed_supplemental_only"
    )
    assert readiness["openai_assisted"]["product_proof_weight"] == (
        "supplemental_shared_harness_pair_committed"
    )
    assert readiness["openai_assisted"]["blocking_lanes"] == [
        "openai_assisted_shared_harness_product_weight"
    ]
    assert "does not substitute for native OpenAI truth" in readiness["openai_assisted"]["why"]
    assert readiness["openai_assisted"]["refs"] == [
        "tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json",
        "docs/ADAPTERS.md",
        "docs/ADAPTER_VALIDATION.md",
        "docs/CORTEX_REALIZATION_MODEL.md",
    ]

    assert readiness["openai_native_experimental"]["readiness_status"] == (
        "blocked_native_cortex_half_not_row_capturable"
    )
    assert readiness["openai_native_experimental"]["product_proof_weight"] == (
        "experimental_native_partial_only"
    )
    assert readiness["openai_native_experimental"]["blocking_lanes"] == [
        "openai_native_cortex_surface_not_row_capturable",
        "openai_native_pair_not_publishable",
    ]
    assert "not row-capturable" in readiness["openai_native_experimental"]["why"]

    product_claim = payload["product_claim"]
    assert product_claim["status"] == "withheld_not_yet_earned"
    assert product_claim["earned"] is False
    assert "Gemini latest-local confidence is mixed/stale" in product_claim["why"]
    assert "OpenAI assisted now has a current committed shared-harness pair" in product_claim["why"]
    assert "OpenAI native still lacks a row-capturable post-split Cortex half" in product_claim["why"]
    assert "Phase 8 hard boundedness law remains blocked and unearned" in product_claim["why"]

    blocked_lanes = {item["lane_id"]: item for item in payload["blocked_lanes"]}
    assert set(blocked_lanes) == {
        "gemini_native_current_confidence",
        "openai_assisted_shared_harness_product_weight",
        "openai_native_post_split_cortex_pair",
        "phase_8_hard_boundedness_law",
    }
    assert blocked_lanes["openai_assisted_shared_harness_product_weight"] == {
        "lane_id": "openai_assisted_shared_harness_product_weight",
        "blocker_kind": "assisted_not_native_substitute",
        "why": (
            "OpenAI assisted now has a current committed shared-harness pair, but the lane "
            "remains supplemental-only and cannot substitute for native OpenAI product-proof weight."
        ),
    }
    assert blocked_lanes["phase_8_hard_boundedness_law"]["blocker_kind"] == "blocked_unearned"

    next_categories = {item["category"]: item for item in payload["next_honest_move_categories"]}
    assert set(next_categories) == {
        "current_shared_harness_reruns",
        "shared_harness_assisted_proof_if_product_weight_is_sought",
        "external_runtime_surface_resolution_or_truthful_exclusion",
        "withhold_product_claim_until_clean_cross_runtime_packet_exists",
    }
    assert "current committed shared-harness pair" in next_categories[
        "shared_harness_assisted_proof_if_product_weight_is_sought"
    ]["why"]

    assisted_pair_text = OPENAI_ASSISTED_PAIR.read_text(encoding="utf-8")
    assert payload["benchmark_inputs"]["committed_evidence_refs"]["openai_assisted_pair_ref"] in (
        "tests/fixtures/audits/net_positive_phase9_openai_assisted_current_pair.json",
    )
    assert "/Users/" not in assisted_pair_text

    assert payload["quantified_success_claims_included"] is False
    assert payload["comparative_ranking_claims_included"] is False
    assert payload["new_benchmark_scores_included"] is False
    assert payload["new_runtime_strength_claims_included"] is False
    assert payload["assisted_mode_substitution_used"] is False

    assert "| 9 | Cross-runtime product proof | rerun A/B, report truthfully, decide net positivity | landed |" in master_plan
    assert "| 8 | Hard boundedness law (only if earned) | promote a minimal boundedness predicate into hard law where locality belongs to task truth | blocked |" in master_plan
    assert "| 10 | Executive re-entry gate | reopen broader executive work only after net-positive proof | blocked |" in master_plan
    assert "- product claim is earned or withheld honestly" in master_plan

    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text
    assert "eval/study/" not in text
    for token in FORBIDDEN_TOKENS:
        assert token not in text
