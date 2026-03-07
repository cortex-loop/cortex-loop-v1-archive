# Launch Site Copy

This file is the repo-controlled authority for external launch-site runtime,
quickstart, trust, and extension copy.

The site must not say more than this file and the linked proof surfaces can
support.

## Runtime Status

| Runtime | Status | Site-facing truth |
| --- | --- | --- |
| Claude Code | `Shipped` | Strongest current runtime. The truthful boundary is live-proven; remaining caveats are minor. |
| Gemini CLI | `Shipped with watchlist` | The truthful boundary is live-proven. One operational watchlist remains: blocked malformed stops can leave Gemini CLI resident until operator termination. |
| OpenAI Codex App Server | `Experimental` | Several critical paths are proven on the latest stable surface, but positive strict close is still not dependable enough for broader support. |

Status labels:

- `Shipped`: live-proven on the shared harness; remaining caveats are non-critical.
- `Shipped with watchlist`: live-proven, but one named runtime quirk still creates real operator risk.
- `Experimental`: several important paths are proven, but one boundary-critical guarantee remains unproven or unstable.

Runtime proof path:

- [ADAPTERS.md](ADAPTERS.md)
- [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)
- committed provenance under `tests/fixtures/adapter_validation/`

## Quickstart

Default public install:

```bash
pipx install cortex-loop
cortex init
cortex runtime install --profile claude
```

Supported advanced alternative:

```bash
uv tool install cortex-loop
```

Before `cortex check`, choose the baseline that matches the machine:

- trusted local repository without Docker:
  - `pipx inject cortex-loop pytest`
  - `uv tool install --with pytest cortex-loop`
  - switch `trust_profile = "trusted"` and `execution_mode = "host"` in
    `cortex.toml`
- untrusted or container baseline:
  - keep the defaults
  - ensure `docker` is on `PATH`

Then run:

```bash
cortex check
```

Quickstart proof path:

- [INSTALL.md](INSTALL.md)
- [../START_HERE.md](../START_HERE.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

## Trust Boundary

Site-facing truth:

- Cortex executes local hook entrypoints, local invariant suites, and optional
  local containerized invariant runs.
- Cortex stores local enforcement artifacts under `.cortex/` plus the runtime
  wiring files written by `cortex runtime install`.
- Cortex does not upload `.cortex` state or hook/session artifacts by itself.
- Host invariant execution is acceptable only for trusted repositories.
- Untrusted repositories should stay on the container baseline.

Important boundary:

- the runtime you install may contact its own vendor
- the container engine may pull images
- package managers may contact package indexes

Those are not a separate Cortex telemetry path.

Trust proof path:

- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- [../SECURITY.md](../SECURITY.md)

## Packs And Extensions

Site-facing truth:

- a pack is a manifest-first way to teach Cortex what good looks like in a
  specific domain without changing the kernel
- packs extend challenge coverage, invariant suites, tool policies, and
  temporal protocol patterns through the existing stop path
- official packs are curated and manually reviewed
- local/private packs are supported, but the user reviews and trusts them
- there is no public registry or plugin marketplace story in `0.1`

Extension proof path:

- [../packs/README.md](../packs/README.md)
- [PACK_POLICY.md](PACK_POLICY.md)
