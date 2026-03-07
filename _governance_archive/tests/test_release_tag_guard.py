from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
SCRIPT = REPO_ROOT / "tools" / "release_tag_guard.py"


def _git(cwd: Path, *args: str) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    return result


def _init_local_and_remote(tmp_path: Path) -> tuple[Path, str]:
    remote = tmp_path / "remote.git"
    _git(tmp_path, "init", "--bare", str(remote))
    repo = tmp_path / "repo"
    _git(tmp_path, "init", str(repo))
    _git(repo, "config", "user.name", "test-user")
    _git(repo, "config", "user.email", "test-user@example.com")
    (repo / "README.md").write_text("seed\n", encoding="utf-8")
    _git(repo, "add", "README.md")
    _git(repo, "commit", "-m", "seed")
    _git(repo, "remote", "add", "origin", str(remote))
    _git(repo, "push", "-u", "origin", "HEAD:main")
    head = _git(repo, "rev-parse", "HEAD").stdout.strip()
    return repo, head


def _new_commit(repo: Path, name: str, content: str) -> str:
    (repo / name).write_text(content, encoding="utf-8")
    _git(repo, "add", name)
    _git(repo, "commit", "-m", f"add {name}")
    return _git(repo, "rev-parse", "HEAD").stdout.strip()


def _run_guard(repo: Path, *, tag: str, target_commit: str) -> tuple[int, dict[str, object]]:
    result = subprocess.run(
        [
            sys.executable,
            str(SCRIPT),
            "--tag",
            tag,
            "--target-commit",
            target_commit,
            "--remote",
            "origin",
            "--json",
        ],
        cwd=repo,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.stdout.strip(), result.stderr
    payload = json.loads(result.stdout)
    return result.returncode, payload


def test_release_tag_guard_create_required_when_local_and_remote_tag_missing(tmp_path: Path) -> None:
    repo, head = _init_local_and_remote(tmp_path)
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=head)
    assert code == 0
    assert payload == {
        "decision": "create_required",
        "local_target": None,
        "remote_target": None,
        "target_commit": head,
    }


def test_release_tag_guard_already_correct_when_local_tag_matches_and_remote_missing(
    tmp_path: Path,
) -> None:
    repo, head = _init_local_and_remote(tmp_path)
    _git(repo, "tag", "-a", "v0.1.0-alpha.1", head, "-m", "v0.1.0-alpha.1")
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=head)
    assert code == 0
    assert payload["decision"] == "already_correct"
    assert payload["local_target"] == head
    assert payload["remote_target"] is None


def test_release_tag_guard_already_correct_when_local_and_remote_tags_match(tmp_path: Path) -> None:
    repo, head = _init_local_and_remote(tmp_path)
    _git(repo, "tag", "-a", "v0.1.0-alpha.1", head, "-m", "v0.1.0-alpha.1")
    _git(repo, "push", "origin", "refs/tags/v0.1.0-alpha.1")
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=head)
    assert code == 0
    assert payload["decision"] == "already_correct"
    assert payload["local_target"] == head
    assert payload["remote_target"] == head


def test_release_tag_guard_fails_when_local_tag_target_mismatches(tmp_path: Path) -> None:
    repo, first = _init_local_and_remote(tmp_path)
    second = _new_commit(repo, "next.txt", "next\n")
    _git(repo, "tag", "-a", "v0.1.0-alpha.1", first, "-m", "v0.1.0-alpha.1")
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=second)
    assert code == 1
    assert payload["decision"] == "mismatch"
    assert payload["local_target"] == first
    assert payload["remote_target"] is None


def test_release_tag_guard_fails_when_remote_tag_target_mismatches(tmp_path: Path) -> None:
    repo, first = _init_local_and_remote(tmp_path)
    second = _new_commit(repo, "next.txt", "next\n")
    _git(repo, "push", "origin", "HEAD:main")
    _git(repo, "tag", "-a", "v0.1.0-alpha.1", first, "-m", "v0.1.0-alpha.1")
    _git(repo, "push", "origin", "refs/tags/v0.1.0-alpha.1")
    _git(repo, "tag", "-d", "v0.1.0-alpha.1")
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=second)
    assert code == 1
    assert payload["decision"] == "mismatch"
    assert payload["local_target"] is None
    assert payload["remote_target"] == first


def test_release_tag_guard_json_includes_expected_keys(tmp_path: Path) -> None:
    repo, head = _init_local_and_remote(tmp_path)
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=head)
    assert code == 0
    assert set(payload) == {"decision", "local_target", "remote_target", "target_commit"}


def test_release_tag_guard_treats_non_local_target_sha_as_mismatch_not_invalid(
    tmp_path: Path,
) -> None:
    repo, first = _init_local_and_remote(tmp_path)
    _git(repo, "tag", "-a", "v0.1.0-alpha.1", first, "-m", "v0.1.0-alpha.1")
    _git(repo, "push", "origin", "refs/tags/v0.1.0-alpha.1")
    _git(repo, "tag", "-d", "v0.1.0-alpha.1")
    external_sha = "f" * 40
    code, payload = _run_guard(repo, tag="v0.1.0-alpha.1", target_commit=external_sha)
    assert code == 1
    assert payload["decision"] == "mismatch"
    assert payload["remote_target"] == first
    assert payload["target_commit"] == external_sha
