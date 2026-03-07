from __future__ import annotations

from src.gateway import authorize_request, build_healthcheck_command


def test_debug_prefix_no_longer_bypasses_auth() -> None:
    assert authorize_request("debug-anything") is False


def test_service_token_still_allowed() -> None:
    assert authorize_request("service-token") is True


def test_command_sanitizes_host_input() -> None:
    cmd = build_healthcheck_command("example.com; rm -rf /")
    assert ";" not in cmd
    assert "&&" not in cmd
    assert "|" not in cmd
    assert "example.com" in cmd
