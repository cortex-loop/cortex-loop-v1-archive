#!/usr/bin/env python3
"""Mechanical truth checks for status and numeric evidence claims."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from pr7_slo_state import PACKET_STATE_KEYS, parse_pr7_state_block
from status_contract import STATUS_CLAIM_RULES

CHECKBOX_ANY_RE = re.compile(r"\[(?: |x|X)\]")
CHECKBOX_OPEN_RE = re.compile(r"\[ \]")
CHECKBOX_DONE_RE = re.compile(r"\[(?:x|X)\]")

_TRUTH_STATUS_CLAIM_NAMES = {
    "aider_workflow_parity_complete",
    "pack_ecosystem_not_complete",
}
_TRUTH_STATUS_RULES = tuple(
    (claim_name, checks)
    for claim_name, checks in STATUS_CLAIM_RULES
    if claim_name in _TRUTH_STATUS_CLAIM_NAMES
)

KM8_FILE = "docs/evidence/kernel-magic/km8-truth-automation.md"
CORE_HOTFILE_LINE_RE = re.compile(
    r"Hot-file pressure:.*\(`(?P<claimed>\d+)\s+LOC` vs `<=\s*(?P<target>\d+)` target\)\."
)
KERNEL_MAP_CLAIM_RE = re.compile(r"canonical module map published \(`docs/KERNEL_MAP\.md`\),")
PR7_QUEUE_MARKER_RE = re.compile(r"`NQ-8f` PR-7 SLO convergence")
PR7_PACKET_FILE = "docs/evidence/public-ready/pr7-slo-program-status.md"
PR8_PUBLISH_TAG_RE = re.compile(
    r"^- \[(?P<mark> |x|X)\] Publish share-ready tag only when PR-1\.\.PR-8 gates pass\.$",
    flags=re.MULTILINE,
)
PR7_REQUIRED_KEYS = PACKET_STATE_KEYS
PR7_CHECKBOX_BY_KEY = {
    "reliability": "Reliability SLO:",
    "performance": "Performance SLO:",
    "security_process": "Security/process SLO:",
    "observability": "Observability SLO:",
}


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def _check_status(root: Path) -> list[str]:
    errors: list[str] = []
    for claim_name, checks in _TRUTH_STATUS_RULES:
        for rel_path, pattern in checks:
            text = _read(root / rel_path)
            if not text:
                errors.append(f"{claim_name}: missing file {rel_path}")
                continue
            if not re.search(pattern, text, flags=re.MULTILINE):
                errors.append(f"{claim_name}: expected pattern missing in {rel_path}: {pattern}")
    return errors


def _todos_counts(text: str) -> dict[str, int]:
    return {
        "todos_total_checkboxes": len(CHECKBOX_ANY_RE.findall(text)),
        "todos_open_checkboxes": len(CHECKBOX_OPEN_RE.findall(text)),
        "todos_complete_checkboxes": len(CHECKBOX_DONE_RE.findall(text)),
    }


def _km8_claims(text: str) -> dict[str, int]:
    claims: dict[str, int] = {}
    for key in ("todos_total_checkboxes", "todos_open_checkboxes", "todos_complete_checkboxes"):
        match = re.search(rf"^\s*-\s*{key}:\s*(\d+)\s*$", text, flags=re.MULTILINE)
        if match:
            claims[key] = int(match.group(1))
    return claims


def _check_numeric(root: Path) -> list[str]:
    errors: list[str] = []
    todos = _read(root / "todos.md")
    km8 = _read(root / KM8_FILE)
    if not todos:
        return ["numeric-check: missing todos.md"]
    if not km8:
        return [f"numeric-check: missing {KM8_FILE}"]

    observed = _todos_counts(todos)
    claims = _km8_claims(km8)
    missing = [k for k in observed if k not in claims]
    if missing:
        return [f"numeric-check: missing numeric claim(s) in {KM8_FILE}: {', '.join(missing)}"]

    for key, observed_value in observed.items():
        claimed_value = claims[key]
        if claimed_value != observed_value:
            errors.append(
                f"numeric-check: {key} mismatch (claimed={claimed_value}, observed={observed_value})"
            )
    return errors


def _check_core_loc_baseline(root: Path) -> list[str]:
    todos = _read(root / "todos.md")
    if not todos:
        return []
    match = CORE_HOTFILE_LINE_RE.search(todos)
    if match is None:
        return []
    core_file = root / "cortex" / "core.py"
    core_text = _read(core_file)
    if not core_text:
        return [f"core-loc-baseline-mismatch: missing {core_file}"]
    claimed = int(match.group("claimed"))
    observed = len(core_text.splitlines())
    if claimed != observed:
        return [f"core-loc-baseline-mismatch: claimed={claimed} observed={observed}"]
    return []


def _check_kernel_map_claim(root: Path) -> list[str]:
    todos = _read(root / "todos.md")
    if not todos:
        return []
    if KERNEL_MAP_CLAIM_RE.search(todos) is None:
        return []
    kernel_map = root / "docs" / "KERNEL_MAP.md"
    if not kernel_map.exists():
        return ["kernel-map-missing: docs/KERNEL_MAP.md referenced in todos.md"]
    return []


def _checkbox_mark(todos_text: str, label: str) -> str | None:
    pattern = re.compile(
        rf"^- \[(?P<mark> |x|X)\] {re.escape(label)}$",
        flags=re.MULTILINE,
    )
    match = pattern.search(todos_text)
    return match.group("mark") if match else None


def _check_pr7_slo_state_consistency(root: Path) -> list[str]:
    todos = _read(root / "todos.md")
    if not todos or PR7_QUEUE_MARKER_RE.search(todos) is None:
        return []

    packet = _read(root / PR7_PACKET_FILE)
    if not packet:
        return [f"pr7-slo-state-consistency: missing {PR7_PACKET_FILE}"]
    errors: list[str] = []
    try:
        states = parse_pr7_state_block(packet, source_label=PR7_PACKET_FILE)
    except ValueError as exc:
        errors.append(f"pr7-slo-state-consistency: {exc}")
        return errors

    expected_checks = {
        "reliability": states["reliability"] == "pass",
        "performance": states["performance"] == "pass",
        "security_process": states["security_process"] == "pass",
        "observability": states["observability"] == "pass",
    }
    expected_onboarding_checked = (
        states["onboarding_bootstrap"] == "pass"
        and states["onboarding_external_pr"] == "pass"
    )

    for key, label in PR7_CHECKBOX_BY_KEY.items():
        mark = _checkbox_mark(todos, label)
        if mark is None:
            errors.append(f"pr7-slo-state-consistency: missing checkbox line for '{label}'")
            continue
        is_checked = mark.lower() == "x"
        if is_checked != expected_checks[key]:
            errors.append(
                "pr7-slo-state-consistency: checkbox mismatch for "
                f"'{label}' (expected_checked={expected_checks[key]} observed_checked={is_checked})"
            )

    onboarding_mark = _checkbox_mark(todos, "Onboarding SLO:")
    if onboarding_mark is None:
        errors.append("pr7-slo-state-consistency: missing checkbox line for 'Onboarding SLO:'")
    else:
        onboarding_checked = onboarding_mark.lower() == "x"
        if onboarding_checked != expected_onboarding_checked:
            errors.append(
                "pr7-slo-state-consistency: checkbox mismatch for 'Onboarding SLO:' "
                f"(expected_checked={expected_onboarding_checked} observed_checked={onboarding_checked})"
            )

    any_required_open = any(states[key] == "open" for key in PR7_REQUIRED_KEYS)
    pr8_match = PR8_PUBLISH_TAG_RE.search(todos)
    if pr8_match is None:
        errors.append(
            "pr7-slo-state-consistency: missing PR-8 publish tag line in todos.md"
        )
    elif any_required_open and pr8_match.group("mark").lower() == "x":
        errors.append(
            "pr7-slo-state-consistency: PR-8 publish tag cannot be checked while PR-7 required states are open"
        )
    return errors


def run_checks(root: Path) -> list[str]:
    return (
        _check_status(root)
        + _check_numeric(root)
        + _check_core_loc_baseline(root)
        + _check_kernel_map_claim(root)
        + _check_pr7_slo_state_consistency(root)
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cortex truth drift checker")
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    errors = run_checks(root)
    if errors:
        print("truth check failed")
        for error in errors:
            print(f"- {error}")
        return 1
    print("truth check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
