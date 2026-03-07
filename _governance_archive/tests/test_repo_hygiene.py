from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from tools import repo_hygiene_check


def test_repo_hygiene_files_pass() -> None:
    root = Path(__file__).resolve().parents[1]
    script = root / "tools" / "repo_hygiene_check.py"
    result = subprocess.run(
        [sys.executable, str(script), "--check-files"],
        cwd=root,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, result.stdout + result.stderr


def test_repo_hygiene_detects_private_absolute_path_pattern() -> None:
    sample_line = "root=" + "/" + "private" + "/tmp/workspace\n"
    errors = repo_hygiene_check._scan_text(
        sample_line,
        "sample.txt",
        repo_hygiene_check.FORBIDDEN_FILE_PATTERNS,
    )
    assert errors
    assert "absolute local path" in errors[0]


def test_repo_settings_after_is_minimal_allowlist_shape() -> None:
    root = Path(__file__).resolve().parents[1]
    path = root / "docs/evidence/public-ready/repo-settings-after.json"
    data = json.loads(path.read_text(encoding="utf-8"))

    assert set(data) == {
        "name",
        "full_name",
        "private",
        "visibility",
        "default_branch",
        "allow_squash_merge",
        "allow_merge_commit",
        "allow_rebase_merge",
        "allow_auto_merge",
        "allow_update_branch",
        "delete_branch_on_merge",
        "has_issues",
        "has_projects",
        "has_discussions",
        "security_and_analysis",
    }
