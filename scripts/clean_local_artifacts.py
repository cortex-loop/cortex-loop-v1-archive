#!/usr/bin/env python3
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

SKIP_ROOTS = {".git", ".venv", ".cortex"}
RESULTS_ROOTS = (
    Path("eval") / "study" / "results",
    Path("eval") / "study" / "mini_openai_ab" / "results",
)
TRANSIENT_ROOTS = (
    Path(".pytest_cache"),
    Path(".ruff_cache"),
    Path("build"),
    Path("dist"),
)


def _tracked_paths(root: Path) -> set[str]:
    run = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        check=True,
        capture_output=True,
    )
    raw = run.stdout.decode("utf-8", errors="replace")
    return {item for item in raw.split("\0") if item}


def _is_under_skipped_root(root: Path, path: Path) -> bool:
    rel = path.resolve().relative_to(root.resolve())
    return bool(rel.parts and rel.parts[0] in SKIP_ROOTS)


def _is_tracked_path(root: Path, path: Path, tracked: set[str]) -> bool:
    rel = path.resolve().relative_to(root.resolve()).as_posix()
    if path.is_file():
        return rel in tracked
    prefix = rel + "/"
    return any(item == rel or item.startswith(prefix) for item in tracked)


def _collect_candidates(root: Path, tracked: set[str]) -> list[Path]:
    out: set[Path] = set()

    for transient_root in TRANSIENT_ROOTS:
        candidate = root / transient_root
        if not candidate.exists():
            continue
        if _is_under_skipped_root(root, candidate):
            continue
        if _is_tracked_path(root, candidate, tracked):
            continue
        out.add(candidate)

    for egg_info in root.rglob("*.egg-info"):
        if not egg_info.exists():
            continue
        if _is_under_skipped_root(root, egg_info):
            continue
        if _is_tracked_path(root, egg_info, tracked):
            continue
        out.add(egg_info)

    for cache_dir in root.rglob("__pycache__"):
        if not cache_dir.is_dir():
            continue
        if _is_under_skipped_root(root, cache_dir):
            continue
        if _is_tracked_path(root, cache_dir, tracked):
            continue
        out.add(cache_dir)

    for pyc in root.rglob("*.pyc"):
        if not pyc.is_file():
            continue
        if _is_under_skipped_root(root, pyc):
            continue
        if _is_tracked_path(root, pyc, tracked):
            continue
        out.add(pyc)

    for ds_store in root.rglob(".DS_Store"):
        if not ds_store.is_file():
            continue
        if _is_under_skipped_root(root, ds_store):
            continue
        if _is_tracked_path(root, ds_store, tracked):
            continue
        out.add(ds_store)

    for rel_root in RESULTS_ROOTS:
        results_root = root / rel_root
        if not results_root.exists():
            continue
        for child in results_root.iterdir():
            if child.name == ".gitignore":
                continue
            if _is_tracked_path(root, child, tracked):
                continue
            out.add(child)

    return sorted(out, key=lambda item: item.as_posix())


def _remove_path(path: Path) -> None:
    if path.is_dir():
        shutil.rmtree(path)
        return
    path.unlink(missing_ok=True)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Clean local ignored artifacts (dry-run by default).")
    parser.add_argument("--root", default=".", help="Repository root (default: current directory).")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Accepted for explicitness; dry-run is already the default when --apply is not set.",
    )
    parser.add_argument("--apply", action="store_true", help="Apply removals. Default is dry-run.")
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    tracked = _tracked_paths(root)
    candidates = _collect_candidates(root, tracked)

    mode = "APPLY" if args.apply else "DRY-RUN"
    print(f"[{mode}] root={root}")
    if not candidates:
        print("No local cleanup candidates found.")
        return 0

    for candidate in candidates:
        rel = candidate.resolve().relative_to(root).as_posix()
        kind = "dir" if candidate.is_dir() else "file"
        print(f"{kind}: {rel}")
        if args.apply:
            _remove_path(candidate)

    print(f"Total candidates: {len(candidates)}")
    if not args.apply:
        print("No changes applied. Re-run with --apply to remove candidates.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
