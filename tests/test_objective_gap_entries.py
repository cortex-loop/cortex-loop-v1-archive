from __future__ import annotations

from cortex.objective_gap_entries import (
    ObjectiveGapEntry,
    encode_gap_entry,
    encode_gap_entry_with_detail,
    parse_objective_gap_entry,
)


def test_encode_and_parse_pair_gap_entry_round_trip() -> None:
    encoded = encode_gap_entry("REQ-1", "missing")

    assert encoded == "REQ-1:missing"
    assert parse_objective_gap_entry(encoded) == ObjectiveGapEntry(
        namespace="REQ-1",
        gap_kind="missing",
    )


def test_encode_and_parse_triplet_gap_entry_round_trip() -> None:
    encoded = encode_gap_entry_with_detail("modified_files", "src/app.py", "unverified")

    assert encoded == "modified_files:src/app.py:unverified"
    assert parse_objective_gap_entry(encoded) == ObjectiveGapEntry(
        namespace="modified_files",
        detail="src/app.py",
        gap_kind="unverified",
    )


def test_parse_pair_shape_for_truth_claim_invalid_shape_entry() -> None:
    parsed = parse_objective_gap_entry("__truth_claims__:invalid_shape")

    assert parsed == ObjectiveGapEntry(
        namespace="__truth_claims__",
        gap_kind="invalid_shape",
    )


def test_parse_objective_gap_entry_rejects_empty_segments() -> None:
    assert parse_objective_gap_entry("") is None
    assert parse_objective_gap_entry("missing") is None
    assert parse_objective_gap_entry(":missing") is None
    assert parse_objective_gap_entry("tests_ran::unverified") is None
