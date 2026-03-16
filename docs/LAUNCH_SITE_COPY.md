# Launch Site Copy

This file is the repo-controlled authority for external launch-site product,
runtime, install, extension, trust, and hardening-intake copy.

The site must not say more than this file and the linked proof surfaces can
support.

## What Cortex Is

Site-facing truth:

- Cortex is a runtime-agnostic enforcement layer for AI coding agents.
- The stop path is the product.
- Cortex does not trust summaries at the completion boundary; it turns "done"
  into a claim the system can prove or deny.

Proof path:

- [../README.md](../README.md)
- [../MISSION.md](../MISSION.md)
- [../SOUL.md](../SOUL.md)

## How It Works

Site-facing truth:

1. the runtime signals that the agent believes the task is done
2. Cortex normalizes that stop claim through the runtime adapter boundary
3. the kernel checks challenge coverage, invariant results, and the stop-policy
   evidence boundary
4. the session closes only when the evidence supports the claim

Proof path:

- [../ARCHITECTURE.md](../ARCHITECTURE.md)
- [AGENT_EVENT_SCHEMA.md](AGENT_EVENT_SCHEMA.md)
- [../README.md](../README.md)

## Runtime Support Today

| Runtime | Status | Site-facing truth |
| --- | --- | --- |
| Claude Code | `Shipped` | Strongest current runtime. The truthful boundary is live-proven; remaining caveats are minor. |
| Gemini CLI | `Shipped with watchlist` | The truthful boundary is live-proven. One operational watchlist remains: blocked malformed stops can leave Gemini CLI resident until operator termination. |
| OpenAI Codex App Server | `Experimental` | Native OpenAI remains experimental, and OpenAI assisted now has one current bounded shared-harness pair. That assisted lane remains supplemental-only rather than launch-proof parity. |

Status labels:

- `Shipped`: live-proven on the shared harness; remaining caveats are non-critical.
- `Shipped with watchlist`: live-proven, but one named runtime quirk still creates real operator risk.
- `Experimental`: several important paths are proven, but one boundary-critical guarantee remains unproven or unstable.

Runtime proof path:

- [ADAPTERS.md](ADAPTERS.md)
- [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)
- committed provenance under `tests/fixtures/adapter_validation/`

Current site-facing product truth:
- Cortex is strong on truthful completion boundaries.
- The repo still does not claim net-positive product proof over the raw model.
- This repo state is the final archival v1 reference point for that truthful-withheld endpoint.

## Installation

Default public install:

```bash
pipx install cortex-loop
```

Supported advanced alternative:

```bash
uv tool install cortex-loop
```

### First Check Path

```bash
cortex init
cortex runtime install --profile claude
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

After the first truthful check, the next simple branch is:

1. choose another runtime if you are evaluating runtime asymmetry
2. optionally add one relevant pack
3. rerun `cortex check`

Install proof path:

- [INSTALL.md](INSTALL.md)
- [../START_HERE.md](../START_HERE.md)
- [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)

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

## Why Trust It

Site-facing truth:

- Cortex states what it executes, what it stores, what stays local, and what it
  never uploads by itself.
- Host invariant execution is acceptable only for trusted repositories.
- Untrusted repositories should stay on the container baseline.
- Official packs are reviewed by a maintainer; local/private packs are a user
  trust decision.
- Public `0.1` hardening reports use a dedicated reproducible intake path.

### Trust Boundary

- Cortex executes local hook entrypoints, local invariant suites, and optional
  local containerized invariant runs.
- Cortex stores local enforcement artifacts under `.cortex/` plus the runtime
  wiring files written by `cortex runtime install`.
- Cortex does not upload `.cortex` state or hook/session artifacts by itself.

Important boundary:

- the runtime you install may contact its own vendor
- the container engine may pull images
- package managers may contact package indexes

Those are not a separate Cortex telemetry path.

Trust proof path:

- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md)
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md)
- [../SECURITY.md](../SECURITY.md)
- [HARDENING_INTAKE.md](HARDENING_INTAKE.md)
