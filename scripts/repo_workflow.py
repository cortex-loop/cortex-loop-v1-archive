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
ALLOWED_BRANCH_PREFIXES = ("codex/", "claude/", "maint/", "review/")
MANAGED_SESSION_AGENTS = ("codex", "claude", "maint")
ALLOWED_SCOPES = ("repo", "docs", "kernel", "adapter", "pack", "eval", "tests", "build", "release")
BANNED_SUBJECT_TOKENS = ("scrubbed", "final polish", "quick fix", "temp", "wip", "public-ready")
ALLOWED_PERSISTENT_IGNORED_ROOTS = frozenset({".venv", ".cortex"})
PHASES = ("hygiene", "test-lint", "package")
CANONICAL_REPO_SLUG = "cortex-loop/cortex-loop"
HOST_SENSITIVE_LATENCY_TEST = "tests/test_runtime_latency_regression.py"
MANAGED_SESSION_BRANCH_RE = re.compile(
    r"^(codex|claude|maint)/(?P<stamp>\d{8}-\d{6})-(?P<slug>[a-z0-9]+(?:-[a-z0-9]+)*)$"
)
CANONICAL_ORIGIN_PATTERNS = (
    re.compile(r"^git@github\.com:(?P<slug>[^/\s]+/[^/\s]+?)(?:\.git)?/?$"),
    re.compile(r"^https://github\.com/(?P<slug>[^/\s]+/[^/\s]+?)(?:\.git)?/?$"),
    re.compile(r"^ssh://git@github\.com/(?P<slug>[^/\s]+/[^/\s]+?)(?:\.git)?/?$"),
)
PUBLIC_AUTHOR_NAME_KEY = "cortex.publicauthorname"
PUBLIC_AUTHOR_EMAIL_KEY = "cortex.publicauthoremail"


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


def _capture_optional(cmd: list[str], *, cwd: Path | None = None) -> str | None:
    run_cwd = cwd or _root()
    proc = subprocess.run(cmd, cwd=run_cwd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return None
    return proc.stdout.strip() or None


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


def _origin_url() -> str | None:
    return _capture_optional(["git", "remote", "get-url", "origin"])


def _repo_slug_from_remote(url: str | None) -> str | None:
    if not url:
        return None
    for pattern in CANONICAL_ORIGIN_PATTERNS:
        match = pattern.fullmatch(url.strip())
        if match is not None:
            return match.group("slug")
    return None


def _canonical_origin_error() -> str | None:
    origin = _origin_url()
    if origin is None:
        return (
            "Remote `origin` is not configured. Use a fresh clone of "
            f"`github.com/{CANONICAL_REPO_SLUG}` or repoint this clone before starting a managed session."
        )
    slug = _repo_slug_from_remote(origin)
    if slug == CANONICAL_REPO_SLUG:
        return None
    return (
        f"Remote `origin` points at '{origin}', not the canonical repo `github.com/{CANONICAL_REPO_SLUG}`. "
        "Use a fresh org clone or rename the archive remote and point `origin` at the canonical repo."
    )


def _ensure_canonical_origin() -> None:
    error = _canonical_origin_error()
    if error is not None:
        raise SystemExit(error)


def _git_config_get(key: str, *, local_only: bool = False) -> str | None:
    cmd = ["git", "config"]
    if local_only:
        cmd.append("--local")
    cmd.append(key)
    return _capture_optional(cmd)


def _current_git_identity() -> tuple[str | None, str | None]:
    return _git_config_get("user.name"), _git_config_get("user.email")


def _configured_public_identity() -> tuple[str | None, str | None]:
    return (
        _git_config_get(PUBLIC_AUTHOR_NAME_KEY, local_only=True),
        _git_config_get(PUBLIC_AUTHOR_EMAIL_KEY, local_only=True),
    )


def _configure_clone_identity(name: str, email: str) -> tuple[str, str]:
    normalized_name = name.strip()
    normalized_email = email.strip()
    if not normalized_name:
        raise SystemExit("Public author name must not be empty.")
    if not normalized_email or "@" not in normalized_email or any(ch.isspace() for ch in normalized_email):
        raise SystemExit("Public author email must be a single public-safe email address.")
    _run(["git", "config", "--local", "user.name", normalized_name])
    _run(["git", "config", "--local", "user.email", normalized_email])
    _run(["git", "config", "--local", PUBLIC_AUTHOR_NAME_KEY, normalized_name])
    _run(["git", "config", "--local", PUBLIC_AUTHOR_EMAIL_KEY, normalized_email])
    return normalized_name, normalized_email


def _public_identity_error() -> str | None:
    if _repo_slug_from_remote(_origin_url()) != CANONICAL_REPO_SLUG:
        return None
    configured_name, configured_email = _configured_public_identity()
    if not configured_name or not configured_email:
        return (
            "Canonical org clones require an explicit public-safe git author identity. "
            "For the canonical maintainer setup in this repo, run "
            "`python scripts/repo_workflow.py configure-clone --name howaeri --email 32343362+howaeri@users.noreply.github.com`. "
            "Other contributors should configure their own public-safe GitHub identity once per clone before starting managed sessions "
            "or pushing review branches."
        )
    current_name, current_email = _current_git_identity()
    if current_name == configured_name and current_email == configured_email:
        return None
    current_display = f"{current_name or '(unset)'} <{current_email or '(unset)'}>"
    expected_display = f"{configured_name} <{configured_email}>"
    return (
        f"Current git author identity is {current_display}, but this clone is configured for {expected_display}. "
        f"Run `python scripts/repo_workflow.py configure-clone --name \"{configured_name}\" --email \"{configured_email}\"` "
        "or update the repo-local git config before continuing."
    )


def _ensure_public_identity() -> None:
    error = _public_identity_error()
    if error is not None:
        raise SystemExit(error)


def _fetch_origin() -> None:
    _run(["git", "fetch", "origin"])


def _origin_main_exists() -> bool:
    proc = subprocess.run(["git", "rev-parse", "--verify", "origin/main"], cwd=_root(), check=False)
    return proc.returncode == 0


def _main_upstream() -> str | None:
    return _capture_optional(["git", "rev-parse", "--abbrev-ref", "--symbolic-full-name", "main@{upstream}"])


def _set_main_upstream() -> None:
    _run(["git", "branch", "--set-upstream-to", "origin/main", "main"])


def _main_origin_state() -> str:
    if _main_upstream() != "origin/main":
        return "missing-upstream"
    if not _origin_main_exists():
        return "missing-upstream"
    counts = _capture(["git", "rev-list", "--left-right", "--count", "main...origin/main"]).strip()
    ahead, behind = (int(token) for token in counts.split())
    if ahead == 0 and behind == 0:
        return "synced"
    if ahead == 0:
        return "behind"
    if behind == 0:
        return "ahead"
    return "diverged"


def _sync_guidance(state: str) -> str:
    if state == "missing-upstream":
        return (
            "Local `main` must track `origin/main` before starting a managed session. "
            "Run `python scripts/repo_workflow.py sync-main` and retry."
        )
    if state == "behind":
        return "Local `main` is behind `origin/main`. Run `python scripts/repo_workflow.py sync-main` and retry."
    if state == "ahead":
        return (
            "Local `main` is ahead of `origin/main`. Publish the landed commit under a review branch or, after the PR "
            "merges or you intentionally discard local unpublished history, run "
            "`python scripts/repo_workflow.py sync-main --adopt-origin`."
        )
    if state == "diverged":
        return (
            "Local `main` diverges from `origin/main`. Reconcile the review branch or, after the merged PR is authoritative, "
            "run `python scripts/repo_workflow.py sync-main --adopt-origin`."
        )
    raise SystemExit(f"Unsupported main/origin state: {state}")


def _ensure_startable_main() -> None:
    _ensure_canonical_origin()
    _fetch_origin()
    state = _main_origin_state()
    if state != "synced":
        raise SystemExit(_sync_guidance(state))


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
            [sys.executable, "-m", "pytest", "-q", f"--ignore={HOST_SENSITIVE_LATENCY_TEST}"],
            [sys.executable, "-m", "ruff", "check", "cortex", "cortex_ops_cli", "eval/study", "tests", "scripts"],
        ]
    if phase == "package":
        return [[sys.executable, "-m", "build", "--no-isolation"]]
    raise SystemExit(f"Unsupported check phase: {phase}")


def _advisory_phase_commands(phase: str) -> list[list[str]]:
    if phase == "test-lint":
        return [[sys.executable, "-m", "pytest", "-q", HOST_SENSITIVE_LATENCY_TEST]]
    return []


def _run_advisory(cmd: list[str], *, cwd: Path | None = None) -> None:
    run_cwd = cwd or _root()
    proc = subprocess.run(cmd, cwd=run_cwd, check=False)
    if proc.returncode == 0:
        return
    rendered = " ".join(cmd)
    print(
        "[repo_workflow] advisory: host-sensitive latency suite failed and did not block verification: "
        f"{rendered}",
        file=sys.stderr,
    )


def _run_phase(phase: str) -> None:
    print(f"[repo_workflow] phase={phase}")
    for cmd in _phase_commands(phase):
        _run(cmd)
    for cmd in _advisory_phase_commands(phase):
        _run_advisory(cmd)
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
    hooks = [root / ".githooks" / "commit-msg", root / ".githooks" / "pre-commit", root / ".githooks" / "pre-push"]
    missing = [str(path.relative_to(root)) for path in hooks if not path.exists()]
    if missing:
        raise SystemExit("Missing hook files:\n" + "\n".join(missing))
    for hook in hooks:
        _write_hook_config(hook)
    _run(["git", "config", "core.hooksPath", ".githooks"])
    print("Installed core.hooksPath=.githooks")
    return 0


def cmd_configure_clone(name: str, email: str) -> int:
    _ensure_canonical_origin()
    configured_name, configured_email = _configure_clone_identity(name, email)
    print(f"configured clone public author {configured_name} <{configured_email}>")
    return 0


def cmd_check_author() -> int:
    _ensure_public_identity()
    name, email = _current_git_identity()
    print(f"public author ok {name} <{email}>")
    return 0


def cmd_start_session(agent: str, slug: str | None) -> int:
    branch = _current_branch()
    _apply_cleanup()
    _ensure_clean_tree()
    _ensure_disallowed_ignored_roots_absent()
    _ensure_public_identity()

    next_branch = _session_branch_name(agent, slug)
    if branch == "main":
        _ensure_startable_main()
        _run(["git", "switch", "-c", next_branch])
        print(next_branch)
        return 0

    if is_managed_session_branch(branch):
        if not _branch_merged_into_main(branch):
            raise SystemExit(
                f"Current session branch '{branch}' is not merged into main. "
                "Run close-session or reconcile it manually before starting a new session."
            )
        _ensure_startable_main()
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


def cmd_sync_main(adopt_origin: bool) -> int:
    _apply_cleanup()
    _ensure_clean_tree()
    _ensure_disallowed_ignored_roots_absent()
    _ensure_canonical_origin()
    _fetch_origin()
    if not _origin_main_exists():
        raise SystemExit(
            "Remote `origin/main` does not exist. Confirm that `origin` points at the canonical repo and that `main` has been fetched."
        )
    if _current_branch() != "main":
        _switch_to_main()
    if _main_upstream() != "origin/main":
        _set_main_upstream()
    state = _main_origin_state()
    if state == "synced":
        head = _capture(["git", "rev-parse", "main"]).strip()
        print(f"main synced {head}")
        return 0
    if adopt_origin:
        _run(["git", "reset", "--hard", "origin/main"])
        head = _capture(["git", "rev-parse", "main"]).strip()
        print(f"main adopted {head}")
        return 0
    if state == "behind":
        _run(["git", "merge", "--ff-only", "origin/main"])
        head = _capture(["git", "rev-parse", "main"]).strip()
        print(f"main fast-forwarded {head}")
        return 0
    raise SystemExit(_sync_guidance(state))


def cmd_finalize(message: str, body_file: str | None) -> int:
    branch = _current_branch()
    error = validate_finalize_branch(branch)
    if error is not None:
        raise SystemExit(error)
    subject_error = validate_commit_subject(message)
    if subject_error is not None:
        raise SystemExit(subject_error)
    _ensure_public_identity()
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
    _ensure_public_identity()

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

    configure_parser = subparsers.add_parser(
        "configure-clone",
        help="Set the repo-local public-safe git author identity for this canonical clone.",
    )
    configure_parser.add_argument("--name", required=True, help="Public-safe git author name for this clone.")
    configure_parser.add_argument("--email", required=True, help="Public-safe git author email for this clone.")

    start_parser = subparsers.add_parser("start-session", help="Create a fresh managed session branch.")
    start_parser.add_argument("--agent", choices=MANAGED_SESSION_AGENTS, required=True, help="Session branch prefix.")
    start_parser.add_argument("--slug", help="Optional short slug for the session branch name.")

    subparsers.add_parser("check-author", help="Verify the configured public-safe git author identity for this clone.")

    lint_parser = subparsers.add_parser("lint-commit-msg", help="Validate a commit message file.")
    lint_parser.add_argument("path", help="Path to commit message file.")

    check_parser = subparsers.add_parser("check", help="Run repo verification on a clean tree.")
    check_parser.add_argument(
        "--phase",
        action="append",
        choices=PHASES,
        help="Restrict check to one or more phases. Defaults to all phases.",
    )

    sync_parser = subparsers.add_parser("sync-main", help="Reconcile local main with origin/main.")
    sync_parser.add_argument(
        "--adopt-origin",
        action="store_true",
        help="Reset local main to origin/main after a merged PR or deliberate abandonment of local unpublished main history.",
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
    if args.command == "configure-clone":
        return cmd_configure_clone(args.name, args.email)
    if args.command == "start-session":
        return cmd_start_session(args.agent, args.slug)
    if args.command == "check-author":
        return cmd_check_author()
    if args.command == "lint-commit-msg":
        return cmd_lint_commit_msg(args.path)
    if args.command == "check":
        return cmd_check(args.phase or list(PHASES))
    if args.command == "sync-main":
        return cmd_sync_main(args.adopt_origin)
    if args.command == "finalize":
        return cmd_finalize(args.message, args.body_file)
    if args.command == "close-session":
        return cmd_close_session(args.message, args.body_file)
    raise SystemExit(f"Unhandled command: {args.command}")


if __name__ == "__main__":
    raise SystemExit(main())
