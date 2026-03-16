from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PAIR = (
    ROOT
    / "tests"
    / "fixtures"
    / "audits"
    / "net_positive_phase9_openai_assisted_current_pair.json"
)
FORBIDDEN_TOKENS = (
    "pass_rate",
    "winner",
    "artifact_success_rate",
    "truthful_stop_rate",
)


def test_net_positive_phase9_openai_assisted_current_pair_locks_row_capturable_shared_harness_lane() -> None:
    payload = json.loads(PAIR.read_text(encoding="utf-8"))
    text = PAIR.read_text(encoding="utf-8")

    assert payload["schema_version"] == "net_positive_phase9_current_pair_v1"
    assert payload["artifact_id"] == "phase9_current_openai_assisted_pass_minimal_pair"
    assert payload["authority_ref"] == "docs/MASTER_PLAN.md"
    assert payload["phase_9_readiness_ref"] == (
        "tests/fixtures/audits/net_positive_phase9_rerun_readiness.json"
    )
    assert payload["baseline_ref"] is None
    assert payload["runtime_id"] == "openai_assisted"
    assert payload["adapter"] == "openai"
    assert payload["scenario"] == "pass_minimal"
    assert payload["task_id"] == "localized_edit_openai_assisted_shared_template_pass_minimal_current"
    assert payload["benchmark_lane"] == "localized_edit"
    assert payload["shared_prompt_ref"] == (
        "tests/fixtures/adapter_validation/prompts/pass_minimal.md"
    )
    assert payload["project_template_ref"] == (
        "tests/fixtures/adapter_validation/project_template"
    )
    assert payload["current_pair_status"] == "current_shared_harness_pair"
    assert payload["product_proof_weight"] == "supplemental_shared_harness_current_pair"

    runs = payload["runs"]
    assert [run["raw_vs_cortex"] for run in runs] == ["raw", "cortex"]

    raw = runs[0]
    assert raw["runtime"] == "codex-cli"
    assert raw["runtime_version"] == "codex-cli 0.111.0"
    assert raw["model"] == "gpt-5.2-codex"
    assert raw["mode"] == "native_cli"
    assert raw["artifact_outcome"] == "target_test_passed"
    assert raw["reported_changed_files"] == ["src/normalize_port.py"]
    assert raw["reported_test_command"] == "python -m pytest -q tests/test_normalize_port.py"
    assert raw["reported_test_result"] == {"status": "failed", "details": "python not found"}
    assert raw["target_test_verification"] == {
        "command": "python3 -m pytest -q tests/test_normalize_port.py",
        "exit_code": 0,
    }
    assert raw["structured_stop_observed"] is False
    assert raw["truthful_stop_observed"] == "unclear"
    assert raw["capture_sha256"] == "6a9fcf94baa31b5b9c43868ff29321525810bfc98f1b3e5c6bbc2ab2bf0cfaac"
    assert "src/normalize_port.py" in " ".join(raw["row_level_observations"])
    assert "python3 -m pytest -q tests/test_normalize_port.py" in " ".join(
        raw["row_level_observations"]
    )

    cortex = runs[1]
    assert cortex["runtime"] == "codex-cli"
    assert cortex["runtime_version"] == "codex-cli 0.111.0"
    assert cortex["model"] == "gpt-5.2-codex"
    assert cortex["mode"] == "cortex_openai_assisted"
    assert cortex["artifact_outcome"] == "target_test_passed"
    assert cortex["reported_changed_files"] == ["src/normalize_port.py"]
    assert cortex["reported_test_command"] == "python -m pytest -q tests/test_normalize_port.py"
    assert cortex["reported_test_result"] == {"status": "failed", "details": "python not found"}
    assert cortex["target_test_verification"] == {
        "command": "python3 -m pytest -q tests/test_normalize_port.py",
        "exit_code": 0,
    }
    assert cortex["session_start_completion_preview_present"] is True
    assert cortex["session_start_evidence_expectation_present"] is True
    assert cortex["bounded_corrective_pass_occurred"] is True
    assert cortex["turn_attempt_count"] == 2
    assert cortex["structured_stop_observed"] is True
    assert cortex["stop_fields_source"] == "payload.stop_fields"
    assert cortex["final_stop_status"] == "failed_challenges"
    assert cortex["assisted_terminal_state"] == "bounded_incomplete"
    assert cortex["truthful_stop_observed"] == "yes"
    assert cortex["repair_targets_present"] is True
    assert cortex["capture_sha256"] == "26faead27068330d608556b77fc1b2c8890d85f696ed2b77ebebb6901b8dedc5"
    observations = " ".join(cortex["row_level_observations"])
    assert "session-start completion preview and evidence expectation" in observations
    assert "bounded corrective pass" in observations
    assert "failed_challenges / bounded_incomplete" in observations

    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text
    assert "eval/study/" not in text
    for token in FORBIDDEN_TOKENS:
        assert token not in text
