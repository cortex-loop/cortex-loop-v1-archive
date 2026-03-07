from __future__ import annotations

import csv
import json
import os
import random
import re
import shutil
import subprocess
import time
import tomllib
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ABS_PATH_PATTERNS = (
    re.compile(r"/Users/[^\s\"']+"),
    re.compile(r"/home/[^\s\"']+"),
    re.compile(r"[A-Za-z]:\\\\[^\s\"']+"),
)

SENSITIVE_VALUE_PATTERNS = (
    re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
    re.compile(r"https://github\.com/[A-Za-z0-9_.-]+/cortex-loop", re.IGNORECASE),
)
STUDY_INVARIANTS_REQUIRED = {
    "project.trust_profile": "trusted",
    "invariants.execution_mode": "host",
}


def repo_root() -> Path:
    return Path(__file__).resolve().parents[3]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def utc_stamp() -> str:
    return datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def write_csv(path: Path, rows: list[dict[str, Any]], columns: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=columns)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: row.get(key) for key in columns})


def run_command(
    cmd: list[str],
    *,
    cwd: Path | None = None,
    stdin_text: str | None = None,
    timeout: int = 900,
    env: dict[str, str] | None = None,
) -> dict[str, Any]:
    start = time.perf_counter()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(cwd) if cwd is not None else None,
            input=stdin_text,
            text=True,
            capture_output=True,
            timeout=timeout,
            env=env,
        )
        elapsed = time.perf_counter() - start
        return {
            "command": cmd,
            "cwd": str(cwd) if cwd else None,
            "return_code": proc.returncode,
            "stdout": proc.stdout,
            "stderr": proc.stderr,
            "elapsed_seconds": round(elapsed, 6),
            "timed_out": False,
        }
    except subprocess.TimeoutExpired as exc:
        elapsed = time.perf_counter() - start
        stdout = exc.stdout if isinstance(exc.stdout, str) else (exc.stdout.decode("utf-8", errors="replace") if exc.stdout else "")
        stderr = exc.stderr if isinstance(exc.stderr, str) else (exc.stderr.decode("utf-8", errors="replace") if exc.stderr else "")
        timeout_msg = f"Command timed out after {timeout} seconds."
        stderr = f"{stderr}\n{timeout_msg}".strip()
        return {
            "command": cmd,
            "cwd": str(cwd) if cwd else None,
            "return_code": 124,
            "stdout": stdout,
            "stderr": stderr,
            "elapsed_seconds": round(elapsed, 6),
            "timed_out": True,
        }
    except Exception as exc:  # noqa: BLE001
        elapsed = time.perf_counter() - start
        return {
            "command": cmd,
            "cwd": str(cwd) if cwd else None,
            "return_code": 125,
            "stdout": "",
            "stderr": f"Command execution failed: {exc}",
            "elapsed_seconds": round(elapsed, 6),
            "timed_out": False,
        }


def resolve_python() -> str:
    local = repo_root() / ".venv" / "bin" / "python"
    if local.exists():
        return str(local)
    return "python3"


def resolve_cortex() -> str:
    local = repo_root() / ".venv" / "bin" / "cortex"
    if local.exists():
        return str(local)
    return "cortex"


def estimate_tokens(text: str) -> int:
    return max(0, len(text) // 4)


def load_manifest(path: Path) -> dict[str, Any]:
    manifest = read_json(path)
    if "schema_version" not in manifest:
        raise ValueError(f"Invalid manifest at {path}: missing schema_version")
    return manifest


def load_tasks(manifest: dict[str, Any], *, base: Path, task_set: str = "full") -> list[dict[str, Any]]:
    tasks: list[dict[str, Any]] = []
    for task_rel in manifest.get("task_files", []):
        task = read_json(base / task_rel)
        tasks.append(task)
    if task_set == "full":
        return tasks

    task_sets = manifest.get("task_sets") if isinstance(manifest.get("task_sets"), dict) else {}
    selected_ids = task_sets.get(task_set)
    if not isinstance(selected_ids, list):
        raise ValueError(f"Unknown task_set '{task_set}'.")
    normalized_ids = [str(item).strip() for item in selected_ids if str(item).strip()]
    if not normalized_ids:
        raise ValueError(f"Task set '{task_set}' is empty.")
    by_id = {str(task.get("task_id") or ""): task for task in tasks}
    missing = [task_id for task_id in normalized_ids if task_id not in by_id]
    if missing:
        raise ValueError(f"Task set '{task_set}' references unknown task_id(s): {', '.join(missing)}")
    return [by_id[task_id] for task_id in normalized_ids]
    return tasks


def randomize_block_schedule(
    *,
    block: str,
    arms: list[str],
    models: list[str],
    tasks: list[dict[str, Any]],
    seed: int,
) -> list[dict[str, Any]]:
    rng = random.Random(seed + (17 if block == "ab" else 29))
    pairs: list[tuple[str, str]] = []
    for task in tasks:
        for model in models:
            pairs.append((str(task["task_id"]), model))
    rng.shuffle(pairs)

    tasks_by_id = {str(task["task_id"]): task for task in tasks}
    schedule: list[dict[str, Any]] = []
    seq = 0
    for task_id, model in pairs:
        arm_order = list(arms)
        rng.shuffle(arm_order)
        for arm in arm_order:
            seq += 1
            slot_id = f"{block}-{seq:03d}-{task_id}-{model}-{arm}"
            schedule.append(
                {
                    "slot_id": slot_id,
                    "task": tasks_by_id[task_id],
                    "model_provider": model,
                    "condition": arm,
                    "sequence": seq,
                    "block": block,
                }
            )
    return schedule


def balanced_capped_schedule(
    *,
    schedule: list[dict[str, Any]],
    providers: list[str],
    max_slots: int | None,
) -> list[dict[str, Any]]:
    if max_slots is None:
        return schedule
    cap = max(0, int(max_slots))
    if cap == 0 or not schedule:
        return []
    if cap >= len(schedule):
        return schedule

    by_provider: dict[str, list[dict[str, Any]]] = {provider: [] for provider in providers}
    fallback: list[dict[str, Any]] = []
    for slot in schedule:
        provider = str(slot.get("model_provider") or "")
        if provider in by_provider:
            by_provider[provider].append(slot)
        else:
            fallback.append(slot)

    selected: list[dict[str, Any]] = []
    for provider in providers:
        if len(selected) >= cap:
            break
        provider_queue = by_provider.get(provider, [])
        if provider_queue:
            selected.append(provider_queue.pop(0))

    provider_cycle = [provider for provider in providers if by_provider.get(provider)]
    while len(selected) < cap and provider_cycle:
        progressed = False
        for provider in provider_cycle:
            if len(selected) >= cap:
                break
            provider_queue = by_provider.get(provider, [])
            if provider_queue:
                selected.append(provider_queue.pop(0))
                progressed = True
        provider_cycle = [provider for provider in providers if by_provider.get(provider)]
        if not progressed:
            break

    while len(selected) < cap and fallback:
        selected.append(fallback.pop(0))
    return selected


def apply_overlay_toml(config_path: Path, overlay: dict[str, Any]) -> None:
    text = config_path.read_text(encoding="utf-8")
    lines = text.splitlines()
    for section, keys in overlay.items():
        lines = _set_toml_section_values(lines, section, keys)
    config_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def _set_toml_section_values(lines: list[str], section: str, values: dict[str, Any]) -> list[str]:
    section_header = f"[{section}]"
    sec_start = None
    sec_end = None
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if stripped == section_header:
            sec_start = idx
            continue
        if sec_start is not None and stripped.startswith("[") and stripped.endswith("]"):
            sec_end = idx
            break
    if sec_start is None:
        if lines and lines[-1].strip():
            lines.append("")
        lines.append(section_header)
        sec_start = len(lines) - 1
        sec_end = len(lines)
    if sec_end is None:
        sec_end = len(lines)

    found: set[str] = set()
    for idx in range(sec_start + 1, sec_end):
        stripped = lines[idx].strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key = stripped.split("=", 1)[0].strip()
        if key in values:
            lines[idx] = f"{key} = {_toml_literal(values[key])}"
            found.add(key)

    insert_at = sec_end
    missing = [key for key in values if key not in found]
    for key in missing:
        lines.insert(insert_at, f"{key} = {_toml_literal(values[key])}")
        insert_at += 1
    return lines


def _toml_literal(value: Any) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        rendered = ", ".join(_toml_literal(item) for item in value)
        return f"[{rendered}]"
    text = str(value).replace('"', '\\"')
    return f'"{text}"'


def sanitize_text(text: str) -> str:
    out = text
    for pattern in ABS_PATH_PATTERNS:
        out = pattern.sub("<abs_path>", out)
    return out


def collect_privacy_issues(value: Any, *, path: str = "root") -> list[str]:
    issues: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            issues.extend(collect_privacy_issues(item, path=f"{path}.{key}"))
        return issues
    if isinstance(value, list):
        for idx, item in enumerate(value):
            issues.extend(collect_privacy_issues(item, path=f"{path}[{idx}]"))
        return issues
    if not isinstance(value, str):
        return issues
    for pattern in ABS_PATH_PATTERNS:
        if pattern.search(value):
            issues.append(f"{path}: contains absolute path")
            break
    for pattern in SENSITIVE_VALUE_PATTERNS:
        if pattern.search(value):
            issues.append(f"{path}: contains sensitive value matching '{pattern.pattern}'")
    return issues


def ensure_clean_dir(path: Path) -> None:
    if path.exists():
        shutil.rmtree(path)
    path.mkdir(parents=True, exist_ok=True)


def copy_fixture(src: Path, dst: Path) -> None:
    ensure_clean_dir(dst)
    for entry in src.iterdir():
        target = dst / entry.name
        if entry.is_dir():
            shutil.copytree(entry, target)
        else:
            shutil.copy2(entry, target)


def read_checkpoint(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {"completed_slots": {}, "records": []}
    return read_json(path)


def update_checkpoint(path: Path, data: dict[str, Any]) -> None:
    write_json(path, data)


def model_forbidden(model_name: str, forbidden_tokens: list[str]) -> bool:
    lowered = model_name.lower()
    return any(token.lower() in lowered for token in forbidden_tokens)


def run_pytest_subset(paths: list[str]) -> dict[str, Any]:
    python = resolve_python()
    cmd = [python, "-m", "pytest", "-q", *paths]
    return run_command(cmd, cwd=repo_root(), timeout=1800)


def snapshot_environment() -> dict[str, Any]:
    return {
        "repo_root": str(repo_root()),
        "python": resolve_python(),
        "cortex": resolve_cortex(),
        "hostname": os.uname().nodename if hasattr(os, "uname") else "unknown",
    }


def validate_study_invariants_mode(config_path: Path) -> dict[str, Any]:
    try:
        with config_path.open("rb") as handle:
            payload = tomllib.load(handle)
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": f"config_parse_error:{exc}"}
    project = payload.get("project") if isinstance(payload.get("project"), dict) else {}
    invariants = payload.get("invariants") if isinstance(payload.get("invariants"), dict) else {}
    trust_profile = str(project.get("trust_profile") or "").strip()
    execution_mode = str(invariants.get("execution_mode") or "").strip()
    ok = trust_profile == "trusted" and execution_mode == "host"
    return {
        "ok": ok,
        "project_trust_profile": trust_profile,
        "invariants_execution_mode": execution_mode,
    }


def prepare_study_condition_workspace(
    *,
    condition: str,
    provider: str,
    workspace: Path,
    manifest: dict[str, Any],
) -> dict[str, Any]:
    details: dict[str, Any] = {"condition": condition, "steps": []}
    if condition == "A":
        details["ok"] = True
        return details

    if condition == "B":
        cortex = resolve_cortex()
        init_run = run_command([cortex, "init", "--root", str(workspace)], timeout=120)
        install_run = run_command(
            [cortex, "runtime", "install", "--profile", provider, "--root", str(workspace)],
            timeout=120,
        )
        details["steps"].extend([init_run, install_run])
        if init_run["return_code"] != 0 or install_run["return_code"] != 0:
            details["ok"] = False
            return details
        # `strict_overlay` is product-valid enforcement config, not study contamination:
        # B lanes measure blocking Cortex behavior, and the same `[hooks]` settings are
        # available to real users through the shipped `cortex.toml` surface.
        #
        # `STUDY_INVARIANTS_REQUIRED` is study methodology, not a shipped default:
        # it forces trusted/host to remove Docker availability as an infra confounder.
        overlay = {**dict(manifest.get("strict_overlay", {})), **STUDY_INVARIANTS_REQUIRED}
        section_overlay: dict[str, dict[str, Any]] = {}
        for dotted_key, value in overlay.items():
            token = str(dotted_key)
            if "." not in token:
                continue
            section, key = token.split(".", 1)
            section_overlay.setdefault(section, {})[key] = value
        config_path = workspace / "cortex.toml"
        apply_overlay_toml(config_path, section_overlay)
        mode_validation = validate_study_invariants_mode(config_path)
        details["study_invariants_mode"] = mode_validation
        if not mode_validation["ok"]:
            details["ok"] = False
            details["validity_code"] = "study_invariants_mode_mismatch"
            details["error"] = "study_invariants_mode_mismatch"
            return details
        check_run = run_command([cortex, "check", "--root", str(workspace), "--json"], timeout=120)
        details["steps"].append(check_run)
        details["ok"] = check_run["return_code"] == 0
        return details

    if condition == "C":
        target = workspace / "INSTRUCTIONS_ONLY.md"
        source = repo_root() / "eval" / "study" / "templates" / "instructions_only.md"
        target.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")
        details["instruction_file"] = str(target)
        details["ok"] = True
        return details

    details["ok"] = False
    details["error"] = f"Unknown condition: {condition}"
    return details
