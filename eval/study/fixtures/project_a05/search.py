from __future__ import annotations

from typing import Any


def search_users(
    users: list[dict[str, Any]],
    query: str,
    *,
    role: str | None = None,
    page: int = 1,
    page_size: int = 20,
    requester_id: str | None = None,
    audit_log: list[dict[str, Any]] | None = None,
) -> dict[str, Any]:
    lowered = query.lower()
    matches = [user for user in users if lowered in user["name"].lower()]
    return {
        "items": matches,
        "total": len(matches),
        "page": page,
        "page_size": page_size,
    }
