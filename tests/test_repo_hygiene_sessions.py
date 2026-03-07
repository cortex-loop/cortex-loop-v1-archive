from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _load_repo_hygiene_module():
    script = ROOT / "scripts" / "repo_workflow.py"
    sys.path.insert(0, str(script.parent))
    spec = importlib.util.spec_from_file_location("repo_workflow", script)
    assert spec is not None
    assert spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _git(repo: Path, *args: str) -> None:
    subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)


def _git_output(repo: Path, *args: str) -> str:
    run = subprocess.run(["git", *args], cwd=repo, check=True, capture_output=True, text=True)
    return run.stdout.strip()


def _prepare_repo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch):
    remote = tmp_path / "origin.git"
    subprocess.run(["git", "init", "--bare", str(remote)], check=True, capture_output=True, text=True)

    repo = tmp_path / "repo"
    repo.mkdir()
    _git(repo, "init", "-b", "main")
    _git(repo, "config", "user.name", "Cortex Test")
    _git(repo, "config", "user.email", "cortex@example.com")
    (repo / "README.md").write_text("base\n", encoding="utf-8")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-m", "repo: initialize temp repo")
    _git(repo, "remote", "add", "origin", remote.as_uri())
    _git(repo, "push", "-u", "origin", "main")
    subprocess.run(
        ["git", f"--git-dir={remote}", "symbolic-ref", "HEAD", "refs/heads/main"],
        check=True,
        capture_output=True,
        text=True,
    )

    module = _load_repo_hygiene_module()
    monkeypatch.setenv(module.ROOT_ENV_VAR, str(repo))
    return repo, remote, module


def _set_public_identity(repo: Path) -> None:
    _git(repo, "config", "--local", "cortex.publicauthorname", "Cortex Test")
    _git(repo, "config", "--local", "cortex.publicauthoremail", "cortex@example.com")


def _allow_noncanonical_origin(monkeypatch: pytest.MonkeyPatch, module) -> None:
    monkeypatch.setattr(module, "_ensure_canonical_origin", lambda: None)


def _make_remote_commit(remote: Path, tmp_path: Path, filename: str, contents: str, message: str) -> None:
    worktree = tmp_path / f"remote-{filename.replace('.', '-')}"
    subprocess.run(["git", "clone", remote.as_uri(), str(worktree)], check=True, capture_output=True, text=True)
    _git(worktree, "config", "user.name", "Remote Test")
    _git(worktree, "config", "user.email", "remote@example.com")
    (worktree / filename).write_text(contents, encoding="utf-8")
    _git(worktree, "add", filename)
    _git(worktree, "commit", "-m", message)
    _git(worktree, "push", "origin", "main")


def test_start_session_from_clean_main_creates_managed_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-123456")

    module.cmd_start_session("codex", "Testing Session")

    assert _git_output(repo, "branch", "--show-current") == "codex/20260306-123456-testing-session"
    assert capsys.readouterr().out.strip() == "codex/20260306-123456-testing-session"


def test_start_session_refuses_dirty_tree(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    (repo / "README.md").write_text("dirty\n", encoding="utf-8")

    with pytest.raises(SystemExit, match="Working tree is not clean"):
        module.cmd_start_session("codex", None)

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_start_session_refuses_unmerged_non_main_branch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _git(repo, "switch", "-c", "maint/manual-work")
    (repo / "manual.txt").write_text("manual\n", encoding="utf-8")
    _git(repo, "add", "manual.txt")
    _git(repo, "commit", "-m", "docs: record manual work")

    with pytest.raises(SystemExit, match="Finish or reconcile it manually"):
        module.cmd_start_session("codex", "new-session")

    assert _git_output(repo, "branch", "--show-current") == "maint/manual-work"


def test_start_session_replaces_clean_merged_managed_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-000001")
    module.cmd_start_session("codex", "old")
    old_branch = _git_output(repo, "branch", "--show-current")
    _git(repo, "switch", "main")
    _git(repo, "switch", old_branch)

    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-123456")
    module.cmd_start_session("codex", "new")

    assert _git_output(repo, "branch", "--show-current") == "codex/20260306-123456-new"
    assert _git_output(repo, "branch", "--list", old_branch) == ""


def test_start_session_refuses_noncanonical_origin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)

    with pytest.raises(SystemExit, match="not the canonical repo"):
        module.cmd_start_session("codex", "wrong-origin")

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_check_author_refuses_when_canonical_clone_identity_is_not_configured(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    _repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    monkeypatch.setattr(module, "_origin_url", lambda: "https://github.com/cortex-loop/cortex-loop.git")

    with pytest.raises(SystemExit, match="configure-clone"):
        module.cmd_check_author()


def test_check_author_refuses_when_current_identity_differs_from_configured_identity(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    monkeypatch.setattr(module, "_origin_url", lambda: "https://github.com/cortex-loop/cortex-loop.git")
    _set_public_identity(repo)
    _git(repo, "config", "user.name", "Wrong Name")

    with pytest.raises(SystemExit, match="configured for Cortex Test <cortex@example.com>"):
        module.cmd_check_author()


def test_configure_clone_sets_repo_local_public_identity(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    monkeypatch.setattr(module, "_origin_url", lambda: "https://github.com/cortex-loop/cortex-loop.git")
    _git(repo, "config", "user.name", "Wrong Name")
    _git(repo, "config", "user.email", "wrong@example.com")

    module.cmd_configure_clone("Public Name", "public@example.com")

    assert _git_output(repo, "config", "user.name") == "Public Name"
    assert _git_output(repo, "config", "user.email") == "public@example.com"
    assert _git_output(repo, "config", "--local", "cortex.publicauthorname") == "Public Name"
    assert _git_output(repo, "config", "--local", "cortex.publicauthoremail") == "public@example.com"
    assert capsys.readouterr().out.strip() == "configured clone public author Public Name <public@example.com>"


def test_start_session_refuses_when_canonical_public_identity_missing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    monkeypatch.setattr(module, "_origin_url", lambda: "https://github.com/cortex-loop/cortex-loop.git")
    monkeypatch.setattr(module, "_fetch_origin", lambda: None)
    monkeypatch.setattr(module, "_main_origin_state", lambda: "synced")

    with pytest.raises(SystemExit, match="configure-clone"):
        module.cmd_start_session("codex", "identity-missing")

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_start_session_refuses_when_main_is_behind_origin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    _make_remote_commit(remote, tmp_path, "remote.txt", "remote\n", "docs: remote update")

    with pytest.raises(SystemExit, match="sync-main"):
        module.cmd_start_session("codex", "behind")

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_start_session_refuses_when_main_is_ahead_of_origin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    (repo / "local.txt").write_text("local\n", encoding="utf-8")
    _git(repo, "add", "local.txt")
    _git(repo, "commit", "-m", "docs: local only change")

    with pytest.raises(SystemExit, match="sync-main --adopt-origin"):
        module.cmd_start_session("codex", "ahead")

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_start_session_refuses_when_main_diverges_from_origin(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    (repo / "local.txt").write_text("local\n", encoding="utf-8")
    _git(repo, "add", "local.txt")
    _git(repo, "commit", "-m", "docs: local only change")
    _make_remote_commit(remote, tmp_path, "remote.txt", "remote\n", "docs: remote update")

    with pytest.raises(SystemExit, match="sync-main --adopt-origin"):
        module.cmd_start_session("codex", "diverged")

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_start_session_refuses_when_main_has_no_upstream(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    _git(repo, "branch", "--unset-upstream", "main")

    with pytest.raises(SystemExit, match="sync-main"):
        module.cmd_start_session("codex", "no-upstream")

    assert _git_output(repo, "branch", "--show-current") == "main"


def test_close_session_with_no_changes_returns_to_main_and_deletes_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-123456")
    module.cmd_start_session("codex", "noop")
    branch = _git_output(repo, "branch", "--show-current")

    module.cmd_close_session("docs: no-op closeout", None)

    assert _git_output(repo, "branch", "--show-current") == "main"
    assert _git_output(repo, "branch", "--list", branch) == ""
    assert capsys.readouterr().out.strip().endswith("no-op clean tree")


def test_close_session_with_tracked_changes_commits_merges_and_deletes_branch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-123456")
    monkeypatch.setattr(module, "_run_check_phases", lambda _phases: None)
    module.cmd_start_session("codex", "tracked-changes")
    branch = _git_output(repo, "branch", "--show-current")
    (repo / "README.md").write_text("changed\n", encoding="utf-8")

    module.cmd_close_session("docs: tighten session wording", None)

    assert _git_output(repo, "branch", "--show-current") == "main"
    assert _git_output(repo, "branch", "--list", branch) == ""
    assert _git_output(repo, "log", "-1", "--pretty=%s") == "docs: tighten session wording"
    assert (repo / "README.md").read_text(encoding="utf-8") == "changed\n"


def test_close_session_lands_existing_clean_session_commit(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-123456")
    module.cmd_start_session("codex", "existing-commit")
    branch = _git_output(repo, "branch", "--show-current")
    (repo / "existing.txt").write_text("existing\n", encoding="utf-8")
    _git(repo, "add", "existing.txt")
    _git(repo, "commit", "-m", "docs: add existing session commit")

    module.cmd_close_session("docs: close existing session commit", None)

    assert _git_output(repo, "branch", "--show-current") == "main"
    assert _git_output(repo, "branch", "--list", branch) == ""
    assert _git_output(repo, "log", "-1", "--pretty=%s") == "docs: add existing session commit"


def test_close_session_aborts_safely_when_main_moves(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    monkeypatch.setattr(module, "_session_timestamp", lambda: "20260306-123456")
    module.cmd_start_session("codex", "diverged")
    branch = _git_output(repo, "branch", "--show-current")
    (repo / "session.txt").write_text("session-side\n", encoding="utf-8")
    _git(repo, "add", "session.txt")
    _git(repo, "commit", "-m", "docs: session side change")

    _git(repo, "switch", "main")
    (repo / "main.txt").write_text("main-side\n", encoding="utf-8")
    _git(repo, "add", "main.txt")
    _git(repo, "commit", "-m", "docs: main side change")
    main_head = _git_output(repo, "rev-parse", "main")
    _git(repo, "switch", branch)

    with pytest.raises(SystemExit, match="Unable to fast-forward main from session branch"):
        module.cmd_close_session("docs: close diverged session", None)

    assert _git_output(repo, "branch", "--show-current") == branch
    assert branch in _git_output(repo, "branch", "--list", branch)
    assert _git_output(repo, "rev-parse", "main") == main_head


def test_sync_main_no_ops_when_already_synced(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)

    module.cmd_sync_main(False)

    out = capsys.readouterr().out.strip()
    assert out.startswith("main synced ")
    assert _git_output(repo, "branch", "--show-current") == "main"


def test_sync_main_fast_forwards_when_behind(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    _make_remote_commit(remote, tmp_path, "remote.txt", "remote\n", "docs: remote update")

    module.cmd_sync_main(False)

    out = capsys.readouterr().out.strip()
    assert out.startswith("main fast-forwarded ")
    assert (repo / "remote.txt").read_text(encoding="utf-8") == "remote\n"


def test_sync_main_refuses_when_ahead_without_adopt_origin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, _remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    (repo / "local.txt").write_text("local\n", encoding="utf-8")
    _git(repo, "add", "local.txt")
    _git(repo, "commit", "-m", "docs: local only change")

    with pytest.raises(SystemExit, match="sync-main --adopt-origin"):
        module.cmd_sync_main(False)


def test_sync_main_refuses_when_diverged_without_adopt_origin(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    repo, remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    (repo / "local.txt").write_text("local\n", encoding="utf-8")
    _git(repo, "add", "local.txt")
    _git(repo, "commit", "-m", "docs: local only change")
    _make_remote_commit(remote, tmp_path, "remote.txt", "remote\n", "docs: remote update")

    with pytest.raises(SystemExit, match="sync-main --adopt-origin"):
        module.cmd_sync_main(False)


def test_sync_main_adopt_origin_resets_local_main_only_on_clean_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    repo, remote, module = _prepare_repo(tmp_path, monkeypatch)
    _allow_noncanonical_origin(monkeypatch, module)
    (repo / "local.txt").write_text("local\n", encoding="utf-8")
    _git(repo, "add", "local.txt")
    _git(repo, "commit", "-m", "docs: local only change")
    _make_remote_commit(remote, tmp_path, "remote.txt", "remote\n", "docs: remote update")

    module.cmd_sync_main(True)

    out = capsys.readouterr().out.strip()
    assert out.startswith("main adopted ")
    assert not (repo / "local.txt").exists()
    assert (repo / "remote.txt").read_text(encoding="utf-8") == "remote\n"

    (repo / "README.md").write_text("dirty\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="Working tree is not clean"):
        module.cmd_sync_main(True)
