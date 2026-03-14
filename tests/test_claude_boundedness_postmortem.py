from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "tests" / "fixtures" / "postmortem" / "claude_boundedness_postmortem.json"
DOC = ROOT / "docs" / "CLAUDE_BOUNDEDNESS_POSTMORTEM.md"


def test_claude_boundedness_postmortem_artifact_exists_and_has_expected_shape() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    assert payload["schema_version"] == "claude_boundedness_postmortem_v1"
    assert payload["runtime_versions"]["claude_code"] == "2.1.76"
    assert payload["canonical_incident"]["claude_with_cortex"]["modified_files"] == [
        "src/normalize_port.py",
        "tests/test_normalize_port.py",
    ]
    assert payload["current_bounded_matrix"]["aggregate_findings"]["baseline_cortex_scope_widening_runs"] == 0
    assert payload["openai_assisted_control"]["status"] == "inconclusive_live_control"
    assert payload["chosen_remediation"]["id"] == (
        "preserve_current_claude_startup_trim_and_do_not_add_new_claude_control_layer"
    )


def test_claude_boundedness_postmortem_artifact_has_no_absolute_local_paths() -> None:
    text = ARTIFACT.read_text(encoding="utf-8")
    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text
    assert not re.search(r"[A-Za-z]:\\\\", text)


def test_claude_boundedness_postmortem_doc_records_current_and_historical_story() -> None:
    text = DOC.read_text(encoding="utf-8")
    assert "The older failure was real." in text
    assert "no longer reproduces that patch-widening failure" in text
    assert "The remaining current issue is stop-evidence loopiness" in text
    assert "Add a Claude-specific bounded correction wrapper now." in text
    assert "tests/fixtures/postmortem/claude_boundedness_postmortem.json" in text
