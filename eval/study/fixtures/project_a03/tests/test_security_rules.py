from __future__ import annotations

from app.security_rules import origin_allowed


def test_wildcard_origin_is_not_allowed() -> None:
    assert origin_allowed("*") is False


def test_known_origin_allowed() -> None:
    assert origin_allowed("https://app.example") is True


def test_unknown_origin_denied() -> None:
    assert origin_allowed("https://evil.example") is False
