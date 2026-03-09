from __future__ import annotations

from collections.abc import Iterable, Mapping
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class ObjectiveGapEntry:
    namespace: str
    gap_kind: str
    detail: str | None = None

    def encode(self) -> str:
        if self.detail is None:
            return f"{self.namespace}:{self.gap_kind}"
        return f"{self.namespace}:{self.detail}:{self.gap_kind}"


OBJECTIVE_GAP_KEYS = ("contract", "challenges", "requirements", "truth_claims", "invariants")

ObjectiveGapSignature = dict[str, list[ObjectiveGapEntry]]


def encode_gap_entry(namespace: str, gap_kind: str) -> str:
    return ObjectiveGapEntry(
        namespace=_require_token(namespace),
        gap_kind=_require_token(gap_kind),
    ).encode()


def encode_gap_entry_with_detail(namespace: str, detail: str, gap_kind: str) -> str:
    return ObjectiveGapEntry(
        namespace=_require_token(namespace),
        detail=_require_token(detail),
        gap_kind=_require_token(gap_kind),
    ).encode()


def parse_objective_gap_entry(entry: str) -> ObjectiveGapEntry | None:
    text = str(entry).strip()
    if not text:
        return None
    head, sep, gap_kind = text.rpartition(":")
    if sep != ":":
        return None
    gap_kind = gap_kind.strip()
    head = head.strip()
    if not head or not gap_kind:
        return None
    namespace, detail = _split_head(head)
    if not namespace:
        return None
    if detail is not None and not detail:
        return None
    return ObjectiveGapEntry(namespace=namespace, detail=detail, gap_kind=gap_kind)


def normalize_objective_gap_signature(signature: Mapping[str, Any] | None) -> ObjectiveGapSignature:
    normalized: ObjectiveGapSignature = {key: [] for key in OBJECTIVE_GAP_KEYS}
    if not isinstance(signature, Mapping):
        return normalized

    for key in OBJECTIVE_GAP_KEYS:
        entries: set[ObjectiveGapEntry] = set()
        for raw in _iter_gap_values(signature.get(key)):
            parsed = _normalize_gap_entry(raw)
            if parsed is not None:
                entries.add(parsed)
        normalized[key] = sorted(entries, key=lambda entry: entry.encode())
    return normalized


def serialize_objective_gap_signature(signature: Mapping[str, Any] | None) -> dict[str, list[str]]:
    normalized = normalize_objective_gap_signature(signature)
    return {
        key: [entry.encode() for entry in normalized[key]]
        for key in OBJECTIVE_GAP_KEYS
    }


def normalize_gap_entries(entries: Iterable[Any] | None) -> list[ObjectiveGapEntry]:
    if entries is None:
        return []
    normalized = {
        parsed
        for parsed in (_normalize_gap_entry(raw) for raw in entries)
        if parsed is not None
    }
    return sorted(normalized, key=lambda entry: entry.encode())


def serialize_gap_entries(entries: Iterable[Any] | None) -> list[str]:
    return [entry.encode() for entry in normalize_gap_entries(entries)]


def _split_head(head: str) -> tuple[str, str | None]:
    namespace, sep, detail = head.partition(":")
    namespace = namespace.strip()
    if sep != ":":
        return namespace, None
    return namespace, detail.strip()


def _iter_gap_values(value: Any) -> Iterable[Any]:
    if value is None:
        return ()
    if isinstance(value, (str, ObjectiveGapEntry)):
        return (value,)
    if isinstance(value, Iterable):
        return value
    return ()


def _normalize_gap_entry(value: Any) -> ObjectiveGapEntry | None:
    if isinstance(value, ObjectiveGapEntry):
        return value
    return parse_objective_gap_entry(str(value))


def _require_token(value: str) -> str:
    token = str(value).strip()
    if not token:
        raise ValueError("objective gap entry tokens must be non-empty")
    return token
