# Secure Defaults

## Recommended baseline (trusted repo)

- `project.trust_profile = "trusted"`
- `invariants.execution_mode = "host"`
- `hooks.require_structured_stop_payload = true`
- `hooks.allow_message_stop_fallback = false`

## Recommended baseline (untrusted repo)

- `project.trust_profile = "untrusted"`
- `invariants.execution_mode = "container"`
- pin `container_engine`, `container_image`, and `container_workdir`
- keep structured stop payload requirements enabled

## Why

- Host-mode invariants execute arbitrary test code on your machine.
- `trust_profile = "untrusted"` + host execution is blocked by policy.
- Structured stop payloads reduce ambiguity from message parsing.
- Message-trailer fallback should be temporary and explicit.
