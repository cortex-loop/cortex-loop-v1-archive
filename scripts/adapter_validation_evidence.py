from __future__ import annotations

import argparse
import json
import os
import re
from pathlib import Path
from typing import Any

from cortex_ops_cli._adapter_validation import VALIDATION_ADAPTERS, evidence_scenarios

EVIDENCE_SCHEMA_VERSION = "adapter_validation_evidence_v1"
PROVENANCE_SCHEMA_VERSION = "adapter_validation_fixture_provenance_v1"
SESSION_EVENTS_SUFFIX = ".session_events.json"
STATUS_SUFFIX = ".status.json"
EVIDENCE_SUFFIX = ".json"

_REQUIRED_TOP_LEVEL_KEYS = (
    "adapter",
    "scenario",
    "result",
    "runtime",
    "environment",
    "commands",
    "observed",
    "artifacts",
    "provenance",
)

_REQUIRED_NESTED_KEYS = (
    ("runtime", "profile"),
    ("runtime", "surface"),
    ("runtime", "adapter_path"),
    ("runtime", "runtime_version"),
    ("runtime", "schema_pin"),
    ("runtime", "model"),
    ("environment", "os"),
    ("environment", "python_version"),
    ("environment", "cortex_version"),
    ("environment", "execution_mode"),
    ("environment", "fresh_venv"),
    ("environment", "git_initialized"),
    ("environment", "project_label"),
    ("commands", "install"),
    ("commands", "init"),
    ("commands", "runtime_install"),
    ("commands", "check"),
    ("commands", "invoke"),
    ("commands", "test"),
    ("observed", "exit_codes"),
    ("observed", "session_id_label"),
    ("observed", "session_status"),
    ("observed", "enforcement_pass"),
    ("observed", "proceed"),
    ("observed", "stop_fields_source"),
    ("observed", "stop_fields_parse_error"),
    ("observed", "structured_stop_violation"),
    ("observed", "challenge_coverage_missing"),
    ("observed", "requirement_audit_gap"),
    ("observed", "truth_claims_gap"),
    ("observed", "requirements_gate_gap"),
    ("observed", "coverage_gaps"),
    ("observed", "warnings"),
    ("artifacts", "prompt_template"),
    ("artifacts", "raw_capture_sha256"),
    ("provenance", "source"),
    ("provenance", "captured_at_utc"),
    ("provenance", "captured_with"),
    ("provenance", "sanitized_fields"),
    ("provenance", "operator_notes"),
)

_REQUIRED_CAPTURED_WITH_KEYS = ("cli", "model")
_POSIX_ABSOLUTE_PATH_RES = (
    re.compile(r"/Users/[^\s\"')\]]+"),
    re.compile(r"/home/[^\s\"')\]]+"),
    re.compile(r"/private/[^\s\"')\]]+"),
    re.compile(r"/tmp/[^\s\"')\]]+"),
    re.compile(r"/var/[^\s\"')\]]+"),
    re.compile(r"/opt/[^\s\"')\]]+"),
    re.compile(r"/Library/[^\s\"')\]]+"),
    re.compile(r"/Applications/[^\s\"')\]]+"),
)
_WINDOWS_ABSOLUTE_PATH_RE = re.compile(r"[A-Za-z]:\\\\[^\s\"')\]]+")
_LOCAL_IDENTITY_TOKENS = tuple(
    sorted(
        {
            value.strip()
            for value in (
                os.environ.get("USER", ""),
                os.environ.get("LOGNAME", ""),
            )
            if value and value.strip()
        },
        key=len,
        reverse=True,
    )
)


def main(argv: list[str] | None = None) -> int:
    args = _parse_args(argv)
    metadata = _load_json(Path(args.metadata))
    if not isinstance(metadata, dict):
        raise SystemExit("metadata must decode to a JSON object")
    _validate_metadata(metadata)

    output_dir = Path(args.output_dir).resolve()
    output_dir.mkdir(parents=True, exist_ok=True)
    adapter = str(metadata["adapter"])
    scenario = str(metadata["scenario"])

    project_root = Path(args.project_root).resolve() if args.project_root else None
    project_label = str(metadata["environment"]["project_label"])
    raw_session_id = str(metadata["observed"].get("session_id") or "").strip()
    session_id_label = str(metadata["observed"]["session_id_label"])

    session_events_payload = _load_json(Path(args.session_events))
    status_payload = _load_json(Path(args.status_artifact))
    sanitized_events = _sanitize_value(
        session_events_payload,
        project_root=project_root,
        project_label=project_label,
        raw_session_id=raw_session_id,
        session_id_label=session_id_label,
    )
    sanitized_status = _sanitize_value(
        status_payload,
        project_root=project_root,
        project_label=project_label,
        raw_session_id=raw_session_id,
        session_id_label=session_id_label,
    )

    observed = dict(metadata["observed"])
    observed.pop("session_id", None)
    if not observed.get("hook_sequence"):
        observed["hook_sequence"] = _hook_sequence_from_events(sanitized_events)

    evidence = {
        "schema_version": EVIDENCE_SCHEMA_VERSION,
        "adapter": adapter,
        "scenario": scenario,
        "result": metadata["result"],
        "runtime": dict(metadata["runtime"]),
        "environment": {
            key: value
            for key, value in dict(metadata["environment"]).items()
            if key != "project_root"
        },
        "commands": dict(metadata["commands"]),
        "observed": observed,
        "artifacts": {
            "session_events": f"{scenario}{SESSION_EVENTS_SUFFIX}",
            "status_artifact": f"{scenario}{STATUS_SUFFIX}",
            "prompt_template": metadata["artifacts"]["prompt_template"],
            "raw_capture_sha256": metadata["artifacts"]["raw_capture_sha256"],
        },
        "provenance": {
            "source": metadata["provenance"]["source"],
            "captured_at_utc": metadata["provenance"]["captured_at_utc"],
            "captured_with": dict(metadata["provenance"]["captured_with"]),
            "sanitized_fields": list(metadata["provenance"]["sanitized_fields"]),
            "operator_notes": metadata["provenance"]["operator_notes"],
        },
    }

    session_events_path = output_dir / f"{scenario}{SESSION_EVENTS_SUFFIX}"
    status_path = output_dir / f"{scenario}{STATUS_SUFFIX}"
    evidence_path = output_dir / f"{scenario}{EVIDENCE_SUFFIX}"
    _write_json(session_events_path, sanitized_events)
    _write_json(status_path, sanitized_status)
    _write_json(evidence_path, evidence)
    _update_provenance(
        output_dir=output_dir,
        adapter=adapter,
        scenario=scenario,
        captured_at_utc=str(metadata["provenance"]["captured_at_utc"]),
        captured_with=dict(metadata["provenance"]["captured_with"]),
        source=str(metadata["provenance"]["source"]),
        sanitized_fields=list(metadata["provenance"]["sanitized_fields"]),
        raw_capture_sha256=str(metadata["artifacts"]["raw_capture_sha256"]),
        operator_notes=str(metadata["provenance"]["operator_notes"]),
        artifact_names=(
            evidence_path.name,
            session_events_path.name,
            status_path.name,
        ),
    )

    print(
        json.dumps(
            {
                "ok": True,
                "adapter": adapter,
                "scenario": scenario,
                "output_dir": str(output_dir),
                "artifacts": [evidence_path.name, session_events_path.name, status_path.name],
                "provenance": str(output_dir / "PROVENANCE.json"),
            },
            indent=2,
            sort_keys=True,
        )
    )
    return 0


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Normalize adapter-validation evidence artifacts")
    parser.add_argument("--metadata", required=True, help="Path to metadata JSON for one validation scenario")
    parser.add_argument("--session-events", required=True, help="Path to exported session-events JSON")
    parser.add_argument("--status-artifact", required=True, help="Path to captured .cortex/status.json")
    parser.add_argument("--output-dir", required=True, help="Adapter fixture directory to write into")
    parser.add_argument(
        "--project-root",
        help="Optional absolute project root used for path sanitization",
    )
    return parser.parse_args(argv)


def _validate_metadata(metadata: dict[str, Any]) -> None:
    missing_top = [key for key in _REQUIRED_TOP_LEVEL_KEYS if key not in metadata]
    if missing_top:
        raise SystemExit("metadata missing required keys: " + ", ".join(missing_top))
    adapter = metadata.get("adapter")
    if adapter not in VALIDATION_ADAPTERS:
        raise SystemExit(
            "metadata.adapter must be one of: " + ", ".join(VALIDATION_ADAPTERS)
        )
    scenario = metadata.get("scenario")
    allowed_scenarios = evidence_scenarios(str(adapter))
    if scenario not in allowed_scenarios:
        raise SystemExit(
            "metadata.scenario must be one of: " + ", ".join(allowed_scenarios)
        )
    for path in _REQUIRED_NESTED_KEYS:
        cursor: Any = metadata
        for token in path:
            if not isinstance(cursor, dict) or token not in cursor:
                raise SystemExit("metadata missing required field: " + ".".join(path))
            cursor = cursor[token]
    captured_with = metadata["provenance"]["captured_with"]
    if not isinstance(captured_with, dict):
        raise SystemExit("metadata.provenance.captured_with must be an object")
    missing_capture = [key for key in _REQUIRED_CAPTURED_WITH_KEYS if key not in captured_with]
    if missing_capture:
        raise SystemExit(
            "metadata.provenance.captured_with missing required keys: "
            + ", ".join(missing_capture)
        )


def _load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def _write_json(path: Path, payload: Any) -> None:
    path.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def _sanitize_value(
    value: Any,
    *,
    project_root: Path | None,
    project_label: str,
    raw_session_id: str,
    session_id_label: str,
) -> Any:
    if isinstance(value, str):
        return _sanitize_string(
            value,
            project_root=project_root,
            project_label=project_label,
            raw_session_id=raw_session_id,
            session_id_label=session_id_label,
        )
    if isinstance(value, list):
        return [
            _sanitize_value(
                item,
                project_root=project_root,
                project_label=project_label,
                raw_session_id=raw_session_id,
                session_id_label=session_id_label,
            )
            for item in value
        ]
    if isinstance(value, dict):
        return {
            str(key): _sanitize_value(
                nested,
                project_root=project_root,
                project_label=project_label,
                raw_session_id=raw_session_id,
                session_id_label=session_id_label,
            )
            for key, nested in value.items()
        }
    return value


def _sanitize_string(
    value: str,
    *,
    project_root: Path | None,
    project_label: str,
    raw_session_id: str,
    session_id_label: str,
) -> str:
    text = str(value).replace("\\", "/")
    if raw_session_id:
        text = text.replace(raw_session_id, session_id_label)
    if project_root is not None:
        root_tokens = {
            str(project_root).replace("\\", "/"),
            project_root.as_posix(),
        }
        for token in sorted(root_tokens, key=len, reverse=True):
            if token:
                text = text.replace(token, project_label)
    for pattern in _POSIX_ABSOLUTE_PATH_RES:
        text = pattern.sub(_replace_absolute_path, text)
    text = _WINDOWS_ABSOLUTE_PATH_RE.sub(_replace_absolute_path, text)
    for token in _LOCAL_IDENTITY_TOKENS:
        text = re.sub(re.escape(token), "local_operator", text, flags=re.IGNORECASE)
    return text


def _replace_absolute_path(match: re.Match[str]) -> str:
    token = match.group(0).replace("\\", "/")
    name = Path(token).name or "path"
    return f"local_artifact/{name}"


def _hook_sequence_from_events(payload: Any) -> list[str]:
    if not isinstance(payload, dict):
        return []
    events = payload.get("events")
    if not isinstance(events, list):
        return []
    hooks: list[str] = []
    for item in events:
        if not isinstance(item, dict):
            continue
        hook = str(item.get("hook") or "").strip()
        if hook:
            hooks.append(hook)
    return hooks


def _update_provenance(
    *,
    output_dir: Path,
    adapter: str,
    scenario: str,
    captured_at_utc: str,
    captured_with: dict[str, Any],
    source: str,
    sanitized_fields: list[str],
    raw_capture_sha256: str,
    operator_notes: str,
    artifact_names: tuple[str, ...],
) -> None:
    provenance_path = output_dir / "PROVENANCE.json"
    if provenance_path.exists():
        payload = _load_json(provenance_path)
    else:
        payload = {
            "schema_version": PROVENANCE_SCHEMA_VERSION,
            "adapter": adapter,
            "artifacts": {},
        }
    if not isinstance(payload, dict):
        raise SystemExit("existing PROVENANCE.json must decode to a JSON object")
    payload.setdefault("schema_version", PROVENANCE_SCHEMA_VERSION)
    payload["adapter"] = adapter
    artifacts = payload.setdefault("artifacts", {})
    if not isinstance(artifacts, dict):
        raise SystemExit("PROVENANCE.json artifacts field must be an object")
    for artifact_name in artifact_names:
        artifacts[artifact_name] = {
            "scenario": scenario,
            "source": source,
            "captured_with": {
                "cli": str(captured_with["cli"]),
                "model": str(captured_with["model"]),
            },
            "captured_at_utc": captured_at_utc,
            "raw_capture_sha256": raw_capture_sha256,
            "sanitized_fields": list(sanitized_fields),
            "operator_notes": operator_notes,
        }
    _write_json(provenance_path, payload)


if __name__ == "__main__":
    raise SystemExit(main())
