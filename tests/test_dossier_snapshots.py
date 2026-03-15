from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DOSSIER_DIR = ROOT / "docs" / "dossiers"
DOSSIER_INDEX = DOSSIER_DIR / "README.md"
KERNEL_DOC = DOSSIER_DIR / "KERNEL_IMPLEMENTATION_DOSSIER.md"
MATH_DOC = DOSSIER_DIR / "KERNEL_MATH_STATUS_DOSSIER.md"
MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def _resolve_link(path: Path, target: str) -> Path | None:
    token = target.split("#", 1)[0].strip()
    if not token or token.startswith(("http://", "https://", "mailto:", "#")):
        return None
    return (path.parent / token).resolve()


def test_dossier_index_describes_the_review_packet_expectations() -> None:
    text = DOSSIER_INDEX.read_text(encoding="utf-8")
    assert "summarize the main backing tests and live runtime evidence" in text
    assert "provide a current code snapshot or exact file map" in text
    assert "Current kernel implementation packet with current stop-model summary" in text
    assert "Current kernel-math status packet with live math-to-code map" in text


def test_kernel_dossier_tracks_current_kernel_shape_and_avoids_stale_program_claims() -> None:
    text = KERNEL_DOC.read_text(encoding="utf-8")

    assert "This dossier is the current implementation map for the Cortex completion-boundary kernel" in text
    assert "The current embodied stop object is the flat" in text
    assert "StopPathOutcome" in text
    assert "StopContract" in text
    assert "StopVerdict" in text
    assert "cortex/challenges.py" in text
    assert "cortex/stop_payload.py" in text
    assert "cortex/stop_contract.py" in text
    assert "cortex/stop_runtime.py" in text
    assert "minimal-task boundedness is not an explicit acceptance criterion" in text
    assert "## 11. Full Source Appendix" in text
    assert "### `cortex/stop_runtime.py`" in text

    assert "codex/kernel-math-method-hardening" not in text
    assert "Phase 8 closeout" not in text
    assert "final-polish program" not in text
    assert "cortex/objective_gap_entries.py" not in text
    assert "docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md" not in text
    assert "docs/KERNEL_MATH_MASTER_PLAN.md" not in text
    assert "docs/KERNEL_MATH_HARDENING_LEDGER.md" not in text


def test_kernel_math_dossier_tracks_current_math_snapshot_and_current_failure_allocation() -> None:
    text = MATH_DOC.read_text(encoding="utf-8")

    assert "This dossier is the current math-status and critique packet for the live Cortex kernel." in text
    assert "the older phase-C math reconstruction" in text
    assert "the current embodied kernel is flatter" in text
    assert "`objective_gap_signature: dict[str, list[str]]`" in text
    assert "`StopVerdict`" in text
    assert "`StopPathOutcome`" in text
    assert "kernel / validation-contract failure to preserve minimal-task boundedness under proof pressure" in text
    assert "validation-lane split because the current shared positive lane is already a proof-hardening benchmark" in text
    assert "the upcoming executive layer should not be treated as the fix" in text
    assert "Cortex still does not have repo-backed proof that it outperforms the raw model on artifact quality" in text

    assert "codex/kernel-math-method-hardening" not in text
    assert "Phase 8 closeout" not in text
    assert "final-polish program" not in text
    assert "docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md" not in text
    assert "docs/KERNEL_MATH_MASTER_PLAN.md" not in text
    assert "docs/KERNEL_MATH_HARDENING_LEDGER.md" not in text
    assert "docs/S_TIER_FINAL_POLISH_PROGRAM.md" not in text


def test_canonical_dossiers_have_resolving_links_and_no_absolute_local_paths() -> None:
    offenders: dict[str, list[str]] = {}
    for path in (DOSSIER_INDEX, KERNEL_DOC, MATH_DOC):
        text = path.read_text(encoding="utf-8")
        assert "/Users/" not in text
        assert "/private/" not in text
        assert "/var/folders/" not in text

        missing: list[str] = []
        for target in MARKDOWN_LINK_RE.findall(text):
            resolved = _resolve_link(path, target)
            if resolved is None:
                continue
            if not resolved.exists():
                missing.append(target)
        if missing:
            offenders[str(path.relative_to(ROOT))] = sorted(set(missing))

    assert offenders == {}
