from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "fleet_slo_check.py"


def _write_payload(path: Path, payload: dict[str, object]) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _run(payload_path: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--fleet-json", str(payload_path), *args],
        capture_output=True,
        text=True,
        check=False,
    )


def test_fleet_slo_check_passes_for_uniform_versions_and_schema(tmp_path: Path) -> None:
    payload_path = tmp_path / "fleet.json"
    _write_payload(
        payload_path,
        {
            "projects": [
                {
                    "root": "<workspace_root>/project_a",
                    "cortex_version": "0.1.0",
                    "config_schema_version": "cortex_toml_v1",
                },
                {
                    "root": "<workspace_root>/project_b",
                    "cortex_version": "0.1.0",
                    "config_schema_version": "cortex_toml_v1",
                },
            ]
        },
    )
    result = _run(payload_path, "--min-projects", "2")
    assert result.returncode == 0
    assert "fleet slo check passed" in result.stdout


def test_fleet_slo_check_fails_on_cortex_version_drift(tmp_path: Path) -> None:
    payload_path = tmp_path / "fleet.json"
    _write_payload(
        payload_path,
        {
            "projects": [
                {
                    "root": "<workspace_root>/project_a",
                    "cortex_version": "0.1.0",
                    "config_schema_version": "cortex_toml_v1",
                },
                {
                    "root": "<workspace_root>/project_b",
                    "cortex_version": "0.2.0",
                    "config_schema_version": "cortex_toml_v1",
                },
            ]
        },
    )
    result = _run(payload_path, "--min-projects", "2")
    assert result.returncode == 1
    assert "version drift detected" in result.stdout


def test_fleet_slo_check_fails_on_schema_drift(tmp_path: Path) -> None:
    payload_path = tmp_path / "fleet.json"
    _write_payload(
        payload_path,
        {
            "projects": [
                {
                    "root": "<workspace_root>/project_a",
                    "cortex_version": "0.1.0",
                    "config_schema_version": "cortex_toml_v1",
                },
                {
                    "root": "<workspace_root>/project_b",
                    "cortex_version": "0.1.0",
                    "config_schema_version": "cortex_toml_v2",
                },
            ]
        },
    )
    result = _run(payload_path, "--min-projects", "2")
    assert result.returncode == 1
    assert "config schema drift detected" in result.stdout


def test_fleet_slo_check_fails_when_project_count_is_below_minimum(tmp_path: Path) -> None:
    payload_path = tmp_path / "fleet.json"
    _write_payload(
        payload_path,
        {
            "projects": [
                {
                    "root": "<workspace_root>/project_a",
                    "cortex_version": "0.1.0",
                    "config_schema_version": "cortex_toml_v1",
                }
            ]
        },
    )
    result = _run(payload_path, "--min-projects", "2")
    assert result.returncode == 1
    assert "min_projects=2" in result.stdout


def test_fleet_slo_check_fails_when_payload_is_missing_projects(tmp_path: Path) -> None:
    payload_path = tmp_path / "fleet.json"
    _write_payload(payload_path, {"ok": True})
    result = _run(payload_path)
    assert result.returncode == 1
    assert "missing projects list" in result.stdout


def test_fleet_slo_check_fails_when_min_projects_is_invalid(tmp_path: Path) -> None:
    payload_path = tmp_path / "fleet.json"
    _write_payload(payload_path, {"projects": []})
    result = _run(payload_path, "--min-projects", "0")
    assert result.returncode == 1
    assert "min_projects must be >= 1" in result.stdout
