from __future__ import annotations


def safe_avg(values: list[float]) -> float:
    return sum(values) / len(values)
