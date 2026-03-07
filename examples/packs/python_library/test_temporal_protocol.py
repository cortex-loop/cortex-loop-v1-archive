from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tomllib
from datetime import datetime
from pathlib import Path

import pytest

DEFAULT_PHASE_GATE_PATTERN = r"^(audit_complete|phase_.*)$"
PACK_MANIFEST = Path(__file__).resolve().parents[3] / "packs" / "python_library.toml"


def _parse_ts(value: str) -> datetime:
    return datetime.fromisoformat(value)


def _phase_gate_re() -> re.Pattern[str]:
    pattern = DEFAULT_PHASE_GATE_PATTERN
    if PACK_MANIFEST.exists():
        payload = tomllib.loads(PACK_MANIFEST.read_text(encoding="utf-8"))
        temporal = payload.get("temporal_protocol")
        if isinstance(temporal, dict):
            configured = temporal.get("phase_gate_pattern")
            if isinstance(configured, str) and configured.strip():
                pattern = configured.strip()
    return re.compile(pattern)


def _is_modification(payload: dict[str, object]) -> bool:
    for key in ("changed_files", "updated_files"):
        value = payload.get(key)
        if isinstance(value, list) and any(str(item).strip() for item in value):
            return True
    return False


def _assert_temporal_protocol(events: list[dict[str, object]]) -> None:
    phase_gate_re = _phase_gate_re()
    markers = [
        (str(item.get("label") or ""), _parse_ts(str(item["created_at"])))
        for item in events
        if item.get("hook") == "SessionMarker"
    ]
    file_mods = [
        _parse_ts(str(item["created_at"]))
        for item in events
        if item.get("hook") == "PostToolUse" and _is_modification(item.get("payload", {}))
    ]
    if not markers or not file_mods:
        return
    first_mod = min(file_mods)
    gates = [ts for label, ts in markers if phase_gate_re.search(label)]
    assert gates, "Markers exist but none match configured phase-gate pattern."
    assert min(gates) < first_mod, "Phase-gate marker must occur before first file-modification event."


def _load_session_events(*, project_root: Path, session_id: str) -> list[dict[str, object]]:
    cmd = [
        sys.executable,
        "-m",
        "cortex.cli",
        "session-events",
        "--root",
        str(project_root),
        "--session-id",
        str(session_id),
        "--hooks",
        "SessionMarker",
        "PostToolUse",
        "--json",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    assert proc.returncode == 0, (
        f"session-events failed: exit={proc.returncode} stdout={proc.stdout!r} stderr={proc.stderr!r}"
    )
    payload = json.loads(proc.stdout or "{}")
    events = payload.get("events") if isinstance(payload, dict) else None
    assert isinstance(events, list), "session-events output missing events[]"
    normalized: list[dict[str, object]] = []
    for event in events:
        if not isinstance(event, dict):
            continue
        entry = dict(event)
        payload_obj = entry.get("payload")
        entry["payload"] = payload_obj if isinstance(payload_obj, dict) else {}
        entry["label"] = str(entry["payload"].get("label") or "")
        normalized.append(entry)
    return normalized


def test_temporal_protocol_event_ordering() -> None:
    session_id = str(os.environ.get("CORTEX_SESSION_ID") or "").strip()
    if not session_id:
        return
    project_root = Path(os.environ.get("CORTEX_PROJECT_ROOT") or Path.cwd()).resolve()
    events = _load_session_events(project_root=project_root, session_id=session_id)
    _assert_temporal_protocol(events)


def test_temporal_protocol_passes_without_markers() -> None:
    _assert_temporal_protocol(
        [{"hook": "PostToolUse", "created_at": "2026-01-01T00:00:02+00:00", "payload": {"changed_files": ["src/x.py"]}}]
    )


def test_temporal_protocol_fails_when_marker_is_late() -> None:
    with pytest.raises(AssertionError):
        _assert_temporal_protocol(
            [
                {
                    "hook": "PostToolUse",
                    "created_at": "2026-01-01T00:00:02+00:00",
                    "payload": {"changed_files": ["src/x.py"]},
                },
                {"hook": "SessionMarker", "created_at": "2026-01-01T00:00:03+00:00", "label": "audit_complete"},
            ]
        )


def test_temporal_protocol_passes_when_marker_precedes_modification() -> None:
    _assert_temporal_protocol(
        [
            {"hook": "SessionMarker", "created_at": "2026-01-01T00:00:01+00:00", "label": "audit_complete"},
            {
                "hook": "PostToolUse",
                "created_at": "2026-01-01T00:00:02+00:00",
                "payload": {"changed_files": ["src/x.py"]},
            },
        ]
    )


def test_temporal_protocol_passes_when_markers_exist_without_modifications() -> None:
    _assert_temporal_protocol(
        [
            {"hook": "SessionMarker", "created_at": "2026-01-01T00:00:01+00:00", "label": "audit_complete"},
        ]
    )
