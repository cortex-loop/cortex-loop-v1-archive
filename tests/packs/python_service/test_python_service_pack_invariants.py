from __future__ import annotations

from pathlib import Path


def test_python_service_pack_requires_pyproject() -> None:
    root = Path(__file__).resolve().parents[3]
    assert (root / "pyproject.toml").exists()


def test_python_service_pack_requires_tests_directory() -> None:
    root = Path(__file__).resolve().parents[3]
    assert (root / "tests").is_dir()
