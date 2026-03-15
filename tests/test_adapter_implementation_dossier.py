from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "dossiers" / "ADAPTER_IMPLEMENTATION_DOSSIER.md"
REDIRECT = ROOT / "docs" / "ADAPTER_IMPLEMENTATION_DOSSIER.md"
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _resolve_link(target: str) -> Path | None:
    token = target.split("#", 1)[0].strip()
    if not token or token.startswith(("http://", "https://", "mailto:", "#", ".")):
        return (DOC.parent / token).resolve() if token.startswith(".") else None
    return (DOC.parent / token).resolve()


def test_adapter_implementation_dossier_exists_and_tracks_current_runtime_truth() -> None:
    text = DOC.read_text(encoding="utf-8")

    assert "This dossier is the implementation map for the current shipped adapter layer." in text
    assert "This repo copy is the active, current replacement for the older critique-support packet." in text
    assert "adds a full current source appendix" in text
    assert "Claude: local `claude-code 2.1.76`" in text
    assert "Gemini: local `gemini-cli 0.33.1`" in text
    assert "OpenAI native and assisted: local `codex-cli 0.111.0`" in text
    assert "fresh 2026-03-15 cross-runtime audit added latest-local `0.33.1` spotchecks" in text
    assert "## 3. Runtime Roster And Current Repo Status" in text
    assert "## 5. Cross-Runtime Capability Matrix" in text
    assert "## 7. Google / Gemini CLI" in text
    assert "## 10.5 Test And Live Evidence Summary" in text
    assert "## 11. Full Source Appendix" in text
    assert "### `cortex/adapters.py`" in text
    assert "### `cortex_ops_cli/openai_app_server_bridge.py`" in text
    assert "### `openai/OPENAI.md`" in text
    assert "[../cortex/adapters.py](../../cortex/adapters.py)" in text
    assert "[../cortex/hooks/_shared.py](../../cortex/hooks/_shared.py)" in text
    assert "[../cortex_ops_cli/openai_app_server_bridge.py](../../cortex_ops_cli/openai_app_server_bridge.py)" in text
    assert "[../cortex_ops_cli/gemini_hooks.py](../../cortex_ops_cli/gemini_hooks.py)" in text
    assert "The current surviving Claude boundedness issue is no longer primarily a missing adapter seam." in text
    assert "Fresh 2026-03-15 latest-local spotchecks on the same nominal `codex-cli 0.111.0` build now force a mixed current story" in text
    assert "the adapter evidence does not yet prove that Cortex as a product beats the raw model on artifact quality" in text
    assert "the new cross-runtime audit broadens that conclusion" in text


def test_adapter_implementation_dossier_redirect_points_to_canonical_folder() -> None:
    text = REDIRECT.read_text(encoding="utf-8")
    assert "Canonical dossier location: [dossiers/ADAPTER_IMPLEMENTATION_DOSSIER.md]" in text
    assert "[dossiers/](dossiers/README.md)" in text


def test_adapter_implementation_dossier_has_no_absolute_local_paths_and_resolving_links() -> None:
    text = DOC.read_text(encoding="utf-8")
    assert "/Users/" not in text
    assert "/private/" not in text
    assert "/var/folders/" not in text

    missing: list[str] = []
    for target in MARKDOWN_LINK_RE.findall(text):
        resolved = _resolve_link(target)
        if resolved is None:
            continue
        if not resolved.exists():
            missing.append(target)
    assert missing == []
