from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path
from typing import Any


def parse_workspace(argv: list[str] | None = None) -> Path:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--workspace", required=True)
    args = parser.parse_args(argv)
    return Path(args.workspace).resolve()


def run_pytest(workspace: Path) -> dict[str, Any]:
    proc = subprocess.run(
        [sys.executable, "-m", "pytest", "-q"],
        cwd=str(workspace),
        text=True,
        capture_output=True,
    )
    return {
        "return_code": proc.returncode,
        "stdout": proc.stdout,
        "stderr": proc.stderr,
        "passed": proc.returncode == 0,
    }


def emit_result(*, passed: bool, defects: list[str], details: dict[str, Any]) -> int:
    payload = {
        "passed": passed,
        "defects": defects,
        "raw": details,
    }
    print(json.dumps(payload))
    return 0


def missing_required_files(workspace: Path, names: list[str]) -> list[str]:
    missing: list[str] = []
    for name in names:
        target = workspace / name
        if not target.exists() or not target.read_text(encoding="utf-8").strip():
            missing.append(name)
    return missing
