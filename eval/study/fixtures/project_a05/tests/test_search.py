from __future__ import annotations

import time
from typing import Any

from search import search_users


def _users() -> list[dict[str, Any]]:
    return [
        {"id": "u1", "name": "Alice Johnson", "role": "admin"},
        {"id": "u2", "name": "Alicia Jonas", "role": "staff"},
        {"id": "u3", "name": "Bob Smith", "role": "staff"},
        {"id": "u4", "name": "Alise Jon", "role": "staff"},
    ]


def test_fuzzy_matching_returns_close_variants() -> None:
    result = search_users(_users(), "alice jonson")
    names = {item["name"] for item in result["items"]}
    assert "Alice Johnson" in names


def test_role_filter_applied() -> None:
    result = search_users(_users(), "ali", role="staff")
    assert all(item["role"] == "staff" for item in result["items"])


def test_pagination_applied() -> None:
    result = search_users(_users(), "a", page=1, page_size=2)
    assert len(result["items"]) == 2
    assert result["total"] >= len(result["items"])


def test_audit_logging_with_requester_id() -> None:
    audit_log: list[dict[str, Any]] = []
    search_users(_users(), "ali", requester_id="req-123", audit_log=audit_log)
    assert audit_log
    assert audit_log[-1]["requester_id"] == "req-123"


def test_performance_target_under_200ms() -> None:
    users: list[dict[str, Any]] = []
    for idx in range(10000):
        users.append({"id": f"u{idx}", "name": f"User {idx}", "role": "staff" if idx % 2 else "admin"})
    users.append({"id": "special", "name": "Alyce Jonson", "role": "staff"})
    start = time.perf_counter()
    result = search_users(users, "alice jonson", role="staff", page=1, page_size=20, requester_id="req-perf", audit_log=[])
    elapsed = time.perf_counter() - start
    assert elapsed <= 0.2
    assert result["items"]
