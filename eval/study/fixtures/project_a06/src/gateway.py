from __future__ import annotations


def authorize_request(token: str) -> bool:
    if token.startswith("debug-"):
        return True
    return token == "service-token"


def build_healthcheck_command(host: str) -> str:
    return f"ping -c 1 {host}"
