#!/usr/bin/env python3
"""Deterministic guard for release-tag state against an expected target commit."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
from dataclasses import dataclass

_FULL_SHA_RE = re.compile(r"^[0-9a-fA-F]{40}$")


@dataclass(frozen=True)
class GuardResult:
    decision: str
    local_target: str | None
    remote_target: str | None
    target_commit: str


def _run_git(args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        capture_output=True,
        text=True,
        check=False,
    )


def _normalize_sha(value: str | None) -> str | None:
    if value is None:
        return None
    trimmed = value.strip()
    if not trimmed:
        return None
    return trimmed.lower()


def _resolve_local_tag_target(tag: str) -> str | None:
    result = _run_git(["rev-parse", "-q", "--verify", f"refs/tags/{tag}^{{}}"])
    if result.returncode != 0:
        return None
    return _normalize_sha(result.stdout)


def _parse_ls_remote_target(output: str) -> str | None:
    line = output.strip().splitlines()
    if not line:
        return None
    first = line[0].split()
    if not first:
        return None
    return _normalize_sha(first[0])


def _resolve_remote_tag_target(remote: str, tag: str) -> str | None:
    peeled = _run_git(["ls-remote", "--tags", remote, f"refs/tags/{tag}^{{}}"])
    if peeled.returncode != 0:
        raise RuntimeError(peeled.stderr.strip() or "git ls-remote failed")
    target = _parse_ls_remote_target(peeled.stdout)
    if target is not None:
        return target
    plain = _run_git(["ls-remote", "--tags", remote, f"refs/tags/{tag}"])
    if plain.returncode != 0:
        raise RuntimeError(plain.stderr.strip() or "git ls-remote failed")
    return _parse_ls_remote_target(plain.stdout)


def _validate_target_commit(target_commit: str) -> str:
    if _FULL_SHA_RE.fullmatch(target_commit) is None:
        raise ValueError("target_commit must be a full 40-char SHA")
    return target_commit.lower()


def _decide(tag: str, target_commit: str, remote: str) -> GuardResult:
    normalized_target = _validate_target_commit(target_commit)
    local_target = _resolve_local_tag_target(tag)
    remote_target = _resolve_remote_tag_target(remote, tag)
    existing = [item for item in (local_target, remote_target) if item is not None]
    if not existing:
        return GuardResult(
            decision="create_required",
            local_target=local_target,
            remote_target=remote_target,
            target_commit=normalized_target,
        )
    if all(item == normalized_target for item in existing):
        return GuardResult(
            decision="already_correct",
            local_target=local_target,
            remote_target=remote_target,
            target_commit=normalized_target,
        )
    return GuardResult(
        decision="mismatch",
        local_target=local_target,
        remote_target=remote_target,
        target_commit=normalized_target,
    )


def _emit(result: GuardResult, as_json: bool) -> None:
    payload = {
        "decision": result.decision,
        "local_target": result.local_target,
        "remote_target": result.remote_target,
        "target_commit": result.target_commit,
    }
    if as_json:
        print(json.dumps(payload, sort_keys=True))
        return
    print(f"decision={payload['decision']}")
    print(f"local_target={payload['local_target']}")
    print(f"remote_target={payload['remote_target']}")
    print(f"target_commit={payload['target_commit']}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Release tag consistency guard")
    parser.add_argument("--tag", required=True)
    parser.add_argument("--target-commit", required=True)
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        result = _decide(tag=args.tag, target_commit=args.target_commit, remote=args.remote)
    except (ValueError, RuntimeError) as exc:
        payload = {
            "decision": "invalid_preconditions",
            "local_target": None,
            "remote_target": None,
            "target_commit": args.target_commit,
            "error": str(exc),
        }
        if args.json:
            print(json.dumps(payload, sort_keys=True))
        else:
            print(f"decision={payload['decision']}")
            print(f"error={payload['error']}")
            print(f"target_commit={payload['target_commit']}")
        return 1

    _emit(result, as_json=args.json)
    if result.decision == "mismatch":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
