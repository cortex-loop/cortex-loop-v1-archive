from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "dossiers" / "CORTEX_STATE_ANALYSIS.md"
ARTIFACT = ROOT / "tests" / "fixtures" / "audits" / "cortex_state_analysis.json"
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _resolve_link(path: Path, target: str) -> Path | None:
    token = target.split("#", 1)[0].strip()
    if not token or token.startswith(("http://", "https://", "mailto:", "#")):
        return None
    return (path.parent / token).resolve()


def test_cortex_state_analysis_artifact_exists_and_has_expected_shape() -> None:
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))

    assert payload["schema_version"] == "cortex_state_analysis_v1"
    assert "current_system_verdict" in payload
    assert "proven_claims" in payload
    assert "mixed_or_stale_claims" in payload
    assert "unsupported_claims" in payload
    assert "kernel_antipatterns" in payload
    assert "adapter_antipatterns" in payload
    assert "hotspot_code_paths" in payload
    assert "product_level_open_question" in payload
    assert payload["current_system_verdict"]["id"] == "strong_boundary_enforcement_unproven_product_superiority"
    assert any(item["id"] == "no_boundedness_term" for item in payload["kernel_antipatterns"])
    assert any(item["id"] == "gemini_retry_amplifier" for item in payload["adapter_antipatterns"])
    assert payload["release_comparison"]["verdict"] == "supplemental evidence only; no broad regression claim"
    assert "This comparison does not support a broad regression claim." in payload["release_comparison"]["assertions"]
    assert (
        "This comparison does not provide repo-backed proof of broad product superiority over raw models."
        in payload["release_comparison"]["assertions"]
    )


def test_cortex_state_analysis_doc_and_artifact_agree_on_high_level_verdict() -> None:
    text = DOC.read_text(encoding="utf-8")
    payload = json.loads(ARTIFACT.read_text(encoding="utf-8"))

    assert payload["current_system_verdict"]["summary"] in text
    assert "final v1 state snapshot for the truthful-withheld endpoint" in text
    assert "repo-backed proof that it improves artifact quality over the raw model" in text
    assert "Kernel-Wide Anti-Patterns" in text
    assert "Adapter-Specific Anti-Patterns" in text
    assert "Repo-backed and current" in text
    assert "Repo-backed but mixed or stale" in text
    assert "Not yet proven" in text
    assert "Evidence Comfort Check" in text
    assert "current-vs-PyPI comparison does not support a broad regression claim" in text


def test_cortex_state_analysis_has_no_absolute_local_paths_and_links_resolve() -> None:
    offenders: list[str] = []
    for path in (DOC, ARTIFACT):
        text = path.read_text(encoding="utf-8")
        assert "/Users/" not in text
        assert "/private/" not in text
        assert "/var/folders/" not in text

    for target in MARKDOWN_LINK_RE.findall(DOC.read_text(encoding="utf-8")):
        resolved = _resolve_link(DOC, target)
        if resolved is None:
            continue
        if not resolved.exists():
            offenders.append(target)

    assert offenders == []
