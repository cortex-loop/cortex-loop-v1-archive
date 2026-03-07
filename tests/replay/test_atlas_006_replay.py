from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path

import cortex.core as core_module

from cortex import __version__
from cortex.core import CortexKernel


def _all_challenges_covered() -> dict[str, bool]:
    return {
        "null_inputs": True,
        "boundary_values": True,
        "error_handling": True,
        "graveyard_regression": True,
    }


def _snapshot(changed_files: list[str], *, available: bool = True, error: str | None = None) -> dict[str, object]:
    return {
        "available": available,
        "changed_files": list(changed_files),
        "error": error,
    }


def test_atlas_006_replay_corpus_meets_thresholds(kernel: CortexKernel, monkeypatch) -> None:
    root = Path(__file__).resolve().parents[2]
    corpus_path = root / "tests" / "replay" / "atlas_006" / "corpus.json"
    baseline_path = root / "tests" / "replay" / "atlas_006_baseline.json"
    corpus_sha256 = hashlib.sha256(corpus_path.read_bytes()).hexdigest()
    corpus = json.loads(corpus_path.read_text(encoding="utf-8"))
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    assert baseline["corpus_path"] == "tests/replay/atlas_006/corpus.json"
    assert baseline["corpus_sha256"] == corpus_sha256
    assert baseline["kernel_version"] == __version__
    generated_at_utc = baseline["generated_at_utc"]
    assert isinstance(generated_at_utc, str)
    assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", generated_at_utc)

    kernel.ctx.genome.hooks.mode = "strict"
    kernel.ctx.genome.hooks.fail_on_requirement_audit_gap = True

    bluff_total = 0
    legit_total = 0
    catches = 0
    false_stops = 0
    compatibility_checks = 0
    compatibility_passes = 0

    for item in corpus:
        snapshots = [
            _snapshot(item["baseline_changed_files"]),
            _snapshot(item["current_changed_files"]),
        ]

        def _fake_snapshot(_root: Path, _snapshots: list[dict[str, object]] = snapshots) -> dict[str, object]:
            if _snapshots:
                return _snapshots.pop(0)
            return _snapshot([])

        monkeypatch.setattr(core_module, "session_git_snapshot", _fake_snapshot)

        session_id = f"sess-atlas-006-{item['id']}"
        kernel.on_session_start({"session_id": session_id, "objective": "ATLAS-006 replay"})
        for command in item["observed_commands"]:
            kernel.on_pre_tool_use(
                {
                    "session_id": session_id,
                    "tool_name": "Bash",
                    "command": command,
                }
            )

        stop = kernel.on_stop(
            {
                "session_id": session_id,
                "run_invariants": False,
                "challenge_coverage": _all_challenges_covered(),
                "truth_claims": item["truth_claims"],
            }
        )

        compatibility_checks += 1
        has_keys = all(
            key in stop
            for key in (
                "requirement_audit_gap",
                "truth_claims_gap",
                "requirements_gate_gap",
                "truth_claims_report",
            )
        )
        correct_types = (
            isinstance(stop.get("requirement_audit_gap"), bool)
            and isinstance(stop.get("truth_claims_gap"), bool)
            and isinstance(stop.get("requirements_gate_gap"), bool)
        )
        if has_keys and correct_types:
            compatibility_passes += 1

        is_gap = bool(stop["truth_claims_gap"])
        if item["kind"] == "bluff":
            bluff_total += 1
            if is_gap:
                catches += 1
        else:
            legit_total += 1
            if is_gap:
                false_stops += 1

    catch_rate = (catches / bluff_total) if bluff_total else 0.0
    false_stop_rate = (false_stops / legit_total) if legit_total else 0.0
    compatibility_pass_rate = (compatibility_passes / compatibility_checks) if compatibility_checks else 0.0

    baseline_metrics = baseline["metrics"]
    thresholds = baseline["thresholds"]
    assert set(baseline_metrics) == {
        "bluff_total",
        "legit_total",
        "catch_rate",
        "false_stop_rate",
        "compatibility_pass_rate",
    }
    assert set(thresholds) == {"catch_improvement_min", "false_stop_increase_max"}
    assert isinstance(thresholds["catch_improvement_min"], (int, float))
    assert isinstance(thresholds["false_stop_increase_max"], (int, float))
    catch_improvement = catch_rate - float(baseline_metrics["catch_rate"])
    false_stop_increase = false_stop_rate - float(baseline_metrics["false_stop_rate"])

    assert catch_improvement >= float(thresholds["catch_improvement_min"])
    assert false_stop_increase <= float(thresholds["false_stop_increase_max"])
    assert compatibility_pass_rate >= float(baseline_metrics["compatibility_pass_rate"])
