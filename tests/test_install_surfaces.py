from __future__ import annotations

import os
import shutil
import subprocess
import sys
import sysconfig
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def _require_install_surface_lane() -> None:
    if os.environ.get("CORTEX_RUN_INSTALL_SURFACE_TESTS") != "1":
        pytest.skip("install surface tests run only in the dedicated lane")


def _tool_path(name: str) -> Path | None:
    scripts = [Path(sysconfig.get_path("scripts") or ""), Path(sys.executable).resolve().parent]
    for directory in scripts:
        candidate = directory / name
        if candidate.exists():
            return candidate
    discovered = shutil.which(name)
    return Path(discovered) if discovered is not None else None


def _run(
    command: list[str],
    *,
    env: dict[str, str],
    cwd: Path | None = None,
    expected: int = 0,
) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        text=True,
        capture_output=True,
        check=False,
    )
    if result.returncode != expected:
        pytest.fail(
            f"command failed: {command}\n"
            f"expected={expected} actual={result.returncode}\n"
            f"stdout={result.stdout}\n"
            f"stderr={result.stderr}"
        )
    return result


@pytest.fixture(scope="session")
def wheel_path(tmp_path_factory: pytest.TempPathFactory) -> Path:
    dist_dir = tmp_path_factory.mktemp("install-surface-wheel")
    _run(
        [
            sys.executable,
            "-m",
            "build",
            "--wheel",
            "--no-isolation",
            "--outdir",
            str(dist_dir),
        ],
        env=os.environ.copy(),
        cwd=ROOT,
    )
    wheels = sorted(dist_dir.glob("*.whl"))
    assert len(wheels) == 1
    return wheels[0]


def _assert_version_binary(binary: Path, env: dict[str, str]) -> None:
    result = _run([str(binary), "--version"], env=env)
    assert result.stdout.strip().startswith("cortex ")


def _command_candidates(name: str) -> list[str]:
    if sys.platform.startswith("win"):
        return [f"{name}.exe", f"{name}.cmd", f"{name}.bat", name]
    return [name]


def _resolve_installed_command(*, bin_dir: Path, name: str) -> Path:
    for candidate in _command_candidates(name):
        resolved = bin_dir / candidate
        if resolved.exists():
            return resolved
    pytest.fail(f"expected installed command '{name}' under {bin_dir}")


def _assert_command_removed(*, bin_dir: Path, name: str) -> None:
    for candidate in _command_candidates(name):
        assert not (bin_dir / candidate).exists()


def _write_runtime_stub(*, bin_dir: Path, name: str) -> Path:
    if sys.platform.startswith("win"):
        stub = bin_dir / f"{name}.cmd"
        stub.write_text("@echo off\r\necho cortex runtime stub\r\n", encoding="utf-8")
        return stub
    stub = bin_dir / name
    stub.write_text("#!/bin/sh\necho cortex runtime stub\n", encoding="utf-8")
    stub.chmod(0o755)
    return stub


def _assert_install_flow(bin_dir: Path, env: dict[str, str], tmp_path: Path) -> None:
    cortex = _resolve_installed_command(bin_dir=bin_dir, name="cortex")
    cortex_loop = _resolve_installed_command(bin_dir=bin_dir, name="cortex-loop")

    _assert_version_binary(cortex, env)
    _assert_version_binary(cortex_loop, env)
    _write_runtime_stub(bin_dir=bin_dir, name="claude")

    project = tmp_path / "project"
    project.mkdir(parents=True)
    init = _run(
        [str(cortex), "init", "--profile", "claude"],
        env=env,
        cwd=project,
    )
    assert "This command only writes files under the target project root." in init.stdout
    assert "Runtime profile: claude" in init.stdout
    assert (project / "cortex.toml").exists()
    assert (project / ".claude" / "settings.json").exists()
    check = _run([str(cortex), "check"], env=env, cwd=project)
    assert "Runtime adapter loaded: cortex.adapters.claude:ClaudeAdapter" in check.stdout
    assert "Claude Code CLI found on PATH:" in check.stdout
    assert "Needs Attention:\n  (none)" in check.stdout
    assert "Missing / Errors:\n  (none)" in check.stdout


def test_pipx_install_surface_proves_local_wheel(wheel_path: Path, tmp_path: Path) -> None:
    _require_install_surface_lane()
    pipx = _tool_path("pipx")
    if pipx is None:
        pytest.skip("pipx not installed")

    tool_root = tmp_path / "pipx"
    env = os.environ.copy()
    env.update(
        {
            "PIPX_HOME": str(tool_root / "home"),
            "PIPX_BIN_DIR": str(tool_root / "bin"),
            "PIPX_MAN_DIR": str(tool_root / "man"),
            "PIPX_DEFAULT_PYTHON": sys.executable,
            "PATH": str(tool_root / "bin") + os.pathsep + env.get("PATH", ""),
        }
    )

    _run([str(pipx), "install", str(wheel_path)], env=env)
    _assert_install_flow(tool_root / "bin", env, tmp_path)
    _run([str(pipx), "uninstall", "cortex-loop"], env=env)
    _assert_command_removed(bin_dir=tool_root / "bin", name="cortex")
    _assert_command_removed(bin_dir=tool_root / "bin", name="cortex-loop")


def test_uv_tool_install_surface_proves_local_wheel(wheel_path: Path, tmp_path: Path) -> None:
    _require_install_surface_lane()
    uv = _tool_path("uv")
    if uv is None:
        pytest.skip("uv not installed")

    tool_root = tmp_path / "uv"
    env = os.environ.copy()
    env.update(
        {
            "UV_TOOL_DIR": str(tool_root / "tools"),
            "UV_TOOL_BIN_DIR": str(tool_root / "bin"),
            "UV_CACHE_DIR": str(tool_root / "cache"),
            "PATH": str(tool_root / "bin") + os.pathsep + env.get("PATH", ""),
        }
    )

    _run([str(uv), "tool", "install", str(wheel_path)], env=env)
    _assert_install_flow(tool_root / "bin", env, tmp_path)
    _run([str(uv), "tool", "uninstall", "cortex-loop"], env=env)
    _assert_command_removed(bin_dir=tool_root / "bin", name="cortex")
    _assert_command_removed(bin_dir=tool_root / "bin", name="cortex-loop")
