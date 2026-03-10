# Kernel Math Next Slice Decision C-S-37

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_66.md`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_37_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Purpose

This note selects one exact `state / object-model structure` implementation
slice from the clean boundary after `C-F-66`.

The decision is constrained by the active closure gate:

- a new slice must still beat closure from the current boundary;
- it must remove one live primitive;
- it must preserve the hard boundary, bounded action set, and adapter-facing
  product truth;
- it must make humane and adapter-facing explanation more clearly a projection
  from canonical kernel state rather than a second stored transport layer.

## 2. Grounded Current Reality

- `observed`: `StopPathOutcome` still returns a broad mixed object in
  `cortex/stop_runtime.py:55-65`.
- `observed`: the invariant-side post-run transports have been reduced
  aggressively already:
  - result-backed `diagnostics` no longer transport post-run truth and are
    rebuilt from results in `cortex/stop_runtime.py:818-865`;
  - `ok`, `had_errors`, and `recommend_revert` are already sanitized on the
    returned nested report in `cortex/stop_runtime.py:324-328`.
- `observed`: `_serialize_invariant_report(...)` still reads
  `invariant_report.configured_paths` directly in `cortex/stop_runtime.py:858`.
- `observed`: invariant configured paths are already canonical repo/genome
  configuration in `cortex/invariants.py:92` and `cortex/genome.py:199`; they
  are not emergent stop-time kernel state.
- `observed`: raw invariant `results` still carry humane and adapter-facing
  evidence, and remain actively consumed for outward explanation and repair
  targeting in `cortex/stop_runtime.py:823-865` and `cortex/stop_runtime.py:1318-1324`.

## 3. Compared Candidates

### Candidate A — remove post-run `InvariantReport.configured_paths` transport

Why it is viable:

- the field still rides on the returned stop object after stop-time reasoning;
- no post-run kernel decision depends on it directly;
- outward invariant-report serialization can derive the same configured-path
  list from canonical invariant configuration rather than transporting it as
  nested stop state;
- adapter-facing invariant explanation remains intact because configured paths
  are explanatory metadata, not the raw pass/fail evidence itself.

What would disappear:

- post-run `InvariantReport.configured_paths` transport through the returned
  stop object.

What must remain invariant:

- outward `invariant_report["configured_paths"]` stays unchanged;
- invariant raw `results` remain available for humane/adaptor-facing evidence;
- the hard verdict law and bounded action set remain unchanged.

### Candidate B — remove post-run `InvariantReport.results` transport

Why it is tempting:

- this would be a larger compression move inside the same nested report.

Why it loses:

- `results` still carry raw humane and adapter-facing evidence surfaced through
  the response payload and executive-memory recording path;
- removing them would force a broader redesign of how invariant evidence is
  preserved across the boundary, which is too large from this boundary and no
  longer the smallest honest move.

### Candidate C — closure

Why closure is tempting:

- the kernel object is materially smaller than it was;
- many post-run nested transports have already been converted to derived
  boundary projections.

Why closure loses:

- one clearer bounded state/object slice still remains;
- `InvariantReport.configured_paths` is still a live post-run transport that
  reads more like explanatory metadata than kernel-owned state, so the
  residual-seam gate does not yet pass.

## 4. Decision

The winning next slice is:

- `C-S-37 — remove post-run InvariantReport.configured_paths transport`

Reason:

- it is the cleanest surviving invariant-side post-run transport that still
  beats closure;
- it removes one live nested explanatory field without weakening adapter truth
  or humane outward evidence;
- it keeps the raw invariant evidence (`results`) intact while pushing another
  outward explanatory surface toward projection from canonical configuration.

## 5. Exact Implementation Seam

Target files:

- `cortex/stop_runtime.py`
- `tests/test_stop_runtime.py`
- `tests/test_core.py`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_37.md`
- `docs/KERNEL_MATH_SLICE_C_S_37_AUDIT.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Primitive expected to disappear:

- post-run `InvariantReport.configured_paths` transport through the returned
  stop object

Expected proof shape:

- `run(...)` returns an invariant report whose `configured_paths` no longer
  carry post-run truth;
- outward `invariant_report["configured_paths"]` remains unchanged through
  derivation from canonical invariant configuration;
- adapter/bridge-visible invariant payload shape remains unchanged.

## 6. Explicit Non-Goals

This slice must not:

- remove or redesign post-run `InvariantReport.results`;
- change adapter-visible invariant payload shape;
- change invariant pass/fail semantics;
- widen into challenge-report or requirement-audit redesign;
- change realization scores or runtime-strength claims without new evidence.
