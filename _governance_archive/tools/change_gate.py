#!/usr/bin/env python3
"""Mechanical change gate for repo-only maintainer workflows."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path

DEFAULT_CUMULATIVE_ANCHOR_PATH = "docs/evidence/kernel-magic/km0-runtime-budget-anchor.txt"


@dataclass(frozen=True)
class NumstatEntry:
    added: int | None
    deleted: int | None
    path: str


def _parse_numstat_value(raw: str) -> int | None:
    if raw == "-":
        return None
    try:
        return int(raw)
    except ValueError as exc:
        raise ValueError(f"invalid numstat value: {raw!r}") from exc


def parse_numstat(text: str) -> list[NumstatEntry]:
    entries: list[NumstatEntry] = []
    for line_no, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line:
            continue
        parts = raw.split("\t", 2)
        if len(parts) != 3:
            raise ValueError(f"invalid numstat line {line_no}: {raw!r}")
        added = _parse_numstat_value(parts[0])
        deleted = _parse_numstat_value(parts[1])
        entries.append(NumstatEntry(added=added, deleted=deleted, path=parts[2]))
    return entries


def _load_numstat(root: Path, numstat_file: str | None, diff_range: str | None) -> str:
    if numstat_file:
        path = Path(numstat_file)
        if not path.is_absolute():
            path = root / path
        return path.read_text(encoding="utf-8")

    cmd = ["git", "diff", "--numstat"]
    if diff_range:
        cmd.append(diff_range)
    result = subprocess.run(
        cmd,
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode != 0:
        stderr = result.stderr.strip() or "unknown git diff failure"
        raise RuntimeError(f"unable to run {' '.join(cmd)}: {stderr}")
    return result.stdout


def _load_justifications(root: Path, justification_file: str | None) -> dict[str, str]:
    if not justification_file:
        return {}
    path = Path(justification_file)
    if not path.is_absolute():
        path = root / path
    raw = path.read_text(encoding="utf-8")
    data = json.loads(raw)

    if isinstance(data, list):
        chunks = data
    elif isinstance(data, dict):
        chunks = data.get("chunks", [])
    else:
        raise ValueError("justification file must contain a list or {\"chunks\": [...]}")

    out: dict[str, str] = {}
    for idx, chunk in enumerate(chunks):
        if not isinstance(chunk, dict):
            raise ValueError(f"justification chunk {idx} is not an object")
        path_value = chunk.get("path") or chunk.get("file")
        reason = chunk.get("failure_mode") or chunk.get("reason")
        if not isinstance(path_value, str) or not path_value.strip():
            raise ValueError(f"justification chunk {idx} missing non-empty path")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"justification chunk {idx} missing non-empty failure_mode")
        out[path_value.strip()] = reason.strip()
    return out


def _runtime_stats(entries: list[NumstatEntry], runtime_prefix: str) -> tuple[int, int, dict[str, int]]:
    runtime_added = 0
    runtime_deleted = 0
    added_by_file: dict[str, int] = {}
    for entry in entries:
        if not entry.path.startswith(runtime_prefix):
            continue
        added = entry.added or 0
        deleted = entry.deleted or 0
        runtime_added += added
        runtime_deleted += deleted
        added_by_file[entry.path] = added_by_file.get(entry.path, 0) + added
    return runtime_added, runtime_deleted, added_by_file


def _cumulative_runtime_stats(
    root: Path,
    *,
    runtime_prefix: str,
    cumulative_base_ref: str,
) -> tuple[int, int, int]:
    numstat_text = _load_numstat(root, None, f"{cumulative_base_ref}..HEAD")
    entries = parse_numstat(numstat_text)
    runtime_added, runtime_deleted, _ = _runtime_stats(entries, runtime_prefix)
    return runtime_added, runtime_deleted, runtime_added - runtime_deleted


def _normalize_runtime_prefix(prefix: str) -> str:
    stripped = prefix.strip()
    if not stripped:
        raise ValueError("runtime_prefix must be non-empty")
    return stripped if stripped.endswith("/") else f"{stripped}/"


_SHA40_RE = re.compile(r"^[0-9a-fA-F]{40}$")


def _load_cumulative_base_ref_from_file(root: Path, ref_file: str) -> str:
    path = Path(ref_file)
    if not path.is_absolute():
        path = root / path
    raw = path.read_text(encoding="utf-8").strip()
    if not _SHA40_RE.fullmatch(raw):
        raise ValueError(
            f"cumulative base ref file must contain exactly one 40-char commit SHA: {path}"
        )
    return raw


def evaluate_change_gate(
    entries: list[NumstatEntry],
    *,
    runtime_prefix: str,
    runtime_threshold: int,
    justifications: dict[str, str],
    estimate_runtime_added: int | None,
    drift_tolerance_pct: float,
    drift_mode: str,
    cumulative_anchor_path: str,
) -> tuple[list[str], list[str], dict[str, int]]:
    errors: list[str] = []
    warnings: list[str] = []

    runtime_added, runtime_deleted, added_by_file = _runtime_stats(entries, runtime_prefix)
    summary = {
        "runtime_added": runtime_added,
        "runtime_deleted": runtime_deleted,
        "runtime_files_touched": len(added_by_file),
    }

    anchor_path = cumulative_anchor_path.strip()
    anchor_changed = any(entry.path == anchor_path for entry in entries)
    runtime_paths_changed = sorted(
        {
            entry.path
            for entry in entries
            if entry.path.startswith(runtime_prefix)
        }
    )
    if anchor_changed and runtime_paths_changed:
        errors.append(
            "anchor rotation must be isolated from runtime changes: "
            + ", ".join(runtime_paths_changed)
        )

    if runtime_added > runtime_threshold:
        missing = [
            path
            for path, added in sorted(added_by_file.items())
            if added > 0 and not justifications.get(path, "").strip()
        ]
        if missing:
            errors.append(
                "runtime additions exceed threshold and missing failure-mode justifications for: "
                + ", ".join(missing)
            )

    if estimate_runtime_added is not None:
        cap = int(estimate_runtime_added * (1.0 + (drift_tolerance_pct / 100.0)))
        if runtime_added > cap:
            msg = (
                "estimate-vs-actual drift exceeded: "
                f"estimate={estimate_runtime_added}, tolerance_pct={drift_tolerance_pct}, "
                f"cap={cap}, actual={runtime_added}"
            )
            if drift_mode == "warn":
                warnings.append(msg)
            else:
                errors.append(msg)

    return errors, warnings, summary


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Cortex maintainer change gate")
    parser.add_argument("--root", default=".", help="repository root")
    parser.add_argument("--numstat-file", help="path to git diff --numstat output")
    parser.add_argument("--diff-range", help="optional git diff range when --numstat-file is not set")
    parser.add_argument("--runtime-prefix", default="cortex/", help="runtime path prefix")
    parser.add_argument(
        "--cumulative-anchor-path",
        default=DEFAULT_CUMULATIVE_ANCHOR_PATH,
        help="repo-relative path to cumulative budget anchor file for anti-bypass checks",
    )
    parser.add_argument("--runtime-threshold", type=int, default=40, help="runtime added LOC threshold")
    parser.add_argument("--justification-file", help="JSON file containing failure-mode justifications")
    parser.add_argument(
        "--cumulative-base-ref",
        help="optional git ref used to evaluate cumulative runtime delta from <ref>..HEAD",
    )
    parser.add_argument(
        "--cumulative-base-ref-file",
        help="path to file containing one 40-char commit SHA used as cumulative base ref",
    )
    parser.add_argument(
        "--cumulative-runtime-cap",
        type=int,
        help="max cumulative runtime net LOC (added - deleted) allowed from --cumulative-base-ref",
    )
    parser.add_argument("--estimate-runtime-added", type=int, help="planned runtime additions")
    parser.add_argument(
        "--drift-tolerance-pct",
        type=float,
        default=20.0,
        help="allowed estimate drift percentage",
    )
    parser.add_argument(
        "--drift-mode",
        choices=("warn", "fail"),
        default="fail",
        help="drift policy when estimate is provided",
    )
    args = parser.parse_args(argv)

    if args.runtime_threshold < 0:
        print("change gate failed: runtime_threshold must be >= 0")
        return 1
    has_inline_ref = bool(args.cumulative_base_ref)
    has_ref_file = bool(args.cumulative_base_ref_file)
    has_cumulative_cap = args.cumulative_runtime_cap is not None
    if has_inline_ref and has_ref_file:
        print(
            "change gate failed: --cumulative-base-ref and --cumulative-base-ref-file are mutually exclusive"
        )
        return 1
    if (has_inline_ref or has_ref_file) != has_cumulative_cap:
        print(
            "change gate failed: cumulative mode requires exactly one base ref source "
            "(--cumulative-base-ref or --cumulative-base-ref-file) plus --cumulative-runtime-cap"
        )
        return 1
    if args.cumulative_runtime_cap is not None and args.cumulative_runtime_cap < 0:
        print("change gate failed: cumulative_runtime_cap must be >= 0")
        return 1
    if args.drift_tolerance_pct < 0:
        print("change gate failed: drift_tolerance_pct must be >= 0")
        return 1
    if args.estimate_runtime_added is not None and args.estimate_runtime_added < 0:
        print("change gate failed: estimate_runtime_added must be >= 0")
        return 1

    root = Path(args.root).resolve()
    try:
        runtime_prefix = _normalize_runtime_prefix(args.runtime_prefix)
        cumulative_base_ref = args.cumulative_base_ref
        if args.cumulative_base_ref_file:
            cumulative_base_ref = _load_cumulative_base_ref_from_file(
                root, args.cumulative_base_ref_file
            )
        numstat_text = _load_numstat(root, args.numstat_file, args.diff_range)
        entries = parse_numstat(numstat_text)
        justifications = _load_justifications(root, args.justification_file)
        errors, warnings, summary = evaluate_change_gate(
            entries,
            runtime_prefix=runtime_prefix,
            runtime_threshold=args.runtime_threshold,
            justifications=justifications,
            estimate_runtime_added=args.estimate_runtime_added,
            drift_tolerance_pct=args.drift_tolerance_pct,
            drift_mode=args.drift_mode,
            cumulative_anchor_path=args.cumulative_anchor_path,
        )
    except (OSError, RuntimeError, ValueError, json.JSONDecodeError) as exc:
        print(f"change gate failed: {exc}")
        return 1

    print(
        "change gate summary: "
        f"runtime_added={summary['runtime_added']} "
        f"runtime_deleted={summary['runtime_deleted']} "
        f"runtime_files_touched={summary['runtime_files_touched']}"
    )
    for warning in warnings:
        print(f"warning: {warning}")
    if cumulative_base_ref and args.cumulative_runtime_cap is not None:
        try:
            cumulative_added, cumulative_deleted, cumulative_net = _cumulative_runtime_stats(
                root,
                runtime_prefix=runtime_prefix,
                cumulative_base_ref=cumulative_base_ref,
            )
        except (OSError, RuntimeError, ValueError) as exc:
            print(f"change gate failed: {exc}")
            return 1
        print(
            "change gate cumulative summary: "
            f"base_ref={cumulative_base_ref} "
            f"runtime_added={cumulative_added} "
            f"runtime_deleted={cumulative_deleted} "
            f"runtime_net={cumulative_net} "
            f"cap={args.cumulative_runtime_cap}"
        )
        if cumulative_net > args.cumulative_runtime_cap:
            errors.append(
                "cumulative runtime net LOC exceeds cap: "
                f"net={cumulative_net} cap={args.cumulative_runtime_cap} "
                f"from {cumulative_base_ref}..HEAD"
            )
    if errors:
        print("change gate failed")
        for error in errors:
            print(f"- {error}")
        return 1

    print("change gate passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
