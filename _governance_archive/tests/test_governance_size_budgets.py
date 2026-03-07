from __future__ import annotations

import re
from pathlib import Path

import pytest

from tools.status_contract import _extract_h2_section

# NOTE: Governance anti-sprawl guardrails.
# Any cap increase must happen in a dedicated governance commit
# with explicit rationale and evidence updates.
_GOVERNANCE_LINE_BUDGETS = {
    "tools/status_consistency_check.py": 122,
    "tools/truth_check.py": 236,
    "tools/pr7_slo_check.py": 649,
    "tools/status_contract.py": 1160,
    "tests/test_pr7_slo_check.py": 460,
    "tests/test_status_consistency_check.py": 766,
}

_EVIDENCE_PACKET = "docs/evidence/kernel-magic/nq8g-governance-consolidation.md"


def _parse_evidence_governance_caps(root: Path) -> dict[str, int]:
    text = (root / _EVIDENCE_PACKET).read_text(encoding="utf-8")
    section = _extract_h2_section(text, "Governance Size Caps")
    if section is None:
        raise AssertionError("missing '## Governance Size Caps' section in evidence packet")
    matches = re.findall(r"^\s*-\s*`([^`]+)`:\s*(\d+)\s*$", section, flags=re.MULTILINE)
    seen: set[str] = set()
    duplicates: list[str] = []
    for path, _ in matches:
        if path in seen:
            duplicates.append(path)
        else:
            seen.add(path)
    if duplicates:
        raise AssertionError(
            "duplicate governance cap key(s) in evidence packet: "
            + ", ".join(sorted(set(duplicates)))
        )
    return {path: int(count) for path, count in matches}


def test_governance_size_budgets() -> None:
    root = Path(__file__).resolve().parents[1]
    violations: list[str] = []
    for rel_path, budget in _GOVERNANCE_LINE_BUDGETS.items():
        path = root / rel_path
        line_count = len(path.read_text(encoding="utf-8").splitlines())
        if line_count != budget:
            violations.append(
                f"{rel_path}: observed={line_count} expected_exact={budget}"
            )
    assert not violations, (
        "governance size budget mismatch (update caps only in a dedicated governance commit with evidence): "
        + ", ".join(violations)
    )


def test_governance_size_budget_evidence_parity() -> None:
    root = Path(__file__).resolve().parents[1]
    evidence_caps = _parse_evidence_governance_caps(root)
    expected_caps = _GOVERNANCE_LINE_BUDGETS

    missing_keys = sorted(set(expected_caps) - set(evidence_caps))
    extra_keys = sorted(set(evidence_caps) - set(expected_caps))
    mismatched = sorted(
        (
            key,
            expected_caps[key],
            evidence_caps[key],
        )
        for key in set(expected_caps) & set(evidence_caps)
        if expected_caps[key] != evidence_caps[key]
    )
    problems: list[str] = []
    if missing_keys:
        problems.append(f"missing_in_evidence={missing_keys}")
    if extra_keys:
        problems.append(f"extra_in_evidence={extra_keys}")
    if mismatched:
        problems.append(
            "value_mismatch="
            + str(
                [
                    {
                        "path": key,
                        "expected": expected,
                        "observed": observed,
                    }
                    for key, expected, observed in mismatched
                ]
            )
        )

    assert not problems, (
        "governance evidence↔budget parity mismatch: " + "; ".join(problems)
    )


def test_parse_evidence_governance_caps_rejects_duplicate_keys(tmp_path: Path) -> None:
    packet = tmp_path / _EVIDENCE_PACKET
    packet.parent.mkdir(parents=True, exist_ok=True)
    packet.write_text(
        "\n".join(
            [
                "## Governance Size Caps",
                "- `tools/status_contract.py`: 1",
                "- `tools/status_contract.py`: 2",
                "## Next Section",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    with pytest.raises(AssertionError, match="duplicate governance cap key"):
        _parse_evidence_governance_caps(tmp_path)


def test_parse_evidence_governance_caps_ignores_h2_inside_tilde_fence(tmp_path: Path) -> None:
    packet = tmp_path / _EVIDENCE_PACKET
    packet.parent.mkdir(parents=True, exist_ok=True)
    packet.write_text(
        "\n".join(
            [
                "## Governance Size Caps",
                "~~~",
                "## NotARealSection",
                "~~~",
                "- `tools/status_contract.py`: 1042",
                "- `tests/test_pr7_slo_check.py`: 387",
                "## Next Section",
            ]
        )
        + "\n",
        encoding="utf-8",
    )
    parsed = _parse_evidence_governance_caps(tmp_path)
    assert parsed == {
        "tools/status_contract.py": 1042,
        "tests/test_pr7_slo_check.py": 387,
    }
