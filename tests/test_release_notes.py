from __future__ import annotations

import importlib.util
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load_release_notes_module():
    script = ROOT / "scripts" / "extract_release_notes.py"
    spec = importlib.util.spec_from_file_location("extract_release_notes", script)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_extract_release_notes_returns_matching_version_section() -> None:
    module = _load_release_notes_module()
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")

    notes = module.extract_release_notes(changelog, "0.1.0a1")

    assert "### Added" in notes
    assert "Initial alpha kernel loop with hook lifecycle integration." in notes
    assert "## [Unreleased]" not in notes


def test_extract_release_notes_fails_when_version_is_missing() -> None:
    module = _load_release_notes_module()
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")

    with pytest.raises(ValueError, match="Missing changelog section"):
        module.extract_release_notes(changelog, "9.9.9")
