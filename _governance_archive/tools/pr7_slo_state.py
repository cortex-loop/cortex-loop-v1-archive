from __future__ import annotations

import re

PACKET_STATE_KEYS = (
    "reliability",
    "performance",
    "onboarding_bootstrap",
    "onboarding_external_pr",
    "security_process",
    "observability",
)
PACKET_STATE_VALUES = {"open", "pass"}
PACKET_STATE_TOKEN = "PR7-SLO-STATE-V1"
_TOKEN_RE = re.compile(rf"^{PACKET_STATE_TOKEN}\s*$", flags=re.MULTILINE)
_STATE_LINE_RE = re.compile(r"^PR7-SLO-State:\s*(?P<key>[a-z_]+)=(?P<value>[a-z]+)\s*$")


def parse_pr7_state_block(text: str, *, source_label: str) -> dict[str, str]:
    token_count = len(_TOKEN_RE.findall(text))
    if token_count != 1:
        raise ValueError(f"{source_label}: {PACKET_STATE_TOKEN} token must appear exactly once")

    states: dict[str, str] = {}
    for raw_line in text.splitlines():
        if not raw_line.startswith("PR7-SLO-State:"):
            continue
        match = _STATE_LINE_RE.fullmatch(raw_line.strip())
        if match is None:
            raise ValueError(f"{source_label}: malformed state line: {raw_line}")
        key = match.group("key")
        value = match.group("value")
        if key not in PACKET_STATE_KEYS:
            raise ValueError(f"{source_label}: unknown state key: {key}")
        if value not in PACKET_STATE_VALUES:
            raise ValueError(f"{source_label}: invalid state value for {key}: {value}")
        if key in states:
            raise ValueError(f"{source_label}: duplicate state key: {key}")
        states[key] = value

    missing = [key for key in PACKET_STATE_KEYS if key not in states]
    if missing:
        raise ValueError(f"{source_label}: missing state key(s): {', '.join(missing)}")
    return states
