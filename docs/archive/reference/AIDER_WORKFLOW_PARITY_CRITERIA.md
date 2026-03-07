# Non-Repo-Map Aider Workflow Parity Criteria

This document locks the objective criteria for the non-repo-map Aider workflow parity track (AW-0 through AW-6).

Companion to: `docs/REPOMAP_PARITY_CRITERIA.md` (repo-map gates, already complete).

## Scope

Parity means the Cortex kernel can drive an Aider-adapter session with comparable workflow reliability to a Claude-adapter session for the non-repo-map surfaces: adapter normalization, retry semantics, tool safety, language coverage, and state durability.

## Non-claims (explicit)

- This track does not re-open repo-map parity gates (already complete with evidence).
- This track does not claim feature parity with Aider's full CLI/UI surface.
- This track does not claim pack ecosystem readiness (PK-* is a separate track).
- "Parity" here means deterministic, contract-tested behavior — not identical implementation.

## Required gates

### Gate 1 — Adapter contract maturity (AW-1)

- AiderAdapter normalizes all documented event names to canonical kernel events.
- Malformed and missing payload fields produce deterministic defaults (no exceptions).
- Alias coverage is tested for every documented event name.
- Evidence packet: `docs/evidence/aider-workflow/aw1-adapter-contract.md`.

### Gate 2 — ACI retry loop (AW-2)

- Retryable tool-failure classes (shape/range/format errors) get bounded corrective retry.
- Non-retryable and policy failures (invariant violation, stop-gate failure) get hard-stop.
- Retry budget is deterministic and regression-tested.
- No retry dilutes hard-gate enforcement (invariants, challenges remain terminal).
- Evidence packet: `docs/evidence/aider-workflow/aw2-retry-loop.md`.

### Gate 3 — Tool blocklist (AW-3)

- Interactive/hanging tool invocations are denied deterministically.
- Allow/deny behavior is configurable via `cortex.toml`.
- Fail-closed for disallowed invocations (no silent pass-through).
- All blocked tool classes are explicit (no hidden aliases).
- Evidence packet: `docs/evidence/aider-workflow/aw3-tool-blocklist.md`.

### Gate 4 — Language pack coverage (AW-4)

- Tree-sitter parser covers priority languages beyond current set.
- Parser regression tests exist for each newly added language.
- At least one mixed-language evidence packet shows quality retention.
- Artifact contract (`repomap_artifact_v1`) remains stable.
- Evidence packet: `docs/evidence/aider-workflow/aw4-language-pack.md`.

### Gate 5 — State-engine decision (AW-5)

- Stress/replay tests run against current SQLite store path.
- Decision packet exists: implement checkpoint/state-engine graft now OR defer with explicit trigger thresholds.
- If deferred, thresholds are measurable and documented.
- Evidence packet: `docs/evidence/aider-workflow/aw5-state-engine-decision.md`.

### Gate 6 — Exit report (AW-6)

- Gate-by-gate PASS/FAIL report published.
- Status docs (`README.md`, `docs/SHARE_STATUS.md`, `todos.md`) updated atomically.
- No contradictory claims across truth files.
- Evidence packet: `docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md`.

## Exit decision

Non-repo-map Aider workflow parity is complete only when gates 1–6 all pass simultaneously.

If any gate fails, the track status remains "in progress" and the failing gate must be documented in the exit report with remediation path.

## Alignment

This criteria doc is synchronized with:
- `todos.md` section "Next Track — Non-Repo-Map Aider Workflow Parity"
- `docs/SHARE_STATUS.md` "Not claimed yet" table
- `README.md` "Not Yet Claimed" table
