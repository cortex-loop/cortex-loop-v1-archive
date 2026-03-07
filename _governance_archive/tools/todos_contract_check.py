#!/usr/bin/env python3
"""Mechanical contract checks for todos.md planning integrity."""

from __future__ import annotations

import argparse
import re
from collections import Counter
from pathlib import Path

HEADING_RE = re.compile(r"^(#{2,6})\s+(.+?)\s*$")
CHECKBOX_RE = re.compile(r"^\s*-\s\[( |x|X)\]\s+(.+?)\s*$")
BASELINE_HEADER_RE = re.compile(r"^Current reality baseline \(scripted snapshot, .+\):\s*$")
BASELINE_SIZE_RE = re.compile(r"^\s*-\s*`todos\.md`\s*size:\s*(\d+)\s*lines\.\s*$")
BASELINE_COUNTS_RE = re.compile(
    r"^\s*-\s*Checkbox counts:\s*(\d+)\s*total\s*/\s*(\d+)\s*open\s*/\s*(\d+)\s*complete\.\s*$"
)


def _read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def _is_completed_heading(text: str) -> bool:
    lowered = text.lower()
    return "(complete)" in lowered or "completed" in lowered


def _completed_ranges(lines: list[str]) -> list[tuple[int, int, str]]:
    headings: list[tuple[int, int, str]] = []
    for idx, line in enumerate(lines):
        match = HEADING_RE.match(line)
        if not match:
            continue
        level = len(match.group(1))
        text = match.group(2)
        headings.append((idx, level, text))

    ranges: list[tuple[int, int, str]] = []
    for pos, (start_idx, level, text) in enumerate(headings):
        if not _is_completed_heading(text):
            continue
        end_idx = len(lines)
        for next_idx, next_level, _next_text in headings[pos + 1 :]:
            if next_level <= level:
                end_idx = next_idx
                break
        ranges.append((start_idx, end_idx, text))
    return ranges


def _check_no_open_checkboxes_in_completed_sections(lines: list[str]) -> list[str]:
    errors: list[str] = []
    for start, end, heading in _completed_ranges(lines):
        for line_no in range(start + 1, end):
            match = CHECKBOX_RE.match(lines[line_no])
            if not match:
                continue
            if match.group(1) == " ":
                errors.append(
                    f"completed-section-open-checkbox:{line_no + 1}: heading='{heading}' text='{match.group(2)}'"
                )
    return errors


def _check_no_duplicate_checkbox_text(lines: list[str]) -> list[str]:
    checkbox_items: list[tuple[int, str]] = []
    for idx, line in enumerate(lines):
        match = CHECKBOX_RE.match(line)
        if not match:
            continue
        checkbox_items.append((idx + 1, match.group(2).strip()))
    counts = Counter(text for _line_no, text in checkbox_items)

    errors: list[str] = []
    for text, count in sorted(counts.items()):
        if count <= 1:
            continue
        lines_for_text = [line_no for line_no, item in checkbox_items if item == text]
        errors.append(
            "duplicate-checkbox-text:"
            f" count={count} lines={','.join(str(v) for v in lines_for_text)} text='{text}'"
        )
    return errors


def _check_baseline_snapshot(lines: list[str]) -> list[str]:
    errors: list[str] = []
    header_idx = None
    for idx, line in enumerate(lines):
        if BASELINE_HEADER_RE.match(line):
            header_idx = idx
            break
    if header_idx is None:
        return ["baseline-missing: current reality baseline header not found"]

    size_claim = None
    count_claim = None
    for idx in range(header_idx + 1, min(len(lines), header_idx + 12)):
        if size_claim is None:
            m_size = BASELINE_SIZE_RE.match(lines[idx])
            if m_size:
                size_claim = int(m_size.group(1))
                continue
        if count_claim is None:
            m_counts = BASELINE_COUNTS_RE.match(lines[idx])
            if m_counts:
                count_claim = (
                    int(m_counts.group(1)),
                    int(m_counts.group(2)),
                    int(m_counts.group(3)),
                )
                continue
        if size_claim is not None and count_claim is not None:
            break

    if size_claim is None:
        errors.append("baseline-missing: todos.md size claim not found")
    if count_claim is None:
        errors.append("baseline-missing: checkbox count claim not found")
    if errors:
        return errors

    observed_size = len(lines)
    observed_total = len(re.findall(r"\[(?: |x|X)\]", "\n".join(lines)))
    observed_open = len(re.findall(r"\[ \]", "\n".join(lines)))
    observed_done = len(re.findall(r"\[(?:x|X)\]", "\n".join(lines)))

    if size_claim != observed_size:
        errors.append(f"baseline-size-mismatch: claimed={size_claim} observed={observed_size}")
    if count_claim != (observed_total, observed_open, observed_done):
        errors.append(
            "baseline-checkbox-mismatch:"
            f" claimed={count_claim[0]}/{count_claim[1]}/{count_claim[2]}"
            f" observed={observed_total}/{observed_open}/{observed_done}"
        )
    return errors


def run_checks(root: Path, todos_rel_path: str = "todos.md") -> list[str]:
    todos_path = root / todos_rel_path
    raw = _read(todos_path)
    if not raw:
        return [f"missing-file: {todos_rel_path}"]
    lines = raw.splitlines()
    errors = []
    errors.extend(_check_baseline_snapshot(lines))
    errors.extend(_check_no_open_checkboxes_in_completed_sections(lines))
    errors.extend(_check_no_duplicate_checkbox_text(lines))
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="todos.md contract checker")
    parser.add_argument("--root", default=".", help="repository root (default: current directory)")
    parser.add_argument("--todos", default="todos.md", help="todos path relative to --root")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    errors = run_checks(root, args.todos)
    if errors:
        print("todos contract check failed")
        for err in errors:
            print(f"- {err}")
        return 1
    print("todos contract check passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
