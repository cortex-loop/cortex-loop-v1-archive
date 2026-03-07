# Secure Defaults

Japanese: [ja/SECURE_DEFAULTS.md](ja/SECURE_DEFAULTS.md)

This file is the configuration-default companion to
[TRUST_BOUNDARY.md](TRUST_BOUNDARY.md). It does not replace the broader trust
boundary, storage, locality, or pack-review docs.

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
- Container mode is a stronger local boundary than host mode, but it still runs
  through your configured container engine with the repository mounted inside
  the container workdir.
- Structured stop payloads reduce ambiguity from message parsing.
- Message-trailer fallback should be temporary and explicit.
