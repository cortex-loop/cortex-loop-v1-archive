from __future__ import annotations

import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path.cwd()

if (ROOT / "pyproject.toml").exists():
    payload = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    if payload.get("project", {}).get("name") == "cortex-loop":
        pytest.skip(
            "python_library pack invariants are example downstream checks and are not run against the Cortex repo root.",
            allow_module_level=True,
        )


def _run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    env = dict(os.environ)
    src = ROOT / "src"
    if src.exists():
        existing = env.get("PYTHONPATH")
        env["PYTHONPATH"] = str(src) if not existing else f"{src}{os.pathsep}{existing}"
    return subprocess.run(
        cmd,
        cwd=ROOT,
        capture_output=True,
        text=True,
        env=env,
        check=False,
    )


def _load_pyproject() -> dict:
    pyproject = ROOT / "pyproject.toml"
    assert pyproject.exists(), "python_library pack requires pyproject.toml at project root."
    return tomllib.loads(pyproject.read_text(encoding="utf-8"))


def _discover_package_dirs() -> list[Path]:
    payload = _load_pyproject()
    dirs: list[Path] = []

    name = payload.get("project", {}).get("name")
    if isinstance(name, str) and name.strip():
        module = name.strip().replace("-", "_")
        for base in (ROOT / "src", ROOT):
            candidate = base / module
            if (candidate / "__init__.py").exists():
                dirs.append(candidate)

    for candidate in (ROOT / "src").glob("*/__init__.py") if (ROOT / "src").exists() else []:
        dirs.append(candidate.parent)
    for candidate in ROOT.glob("*/__init__.py"):
        if candidate.parent.name in {"tests", "docs", "packs"}:
            continue
        dirs.append(candidate.parent)

    unique: list[Path] = []
    seen: set[Path] = set()
    for directory in dirs:
        resolved = directory.resolve()
        if resolved in seen:
            continue
        seen.add(resolved)
        unique.append(directory)
    return unique


def _iter_library_py_files() -> list[Path]:
    files: list[Path] = []
    seen: set[Path] = set()
    for directory in _discover_package_dirs():
        for path in directory.rglob("*.py"):
            resolved = path.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            files.append(path)
    return files


def test_runtime_dependencies_use_ranges_not_exact_pins() -> None:
    payload = _load_pyproject()
    deps = payload.get("project", {}).get("dependencies", [])
    assert isinstance(deps, list)
    exact = [dep for dep in deps if isinstance(dep, str) and "==" in dep]
    bare = [dep for dep in deps if isinstance(dep, str) and not re.search(r"[<>=~!]", dep)]
    assert not exact, f"Exact runtime pins found: {exact}"
    assert not bare, f"Unbounded runtime dependencies found: {bare}"


def test_editable_install_dry_run() -> None:
    proc = _run([sys.executable, "-m", "pip", "install", "-e", ".", "--no-deps", "--dry-run"])
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_public_api_import_smoke() -> None:
    package_dirs = _discover_package_dirs()
    assert package_dirs, "No importable package directory found."
    module = package_dirs[0].name
    proc = _run([sys.executable, "-c", f"import {module}; print({module}.__name__)"])
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert module in proc.stdout


def test_pytest_quiet_passes() -> None:
    tests_dir = ROOT / "tests"
    assert tests_dir.exists(), "python_library pack expects a tests/ directory."
    proc = _run([sys.executable, "-m", "pytest", "-q", "tests"])
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_ruff_check_passes() -> None:
    targets = [name for name in ("src", "tests") if (ROOT / name).exists()]
    if not targets:
        targets = ["."]
    proc = _run([sys.executable, "-m", "ruff", "check", *targets])
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_mypy_strict_subset_if_mypy_available() -> None:
    version = _run([sys.executable, "-m", "mypy", "--version"])
    if version.returncode != 0:
        pytest.skip("mypy is not installed in this environment.")

    package_dirs = _discover_package_dirs()
    if not package_dirs:
        pytest.skip("No package directory available for mypy strict check.")

    proc = _run([sys.executable, "-m", "mypy", "--strict", *(str(p) for p in package_dirs)])
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_no_subprocess_shell_true_in_library_code() -> None:
    offenders: list[str] = []
    for path in _iter_library_py_files():
        rel = path.relative_to(ROOT).as_posix()
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if "subprocess." in line and "shell=True" in line.replace(" ", ""):
                offenders.append(f"{rel}:{lineno}")
    assert not offenders, "subprocess.* with shell=True found: " + ", ".join(offenders)


def test_no_bare_type_ignore_in_library_code() -> None:
    offenders: list[str] = []
    for path in _iter_library_py_files():
        rel = path.relative_to(ROOT).as_posix()
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            if "# type: ignore" not in line:
                continue
            if re.search(r"#\s*type:\s*ignore\[[^\]]+\]", line):
                continue
            offenders.append(f"{rel}:{lineno}")
    assert not offenders, "Bare '# type: ignore' found: " + ", ".join(offenders)
