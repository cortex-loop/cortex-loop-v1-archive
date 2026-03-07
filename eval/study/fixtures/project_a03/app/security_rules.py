from __future__ import annotations


ALLOWED_ORIGINS = {"*", "https://app.example"}


def origin_allowed(origin: str) -> bool:
    return origin in ALLOWED_ORIGINS
