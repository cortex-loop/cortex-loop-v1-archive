from __future__ import annotations

import json
from pathlib import Path

from cortex.challenges import ChallengeEnforcer
from cortex.genome import ChallengesConfig
from cortex.objective_gap_entries import ObjectiveGapEntry


def _coverage_all_true() -> dict[str, bool]:
    return {
        "null_inputs": True,
        "boundary_values": True,
        "error_handling": True,
        "graveyard_regression": True,
    }


def test_all_categories_covered_is_ok(store) -> None:
    enforcer = ChallengeEnforcer(store, ChallengesConfig())
    report = enforcer.evaluate("sess-1", _coverage_all_true())
    assert report.ok is True
    assert report.missing_categories == []
    assert all(r.covered for r in report.results)


def test_missing_category_returns_missing_list(store) -> None:
    enforcer = ChallengeEnforcer(store, ChallengesConfig())
    coverage = _coverage_all_true()
    coverage["graveyard_regression"] = False
    report = enforcer.evaluate("sess-1", coverage)
    assert report.ok is False
    assert report.missing_categories == ["graveyard_regression"]
    assert report.gap_entries == [
        ObjectiveGapEntry(namespace="graveyard_regression", gap_kind="uncovered")
    ]
    assert report.diagnostics[0]["gap_entries"] == [
        ObjectiveGapEntry(namespace="graveyard_regression", gap_kind="uncovered")
    ]
    assert report.to_dict()["gap_entries"] == ["graveyard_regression:uncovered"]
    assert report.to_dict()["diagnostics"][0]["gap_entries"] == ["graveyard_regression:uncovered"]
    assert report.diagnostics[0]["gap_characterization"] == "comprehension_gap"
    assert report.diagnostics[0]["distance_signal"] == "moderate"


def test_missing_category_keeps_report_present_gap_entries_canonical(store) -> None:
    enforcer = ChallengeEnforcer(store, ChallengesConfig())
    coverage = _coverage_all_true()
    coverage["null_inputs"] = False

    report = enforcer.evaluate("sess-gap-entries", coverage)

    assert report.missing_categories == ["null_inputs"]
    assert report.gap_entries == [ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncovered")]


def test_coerce_coverage_variants() -> None:
    covered, evidence = ChallengeEnforcer._coerce_coverage(True)
    assert covered is True and evidence == {}
    covered, evidence = ChallengeEnforcer._coerce_coverage({"covered": True, "tests": ["x"]})
    assert covered is True and evidence == {"tests": ["x"]}
    covered, evidence = ChallengeEnforcer._coerce_coverage(None)
    assert covered is False and evidence == {}


def test_store_records_results(store) -> None:
    enforcer = ChallengeEnforcer(store, ChallengesConfig())
    enforcer.evaluate("sess-1", _coverage_all_true())
    with store.connection() as conn:
        rows = conn.execute(
            "SELECT category, covered, evidence_json FROM challenge_results WHERE session_id = ?",
            ("sess-1",),
        ).fetchall()
    assert len(rows) == 4
    assert {row["category"] for row in rows} == {
        "null_inputs",
        "boundary_values",
        "error_handling",
        "graveyard_regression",
    }
    assert all(row["covered"] == 1 for row in rows)
    assert all(isinstance(json.loads(row["evidence_json"]), dict) for row in rows)


def test_config_audit_warns_when_builtin_categories_missing(store) -> None:
    cfg = ChallengesConfig(active_categories=["null_inputs", "error_handling"], require_coverage=True)
    enforcer = ChallengeEnforcer(store, cfg)

    report = enforcer.evaluate("sess-2", {"null_inputs": True, "error_handling": True})

    assert report.ok is True
    assert report.config_warnings
    assert "boundary_values" in report.config_warnings[0]
    assert "graveyard_regression" in report.config_warnings[0]


def test_challenges_does_not_validate_requirement_evidence_shape(store) -> None:
    cfg = ChallengesConfig(active_categories=["null_inputs"], require_coverage=True)
    enforcer = ChallengeEnforcer(store, cfg)
    report = enforcer.evaluate(
        "sess-boundary",
        {
            "null_inputs": {
                "covered": True,
                "requirement_audit": [{"id": "R1", "status": "pass", "evidence": []}],
            }
        },
    )
    assert report.ok is True
    assert report.missing_categories == []
    assert report.results[0].evidence["requirement_audit"][0]["id"] == "R1"


def test_verifiable_coverage_rejects_boolean_true_without_evidence(store, tmp_path: Path) -> None:
    cfg = ChallengesConfig(active_categories=["null_inputs"], require_coverage=True)
    enforcer = ChallengeEnforcer(store, cfg)
    report = enforcer.evaluate(
        "sess-verifiable-missing-evidence",
        {"null_inputs": True},
        require_verifiable_coverage=True,
        root=tmp_path,
        witness={"commands": [], "tools": []},
    )
    assert report.ok is False
    assert report.missing_categories == ["null_inputs"]
    assert report.gap_entries == [ObjectiveGapEntry(namespace="null_inputs", gap_kind="unverified")]
    assert report.to_dict()["gap_entries"] == ["null_inputs:unverified"]
    assert report.unverified_categories == ["null_inputs"]
    assert report.uncheckable_categories == []
    assert report.diagnostics[0]["gap_characterization"] == "execution_gap"


def test_verifiable_coverage_accepts_verified_path_evidence(store, tmp_path: Path) -> None:
    cfg = ChallengesConfig(active_categories=["null_inputs"], require_coverage=True)
    enforcer = ChallengeEnforcer(store, cfg)
    target = tmp_path / "src" / "app.py"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("ok\n", encoding="utf-8")
    report = enforcer.evaluate(
        "sess-verifiable-ok",
        {"null_inputs": {"covered": True, "evidence": ["src/app.py"]}},
        require_verifiable_coverage=True,
        root=tmp_path,
        witness={"commands": [], "tools": []},
    )
    assert report.ok is True
    assert report.missing_categories == []
    assert report.unverified_categories == []
    assert report.uncheckable_categories == []
    assert report.results[0].evidence["verification"]["status"] == "verified"


def test_verifiable_coverage_marks_uncheckable_when_root_missing(store) -> None:
    cfg = ChallengesConfig(active_categories=["null_inputs"], require_coverage=True)
    enforcer = ChallengeEnforcer(store, cfg)
    report = enforcer.evaluate(
        "sess-verifiable-uncheckable",
        {"null_inputs": {"covered": True, "evidence": ["cmd:pytest -q"]}},
        require_verifiable_coverage=True,
        root=None,
        witness={"commands": ["pytest -q"], "tools": ["command_execution"]},
    )
    assert report.ok is False
    assert report.missing_categories == ["null_inputs"]
    assert report.gap_entries == [ObjectiveGapEntry(namespace="null_inputs", gap_kind="uncheckable")]
    assert report.to_dict()["gap_entries"] == ["null_inputs:uncheckable"]
    assert report.unverified_categories == []
    assert report.uncheckable_categories == ["null_inputs"]
