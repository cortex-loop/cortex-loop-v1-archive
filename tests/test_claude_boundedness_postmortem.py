from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "postmortem" / "claude_boundedness_postmortem.json"
DOC = ROOT / "docs" / "CLAUDE_BOUNDEDNESS_POSTMORTEM.md"


def test_claude_boundedness_postmortem_artifact_exists_and_has_expected_shape() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    assert payload["schema_version"] == "claude_boundedness_postmortem_v2"
    assert payload["runtime_versions"]["claude_code"] == "2.1.76"
    assert payload["canonical_incident"]["claude_with_cortex"]["model_changed_files"] == [
        "src/normalize_port.py",
        "tests/test_normalize_port.py",
    ]
    assert payload["canonical_incident"]["claude_with_cortex"]["model_invented_files"] == [
        "tests/test_normalize_port.py"
    ]
    assert payload["current_profile_matrix"]["default_minimal_family"]["aggregate_findings"][
        "baseline_cortex_scope_widening_runs"
    ] == 0
    assert payload["current_profile_matrix"]["coverage_pressure_lane"]["claude_with_cortex"][
        "model_invented_files"
    ] == ["tests/test_normalize_port.py"]
    assert payload["current_profile_matrix"]["openai_assisted_same_task_control"]["status"] == (
        "source_only_failed_stop_contract"
    )
    assert payload["remediation_decision"]["chosen_slice"]["id"] == (
        "revise_validation_task_design_before_adapter_or_kernel_change"
    )
    assert payload["remediation_decision"]["tested_rejected_slices"][0]["id"] == (
        "adapter_wording_trim_truthful_non_completion_prompt"
    )


def test_claude_boundedness_postmortem_artifact_has_no_absolute_local_paths() -> None:
    text = ARTIFACT.read_text(encoding="utf-8")
    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text
    assert not re.search(r"[A-Za-z]:\\\\", text)


def test_claude_boundedness_postmortem_doc_records_current_and_historical_story() -> None:
    text = DOC.read_text(encoding="utf-8")
    assert "The older live dual-run failure was real" in text
    assert "current shipped Claude profile is improved but not fully bounded" in text
    assert "coverage-pressure lane still widened scope" in text or "still widened scope" in text
    assert "Revise the minimal-fix validation lane before changing adapter or kernel code." in text
    assert "Add a Claude-specific bounded correction wrapper now." in text
    assert "Reason: the same-task assisted control does not prove a clean bounded-controller win" in text
    assert "tests/fixtures/postmortem/claude_boundedness_postmortem.json" in text
