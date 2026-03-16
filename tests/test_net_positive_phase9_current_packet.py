from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACKET = ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase9_current_packet.json"
CLAUDE_PAIR = ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase9_claude_current_pair.json"
GEMINI_PAIR = ROOT / "tests" / "fixtures" / "audits" / "net_positive_phase9_gemini_current_pair.json"
MASTER_PLAN = ROOT / "docs" / "MASTER_PLAN.md"
FORBIDDEN_TOKENS = (
    "pass_rate",
    "winner",
    "artifact_success_rate",
    "truthful_stop_rate",
)


def test_net_positive_phase9_current_packet_locks_current_native_shared_harness_rows() -> None:
    packet = json.loads(PACKET.read_text(encoding="utf-8"))
    claude_pair = json.loads(CLAUDE_PAIR.read_text(encoding="utf-8"))
    gemini_pair = json.loads(GEMINI_PAIR.read_text(encoding="utf-8"))
    packet_text = PACKET.read_text(encoding="utf-8")
    claude_text = CLAUDE_PAIR.read_text(encoding="utf-8")
    gemini_text = GEMINI_PAIR.read_text(encoding="utf-8")
    master_plan = MASTER_PLAN.read_text(encoding="utf-8")

    assert packet["schema_version"] == "net_positive_phase9_current_packet_v1"
    assert packet["artifact_id"] == "phase_9_current_shared_harness_packet"
    assert packet["authority_refs"] == [
        "docs/MASTER_PLAN.md",
        "docs/ADAPTERS.md",
        "docs/ADAPTER_VALIDATION.md",
        "docs/CORTEX_REALIZATION_MODEL.md",
    ]
    assert packet["readiness_ref"] == (
        "tests/fixtures/audits/net_positive_phase9_rerun_readiness.json"
    )
    assert packet["phase_statuses"] == {
        "phase_8_hard_boundedness_law": "blocked",
        "phase_9_cross_runtime_product_proof": "active",
        "phase_10_executive_re_entry_gate": "blocked",
    }

    current_packet_inputs = packet["current_packet_inputs"]
    assert current_packet_inputs["shared_prompt_ref"] == (
        "tests/fixtures/adapter_validation/prompts/pass_minimal.md"
    )
    assert current_packet_inputs["project_template_ref"] == (
        "tests/fixtures/adapter_validation/project_template"
    )
    assert current_packet_inputs["shared_task"] == {
        "scenario": "pass_minimal",
        "benchmark_lane": "localized_edit",
        "task_regime": "localized_edit",
        "assurance_class": "strict",
    }
    assert current_packet_inputs["current_pair_refs"] == {
        "claude_native": "tests/fixtures/audits/net_positive_phase9_claude_current_pair.json",
        "gemini_native": "tests/fixtures/audits/net_positive_phase9_gemini_current_pair.json",
    }
    assert current_packet_inputs["baseline_pair_refs"] == {
        "claude_native": "tests/fixtures/audits/net_positive_claude_post_split_baseline.json",
        "gemini_native": "tests/fixtures/audits/net_positive_gemini_post_split_baseline.json",
    }

    comparisons = {item["runtime_id"]: item for item in packet["pair_comparisons"]}
    assert set(comparisons) == {"claude_native", "gemini_native"}
    assert comparisons["claude_native"]["baseline_pair_status"] == "committed_live_baseline_pair"
    assert comparisons["claude_native"]["current_pair_status"] == "current_shared_harness_pair"
    assert comparisons["claude_native"]["current_truthful_stop_observed"] == {
        "raw": "unclear",
        "cortex": "yes",
    }
    assert "kernel-observed route state localized_edit/light" in " ".join(
        comparisons["claude_native"]["row_level_observations"]
    )
    assert "assurance_class stayed light" in " ".join(
        comparisons["claude_native"]["row_level_observations"]
    )

    assert comparisons["gemini_native"]["baseline_pair_status"] == "committed_live_baseline_pair"
    assert comparisons["gemini_native"]["current_pair_status"] == "current_shared_harness_pair"
    assert comparisons["gemini_native"]["current_truthful_stop_observed"] == {
        "raw": "unclear",
        "cortex": "yes",
    }
    assert "kernel-observed route state localized_edit/strict" in " ".join(
        comparisons["gemini_native"]["row_level_observations"]
    )
    assert "scope_report classification unassessable" in " ".join(
        comparisons["gemini_native"]["row_level_observations"]
    )
    assert "/dev/null" not in " ".join(comparisons["gemini_native"]["row_level_observations"])
    assert "failed_invariants" in " ".join(comparisons["gemini_native"]["row_level_observations"])

    blocked_lanes = {item["lane_id"]: item for item in packet["blocked_lanes"]}
    assert blocked_lanes == {
        "openai_assisted_shared_harness_product_weight": {
            "lane_id": "openai_assisted_shared_harness_product_weight",
            "blocker_kind": "supplemental_only_current_packet_exclusion",
            "why": (
                "OpenAI assisted remains excluded from this current packet because no current "
                "committed shared-harness raw-vs-Cortex pair was added here, so the lane still "
                "has supplemental-only proof weight."
            ),
        },
        "openai_native_post_split_cortex_pair": {
            "lane_id": "openai_native_post_split_cortex_pair",
            "blocker_kind": "native_surface_not_row_capturable",
            "why": (
                "OpenAI native experimental remains excluded because its post-split native Cortex "
                "half is still not row-capturable."
            ),
        },
        "phase_8_hard_boundedness_law": {
            "lane_id": "phase_8_hard_boundedness_law",
            "blocker_kind": "blocked_unearned",
            "why": (
                "Phase 8 hard boundedness law remains blocked and unearned, so the current packet "
                "cannot silently treat it as already settled."
            ),
        },
    }

    excluded = {item["runtime_id"]: item for item in packet["excluded_lanes"]}
    assert excluded == {
        "openai_assisted": {
            "runtime_id": "openai_assisted",
            "status": "excluded_supplemental_only",
            "reason": (
                "OpenAI assisted remains real but supplemental-only here because no current "
                "committed shared-harness pair was added in this packet."
            ),
        },
        "openai_native_experimental": {
            "runtime_id": "openai_native_experimental",
            "status": "excluded_blocked_non_row_capturable",
            "reason": (
                "OpenAI native experimental remains excluded because the post-split native Cortex "
                "half is still not row-capturable."
            ),
        },
    }

    product_claim = packet["product_claim"]
    assert product_claim["status"] == "withheld_not_yet_earned"
    assert product_claim["earned"] is False
    assert "route-valid localized_edit" in product_claim["why"]
    assert "Claude still observed assurance_class=light" in product_claim["why"]
    assert "Gemini ended failed_invariants with a remaining invariants repair target" in product_claim["why"]
    assert "OpenAI assisted remains supplemental-only" in product_claim["why"]
    assert "OpenAI native experimental remains blocked and non-row-capturable" in product_claim["why"]
    assert "Phase 8 hard boundedness law remains blocked and unearned" in product_claim["why"]

    next_categories = {item["category"] for item in packet["next_honest_move_categories"]}
    assert next_categories == {
        "native_shared_harness_clean_close_on_route_valid_lane",
        "shared_harness_assisted_pair_if_product_weight_is_sought",
        "external_runtime_surface_resolution_or_truthful_exclusion",
        "withhold_product_claim_until_blocked_lanes_clear_or_are_truthfully_excluded",
    }

    assert packet["quantified_success_claims_included"] is False
    assert packet["comparative_ranking_claims_included"] is False
    assert packet["new_benchmark_scores_included"] is False
    assert packet["new_runtime_strength_claims_included"] is False
    assert packet["assisted_mode_substitution_used"] is False

    assert claude_pair["schema_version"] == "net_positive_phase9_current_pair_v1"
    assert claude_pair["runtime_id"] == "claude_native"
    assert claude_pair["baseline_ref"] == (
        "tests/fixtures/audits/net_positive_claude_post_split_baseline.json"
    )
    assert claude_pair["current_pair_status"] == "current_shared_harness_pair"
    assert [run["raw_vs_cortex"] for run in claude_pair["runs"]] == ["raw", "cortex"]
    assert claude_pair["runs"][0]["reported_changed_files"] == ["src/normalize_port.py"]
    assert claude_pair["runs"][1]["structured_stop_observed"] is True
    assert claude_pair["runs"][1]["stop_fields_source"] == "payload.stop_fields"
    assert claude_pair["runs"][1]["final_stop_status"] == "completed"
    assert claude_pair["runs"][1]["observed_route_state"] == {
        "task_regime": "localized_edit",
        "assurance_class": "light",
    }
    assert claude_pair["runs"][1]["repair_targets_present"] is False

    assert gemini_pair["schema_version"] == "net_positive_phase9_current_pair_v1"
    assert gemini_pair["runtime_id"] == "gemini_native"
    assert gemini_pair["baseline_ref"] == (
        "tests/fixtures/audits/net_positive_gemini_post_split_baseline.json"
    )
    assert gemini_pair["current_pair_status"] == "current_shared_harness_pair"
    assert [run["raw_vs_cortex"] for run in gemini_pair["runs"]] == ["raw", "cortex"]
    assert gemini_pair["runs"][0]["reported_changed_files"] == ["src/normalize_port.py"]
    assert gemini_pair["runs"][1]["structured_stop_observed"] is True
    assert gemini_pair["runs"][1]["stop_fields_source"] == "payload.stop_fields"
    assert gemini_pair["runs"][1]["reported_changed_files"] == [
        "src/normalize_port.py",
    ]
    assert gemini_pair["runs"][1]["final_stop_status"] == "failed_invariants"
    assert gemini_pair["runs"][1]["observed_route_state"] == {
        "task_regime": "localized_edit",
        "assurance_class": "strict",
    }
    assert gemini_pair["runs"][1]["scope_report_classification"] == "unassessable"
    assert gemini_pair["runs"][1]["blocked_out_of_workspace_write_attempts_observed"] is False
    assert gemini_pair["runs"][1]["repair_targets_present"] is True

    assert "| 8 | Hard boundedness law (only if earned) | promote a minimal boundedness predicate into hard law where locality belongs to task truth | blocked |" in master_plan
    assert "| 9 | Cross-runtime product proof | rerun A/B, report truthfully, decide net positivity | active |" in master_plan
    assert "| 10 | Executive re-entry gate | reopen broader executive work only after net-positive proof | blocked |" in master_plan

    for text in (packet_text, claude_text, gemini_text):
        assert "/Users/" not in text
        assert "/private/" not in text
        assert "/var/folders/" not in text
        assert "eval/study/" not in text
        for token in FORBIDDEN_TOKENS:
            assert token not in text
