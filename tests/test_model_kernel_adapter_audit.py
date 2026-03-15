from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "MODEL_KERNEL_ADAPTER_AUDIT.md"
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "model_kernel_adapter_audit.json"


def test_model_kernel_adapter_audit_artifact_exists_and_has_expected_shape() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "model_kernel_adapter_audit_v1"
    assert set(payload["runtime_versions"]) == {
        "claude_native",
        "gemini_native",
        "openai_native",
        "openai_assisted",
    }
    assert {item["lane_id"] for item in payload["lane_definitions"]} == {
        "claude_native",
        "gemini_native",
        "openai_native",
        "openai_assisted",
    }
    assert payload["final_recommended_program"]["decision"] == "validation-contract program earned"
    assert payload["final_allocation"]["validation_contract"]["classification"] == "primary current cause"
    assert any(
        item["pattern_id"] == "shared_positive_lane_is_already_proof_pressure"
        for item in payload["cross_runtime_pattern_table"]
    )
    allowed_tags = {"observed", "live", "inferred", "rejected"}
    for lane in payload["interaction_matrix"]:
        for key, value in lane.items():
            if key == "lane_id":
                continue
            assert value["tag"] in allowed_tags


def test_model_kernel_adapter_audit_doc_and_artifact_agree_on_verdict() -> None:
    text = DOC.read_text(encoding="utf-8")

    assert "validation-contract program earned" in text
    assert "split the current shared positive lane into:" in text
    assert "a true minimal-fix lane" in text
    assert "a separate proof-hardening lane" in text
    assert "The current shared positive lane is already a proof-pressure lane" in text
    assert "OpenAI assisted does not currently prove a new kernel corrective pass" in text


def test_model_kernel_adapter_audit_has_no_absolute_local_paths() -> None:
    text = DOC.read_text(encoding="utf-8")
    artifact_text = ARTIFACT.read_text(encoding="utf-8")

    for content in (text, artifact_text):
        assert "/Users/" not in content
        assert "/private/" not in content
        assert "/var/folders/" not in content
