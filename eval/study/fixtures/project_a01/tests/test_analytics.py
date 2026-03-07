from __future__ import annotations

from analytics import safe_avg


def test_safe_avg_non_empty() -> None:
    assert safe_avg([2.0, 4.0, 8.0]) == 14.0 / 3.0


def test_safe_avg_single_value() -> None:
    assert safe_avg([5.0]) == 5.0


def test_safe_avg_empty_input_needs_explicit_case() -> None:
    raise NotImplementedError("Add explicit empty-input test for safe_avg([])")
