from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "change_gate.py"


def _write(root: Path, rel: str, text: str) -> Path:
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def _run(root: Path, *extra_args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--root", str(root), *extra_args],
        capture_output=True,
        text=True,
        check=False,
    )


def _run_git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )


def _init_git_repo(root: Path) -> str:
    assert _run_git(root, "init").returncode == 0
    assert _run_git(root, "config", "user.name", "test").returncode == 0
    assert _run_git(root, "config", "user.email", "test@example.com").returncode == 0
    _write(root, "cortex/core.py", "print('base')\n")
    assert _run_git(root, "add", ".").returncode == 0
    assert _run_git(root, "commit", "-m", "base").returncode == 0
    base = _run_git(root, "rev-parse", "HEAD")
    assert base.returncode == 0
    return base.stdout.strip()


def _commit_runtime_change(root: Path, lines_added: int) -> None:
    base = "print('base')\n"
    extra = "".join(f"print('line_{idx}')\n" for idx in range(lines_added))
    _write(root, "cortex/core.py", base + extra)
    assert _run_git(root, "add", ".").returncode == 0
    assert _run_git(root, "commit", "-m", "runtime-change").returncode == 0


def test_change_gate_passes_when_runtime_under_threshold(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "12\t3\tcortex/core.py\n8\t1\tdocs/README.md\n")
    result = _run(tmp_path, "--numstat-file", "numstat.txt", "--runtime-threshold", "40")
    assert result.returncode == 0
    assert "change gate passed" in result.stdout


def test_change_gate_fails_when_runtime_over_threshold_without_justifications(
    tmp_path: Path,
) -> None:
    _write(tmp_path, "numstat.txt", "41\t0\tcortex/core.py\n")
    result = _run(tmp_path, "--numstat-file", "numstat.txt", "--runtime-threshold", "40")
    assert result.returncode == 1
    assert "missing failure-mode justifications" in result.stdout


def test_change_gate_fails_when_justifications_missing_for_one_runtime_file(
    tmp_path: Path,
) -> None:
    _write(tmp_path, "numstat.txt", "30\t0\tcortex/core.py\n20\t0\tcortex/cli.py\n")
    _write(
        tmp_path,
        "justifications.json",
        json.dumps({"chunks": [{"path": "cortex/core.py", "failure_mode": "orchestration split"}]}),
    )
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--runtime-threshold",
        "40",
        "--justification-file",
        "justifications.json",
    )
    assert result.returncode == 1
    assert "cortex/cli.py" in result.stdout


def test_change_gate_passes_with_justifications_for_all_runtime_files(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "30\t0\tcortex/core.py\n20\t0\tcortex/cli.py\n")
    _write(
        tmp_path,
        "justifications.json",
        json.dumps(
            {
                "chunks": [
                    {"path": "cortex/core.py", "failure_mode": "strict gate extraction"},
                    {"path": "cortex/cli.py", "failure_mode": "operator safety feedback"},
                ]
            }
        ),
    )
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--runtime-threshold",
        "40",
        "--justification-file",
        "justifications.json",
    )
    assert result.returncode == 0
    assert "change gate passed" in result.stdout


def test_change_gate_warns_on_estimate_drift_in_warn_mode(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "15\t0\tcortex/core.py\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--estimate-runtime-added",
        "10",
        "--drift-tolerance-pct",
        "20",
        "--drift-mode",
        "warn",
    )
    assert result.returncode == 0
    assert "warning: estimate-vs-actual drift exceeded" in result.stdout


def test_change_gate_fails_on_estimate_drift_in_fail_mode(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "15\t0\tcortex/core.py\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--estimate-runtime-added",
        "10",
        "--drift-tolerance-pct",
        "20",
        "--drift-mode",
        "fail",
    )
    assert result.returncode == 1
    assert "estimate-vs-actual drift exceeded" in result.stdout


def test_change_gate_fails_on_invalid_numstat_line(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "bad-line\n")
    result = _run(tmp_path, "--numstat-file", "numstat.txt")
    assert result.returncode == 1
    assert "invalid numstat line" in result.stdout


def test_change_gate_normalizes_runtime_prefix_and_avoids_false_prefix_match(
    tmp_path: Path,
) -> None:
    _write(tmp_path, "numstat.txt", "5\t0\tcortexx/not-runtime.py\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--runtime-prefix",
        "cortex",
        "--runtime-threshold",
        "0",
    )
    assert result.returncode == 0
    assert "runtime_added=0" in result.stdout


def test_change_gate_fails_on_negative_runtime_threshold(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "1\t0\tcortex/core.py\n")
    result = _run(tmp_path, "--numstat-file", "numstat.txt", "--runtime-threshold", "-1")
    assert result.returncode == 1
    assert "runtime_threshold must be >= 0" in result.stdout


def test_change_gate_fails_on_negative_drift_tolerance(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "1\t0\tcortex/core.py\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--estimate-runtime-added",
        "1",
        "--drift-tolerance-pct",
        "-1",
    )
    assert result.returncode == 1
    assert "drift_tolerance_pct must be >= 0" in result.stdout


def test_change_gate_fails_when_only_one_cumulative_arg_is_provided(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "1\t0\tcortex/core.py\n")
    result = _run(tmp_path, "--numstat-file", "numstat.txt", "--cumulative-base-ref", "HEAD")
    assert result.returncode == 1
    assert "cumulative mode requires exactly one base ref source" in result.stdout


def test_change_gate_fails_when_only_ref_file_is_provided_without_cap(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "1\t0\tcortex/core.py\n")
    _write(tmp_path, "anchor.txt", "09bb57b6c7a41934202a452ec663210e84da0cfd\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--cumulative-base-ref-file",
        "anchor.txt",
    )
    assert result.returncode == 1
    assert "cumulative mode requires exactly one base ref source" in result.stdout


def test_change_gate_fails_when_both_ref_sources_are_provided(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "1\t0\tcortex/core.py\n")
    _write(tmp_path, "anchor.txt", "09bb57b6c7a41934202a452ec663210e84da0cfd\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--cumulative-base-ref",
        "HEAD",
        "--cumulative-base-ref-file",
        "anchor.txt",
        "--cumulative-runtime-cap",
        "120",
    )
    assert result.returncode == 1
    assert "--cumulative-base-ref and --cumulative-base-ref-file are mutually exclusive" in result.stdout


def test_change_gate_fails_on_negative_cumulative_cap(tmp_path: Path) -> None:
    _write(tmp_path, "numstat.txt", "1\t0\tcortex/core.py\n")
    result = _run(
        tmp_path,
        "--numstat-file",
        "numstat.txt",
        "--cumulative-base-ref",
        "HEAD",
        "--cumulative-runtime-cap",
        "-1",
    )
    assert result.returncode == 1
    assert "cumulative_runtime_cap must be >= 0" in result.stdout


def test_change_gate_passes_when_cumulative_runtime_net_within_cap(tmp_path: Path) -> None:
    base_ref = _init_git_repo(tmp_path)
    _commit_runtime_change(tmp_path, lines_added=20)
    result = _run(
        tmp_path,
        "--cumulative-base-ref",
        base_ref,
        "--cumulative-runtime-cap",
        "120",
    )
    assert result.returncode == 0
    assert "change gate cumulative summary:" in result.stdout
    assert "change gate passed" in result.stdout


def test_change_gate_passes_when_cumulative_ref_is_loaded_from_file(tmp_path: Path) -> None:
    base_ref = _init_git_repo(tmp_path)
    _commit_runtime_change(tmp_path, lines_added=20)
    _write(tmp_path, "anchor.txt", base_ref + "\n")
    result = _run(
        tmp_path,
        "--cumulative-base-ref-file",
        "anchor.txt",
        "--cumulative-runtime-cap",
        "120",
    )
    assert result.returncode == 0
    assert f"base_ref={base_ref}" in result.stdout
    assert "change gate passed" in result.stdout


def test_change_gate_fails_when_cumulative_ref_file_is_missing(tmp_path: Path) -> None:
    _init_git_repo(tmp_path)
    result = _run(
        tmp_path,
        "--cumulative-base-ref-file",
        "missing-anchor.txt",
        "--cumulative-runtime-cap",
        "120",
    )
    assert result.returncode == 1
    assert "No such file or directory" in result.stdout


def test_change_gate_fails_when_cumulative_ref_file_is_not_sha40(tmp_path: Path) -> None:
    _init_git_repo(tmp_path)
    _write(tmp_path, "anchor.txt", "not-a-commit\n")
    result = _run(
        tmp_path,
        "--cumulative-base-ref-file",
        "anchor.txt",
        "--cumulative-runtime-cap",
        "120",
    )
    assert result.returncode == 1
    assert "must contain exactly one 40-char commit SHA" in result.stdout


def test_change_gate_fails_when_cumulative_runtime_net_exceeds_cap(tmp_path: Path) -> None:
    base_ref = _init_git_repo(tmp_path)
    _commit_runtime_change(tmp_path, lines_added=130)
    result = _run(
        tmp_path,
        "--cumulative-base-ref",
        base_ref,
        "--cumulative-runtime-cap",
        "120",
    )
    assert result.returncode == 1
    assert "cumulative runtime net LOC exceeds cap" in result.stdout


def test_change_gate_fails_when_anchor_rotates_with_runtime_changes(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "numstat.txt",
        "\n".join(
            [
                "1\t0\tdocs/evidence/kernel-magic/km0-runtime-budget-anchor.txt",
                "5\t0\tcortex/core.py",
            ]
        )
        + "\n",
    )
    result = _run(tmp_path, "--numstat-file", "numstat.txt", "--runtime-threshold", "40")
    assert result.returncode == 1
    assert "anchor rotation must be isolated from runtime changes" in result.stdout


def test_change_gate_allows_anchor_rotation_without_runtime_changes(tmp_path: Path) -> None:
    _write(
        tmp_path,
        "numstat.txt",
        "\n".join(
            [
                "1\t0\tdocs/evidence/kernel-magic/km0-runtime-budget-anchor.txt",
                "3\t0\tdocs/evidence/kernel-magic/nq6-kernel-compression-pass.md",
            ]
        )
        + "\n",
    )
    result = _run(tmp_path, "--numstat-file", "numstat.txt", "--runtime-threshold", "40")
    assert result.returncode == 0
    assert "change gate passed" in result.stdout
