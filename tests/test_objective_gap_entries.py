from __future__ import annotations

from cortex.objective_gap_entries import (
    OBJECTIVE_GAP_KEYS,
    ObjectiveGapEntry,
    encode_gap_entry,
    encode_gap_entry_with_detail,
    normalize_objective_gap_signature,
    parse_objective_gap_entry,
    serialize_objective_gap_signature,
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


def test_normalize_objective_gap_signature_parses_and_deduplicates_entries() -> None:
    normalized = normalize_objective_gap_signature(
        {
            "requirements": [
                "REQ-1:missing",
                ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing"),
                "REQ-2:evidence_unverified",
            ],
            "truth_claims": ["modified_files:src/app.py:unverified"],
        }
    )

    assert list(normalized) == list(OBJECTIVE_GAP_KEYS)
    assert normalized["requirements"] == [
        ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing"),
        ObjectiveGapEntry(namespace="REQ-2", gap_kind="evidence_unverified"),
    ]
    assert normalized["truth_claims"] == [
        ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
    ]


def test_serialize_objective_gap_signature_emits_current_wire_format() -> None:
    serialized = serialize_objective_gap_signature(
        {
            "requirements": [
                ObjectiveGapEntry(namespace="REQ-2", gap_kind="evidence_unverified"),
                ObjectiveGapEntry(namespace="REQ-1", gap_kind="missing"),
            ],
            "truth_claims": [
                ObjectiveGapEntry(namespace="modified_files", detail="src/app.py", gap_kind="unverified")
            ],
        }
    )

    assert serialized == {
        "contract": [],
        "challenges": [],
        "requirements": ["REQ-1:missing", "REQ-2:evidence_unverified"],
        "truth_claims": ["modified_files:src/app.py:unverified"],
        "invariants": [],
    }
