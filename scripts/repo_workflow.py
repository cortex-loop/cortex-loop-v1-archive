#!/usr/bin/env python3
from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

import clean_local_artifacts

ROOT_ENV_VAR = "CORTEX_REPO_WORKFLOW_ROOT"
DEFAULT_ROOT = Path(__file__).resolve().parents[1]
ALLOWED_BRANCH_PREFIXES = ("codex/", "claude/", "maint/")
MANAGED_SESSION_AGENTS = ("codex", "claude", "maint")
ALLOWED_SCOPES = ("repo", "docs", "kernel", "adapter", "pack", "eval", "tests", "build", "release")
BANNED_SUBJECT_TOKENS = ("scrubbed", "final polish", "quick fix", "temp", "wip", "public-ready")
ALLOWED_PERSISTENT_IGNORED_ROOTS = frozenset({".venv", ".cortex"})
PHASES = ("hygiene", "test-lint", "package")
MANAGED_SESSION_BRANCH_RE = re.compile(
    r"^(codex|claude|maint)/(?P<stamp>\d{8}-\d{6})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)$"
)


def _root() -> Path:
    configured = os.environ.get(ROOT_ENV_VAR)
    if configured:
        return Path(configured).resolve()
    return DEFAULT_ROOT


def validate_branch_name(branch: str, *, allow_main: bool = True) -> str | None:
    normalized = branch.strip()
    if not normalized:
        return "Branch name is empty."
    if allow_main and normalized == "main":
        return None
    if any(normalized.startswith(prefix) and normalized != prefix for prefix in ALLOWED_BRANCH_PREFIXES):
        return None
    allowed = ", ".join(("main", *ALLOWED_BRANCH_PREFIXES)) if allow_main else ", ".join(ALLOWED_BRANCH_PREFIXES)
    return f"Branch '{normalized}' is not allowed. Use one of: {allowed}"


def is_managed_session_branch(branch: str) -> bool:
    return MANAGED_SESSION_BRANCH_RE.fullmatch(branch.strip()) is not None


def validate_finalize_branch(branch: str) -> str | None:
    error = validate_branch_name(branch, allow_main=False)
    if error is not None:
        return error
    if is_managed_session_branch(branch):
        return (
            f"Current branch '{branch}' is a managed session branch. "
            "Use close-session for branches created by start-session. "
            "Use finalize only for explicit non-session review/manual branches."
        )
    return None


def validate_commit_subject(subject: str) -> str | None:
    first_line = subject.strip().splitlines()[0].strip() if subject.strip() else ""
    if not first_line:
        return "Commit subject is empty."
    if ": " not in first_line:
        return "Commit subject must use '<scope>: <end-state summary>'."
    scope, summary = first_line.split(": ", 1)
    if scope not in ALLOWED_SCOPES:
        return f"Commit scope '{scope}' is not allowed."
    if not summary.strip():
        return "Commit summary is empty."
    lowered = first_line.lower()
    for token in BANNED_SUBJECT_TOKENS:
        if token in lowered:
            return f"Commit subject contains banned narration: '{token}'."
    return None


def _normalize_slug(raw: str | None) -> str:
    normalized = re.sub(r"[^a-z0-9]+", "-", (raw or "session").strip().lower()).strip("-")
    return normalized or "session"


def _session_timestamp() -> str:
    return dt.datetime.now().strftime("%Y%m%d-%H%M%S")


def _session_branch_name(agent: str, slug: str | None) -> str:
    return f"{agent}/{_session_timestamp()}-{_normalize_slug(slug)}"


def _run(cmd: list[str], *, cwd: Path | None = None) -> None:
    run_cwd = cwd or _root()
    proc = subprocess.run(cmd, cwd=run_cwd, check=False)
    if proc.returncode != 0:
        raise SystemExit(proc.returncode)


def _capture(cmd: list[str], *, cwd: Path | None = None) -> str:
    run_cwd = cwd or _root()
    proc = subprocess.run(cmd, cwd=run_cwd, capture_output=True, text=True, check=True)
    return proc.stdout


def _current_branch() -> str:
    # Test harnesses pin a temporary repo root via ROOT_ENV_VAR; in that mode the
    # checked-out branch of the temp repo is authoritative, not the outer CI env.
    if os.environ.get(ROOT_ENV_VAR):
        return _capture(["git", "branch", "--show-current"]).strip()
    for env_var in ("GITHUB_HEAD_REF", "GITHUB_REF_NAME"):
        value = str(os.environ.get(env_var) or "").strip()
        if value:
            return value
    return _capture(["git", "branch", "--show-current"]).strip()


def _tracked_status_lines() -> list[str]:
    output = _capture(["git", "status", "--porcelain=1"])
    return [line for line in output.splitlines() if line and not line.startswith("!! ")]


def _ignored_status_lines() -> list[str]:
    output = _capture(["git", "status", "--ignored", "--porcelain=1"])
    return [line[3:].strip() for line in output.splitlines() if line.startswith("!! ")]


def _disallowed_ignored_entries() -> list[str]:
    root = _root()
    tracked = clean_local_artifacts._tracked_paths(root)
    offenders: list[str] = []
    for rel in _ignored_status_lines():
        rel_root = rel.split("/", 1)[0]
        if rel_root in ALLOWED_PERSISTENT_IGNORED_ROOTS:
            continue
        path = (root / rel) if rel else root
        if path.exists() and clean_local_artifacts._is_tracked_path(root, path, tracked):
            continue
        offenders.append(rel)
    return sorted(set(offenders))


def _cleanup_candidates() -> list[Path]:
    root = _root()
    tracked = clean_local_artifacts._tracked_paths(root)
    return clean_local_artifacts._collect_candidates(root, tracked)


def _apply_cleanup() -> None:
    for candidate in _cleanup_candidates():
        clean_local_artifacts._remove_path(candidate)


def _ensure_clean_tree() -> None:
    lines = _tracked_status_lines()
    if lines:
        joined = "\n".join(lines)
        raise SystemExit(f"Working tree is not clean:\n{joined}")


def _ensure_disallowed_ignored_roots_absent() -> None:
    offenders = _disallowed_ignored_entries()
    if offenders:
        joined = "\n".join(offenders)
        raise SystemExit(f"Disallowed ignored artifacts are present:\n{joined}")


def _branch_merged_into_main(branch: str) -> bool:
    proc = subprocess.run(["git", "merge-base", "--is-ancestor", branch, "main"], cwd=_root(), check=False)
    return proc.returncode == 0


def _phase_commands(phase: str) -> list[list[str]]:
    if phase == "hygiene":
        return [
            [
                sys.executable,
                "-m",
                "pytest",
                "-q",
                "tests/test_docs_hygiene.py",
                "tests/test_repo_hygiene.py",
                "tests/test_workflow_contract.py",
            ]
        ]
    if phase == "test-lint":
        return [
            [sys.executable, "-m", "pytest", "-q"],
            [sys.executable, "-m", "ruff", "check", "cortex", "cortex_ops_cli", "eval/study", "tests", "scripts"],
        ]
    if phase == "package":
        return [[sys.executable, "-m", "build", "--no-isolation"]]
    raise SystemExit(f"Unsupported check phase: {phase}")


def _run_phase(phase: str) -> None:
    print(f"[repo_workflow] phase={phase}")
    for cmd in _phase_commands(phase):
        _run(cmd)
    if phase == "package":
        artifacts = sorted((_root() / "dist").glob("*"))
        if not artifacts:
            raise SystemExit("Package phase completed without producing dist artifacts.")
        _run([sys.executable, "-m", "twine", "check", *(str(path) for path in artifacts)])


def _run_check_phases(phases: list[str]) -> None:
    for phase in phases:
        _run_phase(phase)


def _commit_has_staged_changes() -> bool:
    proc = subprocess.run(["git", "diff", "--cached", "--quiet"], cwd=_root(), check=False)
    return proc.returncode == 1


def _write_hook_config(path: Path) -> None:
    path.chmod(path.stat().st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


def _switch_to_main() -> None:
    _run(["git", "switch", "main"])


def _delete_branch(branch: str) -> None:
    _run(["git", "branch", "-d", branch])


def _finalize_current_branch(message: str, body_file: str | None) -> str | None:
    _apply_cleanup()
    _run(["git", "add", "-A"])
    if not _commit_has_staged_changes():
        _apply_cleanup()
        _ensure_disallowed_ignored_roots_absent()
        _ensure_clean_tree()
        return None

    try:
        _run_check_phases(list(PHASES))
    finally:
        _apply_cleanup()

    _run(["git", "add", "-A"])
    if not _commit_has_staged_changes():
        _ensure_disallowed_ignored_roots_absent()
        _ensure_clean_tree()
        return None

    commit_cmd = ["git", "commit", "-m", message]
    if body_file is not None:
        body = Path(body_file).read_text(encoding="utf-8").strip()
        if body:
            commit_cmd.extend(["-m", body])
    _run(commit_cmd)

    _apply_cleanup()
    _ensure_disallowed_ignored_roots_absent()
    _ensure_clean_tree()
    return _capture(["git", "rev-parse", "HEAD"]).strip()


def _land_session_branch(branch: str) -> str:
    _switch_to_main()
    proc = subprocess.run(
        ["git", "merge", "--ff-only", branch],
        cwd=_root(),
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        _run(["git", "switch", branch])
        detail = (proc.stderr or proc.stdout).strip()
        suffix = f"\n{detail}" if detail else ""
        raise SystemExit(
            f"Unable to fast-forward main from session branch '{branch}'. "
            f"main moved since the session started; resolve the divergence manually and retry close-session.{suffix}"
        )
    _delete_branch(branch)
    return _capture(["git", "rev-parse", "main"]).strip()


def cmd_install_hooks() -> int:
    root = _root()
    hooks = [root / ".githooks" / "commit-msg", root / ".githooks" / "pre-push"]
    missing = [str(path.relative_to(root)) for path in hooks if not path.exists()]
    if missing:
        raise SystemExit("Missing hook files:\n" + "\n".join(missing))
    for hook in hooks:
        _write_hook_config(hook)
    _run(["git", "config", "core.hooksPath", ".githooks"])
    print("Installed core.hooksPath=.githooks")
    return 0


def cmd_start_session(agent: str, slug: str | None) -> int:
    branch = _current_branch()
    _apply_cleanup()
    _ensure_clean_tree()
    _ensure_disallowed_ignored_roots_absent()

    next_branch = _session_branch_name(agent, slug)
    if branch == "main":
        _run(["git", "switch", "-c", next_branch])
        print(next_branch)
        return 0

    if is_managed_session_branch(branch):
        if not _branch_merged_into_main(branch):
            raise SystemExit(
                f"Current session branch '{branch}' is not merged into main. "
                "Run close-session or reconcile it manually before starting a new session."
            )
        _switch_to_main()
        _delete_branch(branch)
        _run(["git", "switch", "-c", next_branch])
        print(next_branch)
        return 0

    raise SystemExit(
        f"Current branch '{branch}' is not an auto-managed session branch. "
        "Finish or reconcile it manually before starting a new session."
    )


def cmd_lint_commit_msg(path: str) -> int:
    message_file = Path(path)
    raw_lines = message_file.read_text(encoding="utf-8").splitlines()
    subject = ""
    for line in raw_lines:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        subject = stripped
        break
    error = validate_commit_subject(subject)
    if error is None:
        return 0
    print(error, file=sys.stderr)
    return 1


def cmd_check(phases: list[str]) -> int:
    branch = _current_branch()
    error = validate_branch_name(branch, allow_main=True)
    if error is not None:
        raise SystemExit(error)
    _apply_cleanup()
    _ensure_clean_tree()
    _ensure_disallowed_ignored_roots_absent()
    _run_check_phases(phases)
    _apply_cleanup()
    _ensure_disallowed_ignored_roots_absent()
    _ensure_clean_tree()
    print(f"repo workflow check passed on {branch}")
    return 0


def cmd_finalize(message: str, body_file: str | None) -> int:
    branch = _current_branch()
    error = validate_finalize_branch(branch)
    if error is not None:
        raise SystemExit(error)
    subject_error = validate_commit_subject(message)
    if subject_error is not None:
        raise SystemExit(subject_error)
    commit_hash = _finalize_current_branch(message, body_file)
    if commit_hash is None:
        print("no-op clean tree")
        return 0
    print(f"{branch} {commit_hash}")
    return 0


def cmd_close_session(message: str, body_file: str | None) -> int:
    branch = _current_branch()
    if not is_managed_session_branch(branch):
        raise SystemExit(
            f"Current branch '{branch}' is not a managed session branch. "
            "Use close-session only for branches created by start-session."
        )
    subject_error = validate_commit_subject(message)
    if subject_error is not None:
        raise SystemExit(subject_error)

    _apply_cleanup()
    _ensure_disallowed_ignored_roots_absent()

    commit_hash: str | None = None
    if _tracked_status_lines():
        commit_hash = _finalize_current_branch(message, body_file)
    else:
        _ensure_clean_tree()

    if _branch_merged_into_main(branch):
        _switch_to_main()
        _delete_branch(branch)
        if commit_hash is None:
            print("no-op clean tree")
        else:
            print(f"main {commit_hash}")
        return 0

    landed_hash = _land_session_branch(branch)
    print(f"main {landed_hash}")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Repo workflow helpers.")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("install-hooks", help="Install repo-local git hooks.")

    start_parser = subparsers.add_parser("start-session", help="Create a fresh managed session branch.")
    start_parser.add_argument("--agent", choices=MANAGED_SESSION_AGENTS, required=True, help="Session branch prefix.")
    start_parser.add_argument("--slug", help="Optional short slug for the session branch name.")

    lint_parser = subparsers.add_parser("lint-commit-msg", help="Validate a commit message file.")
    lint_parser.add_argument("path", help="Path to commit message file.")

    check_parser = subparsers.add_parser("check", help="Run repo verification on a clean tree.")
    check_parser.add_argument(
        "--phase",
        action="append",
        choices=PHASES,
        help="Restrict check to one or more phases. Defaults to all phases.",
    )

    finalize_parser = subparsers.add_parser("finalize", help="Verify and commit the current session.")
    finalize_parser.add_argument("--message", required=True, help="Commit subject in '<scope>: <end-state summary>' form.")
    finalize_parser.add_argument("--body-file", help="Optional path to a commit body file.")

    close_parser = subparsers.add_parser("close-session", help="Verify, land, and delete a managed session branch.")
    close_parser.add_argument("--message", required=True, help="Commit subject in '<scope>: <end-state summary>' form.")
    close_parser.add_argument("--body-file", help="Optional path to a commit body file.")

    args = parser.parse_args(argv)

    if args.command == "install-hooks":
        return cmd_install_hooks()
    if args.command == "start-session":
        return cmd_start_session(args.agent, args.slug)
    if args.command == "lint-commit-msg":
        return cmd_lint_commit_msg(args.path)
    if args.command == "check":
        return cmd_check(args.phase or list(PHASES))
    if args.command == "finalize":
        return cmd_finalize(args.message, args.body_file)
    if args.command == "close-session":
        return cmd_close_session(args.message, args.body_file)
    raise SystemExit(f"Unhandled command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
