# Kernel Math Next Slice Decision C-S-41

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after
  `C-S-40`.
- It is now consumed decision provenance after implementation in
  `docs/KERNEL_MATH_SLICE_C_S_41_AUDIT.md`.
- It is a decision artifact, not permission to widen the kernel.

## 1. Purpose

This note selects one exact implementation move from the clean boundary after
`C-S-40`.

The decision remains constrained by the locked working semantics:

- `S_t` belongs to transition input, not kernel-owned post-run state;
- `K_t = (H_t, D_t, M_t)` remains the canonical kernel object;
- top-level returned stop shape should increasingly separate kernel state from
  evidence/witness material;
- closure loses if one stronger bounded top-level shape reduction still
  remains.

## 2. Grounded Current Reality

- `observed`: after `C-S-40`, the returned stop object still carried a broad
  mix of evidence bundles and canonical kernel residue in
  `cortex/stop_runtime.py`.
- `observed`: there was no stronger remaining single primitive-removal seam
  than the first bounded split between kernel state and evidence.
- `observed`: `objective_gap_signature` still looked like canonical kernel
  residue, while `challenge_report`, `invariant_report`, `requirement_audit`,
  and `truth_claims` were now more honestly evidence/witness carriers.

## 3. Compared Candidates

### Candidate A — one more exact primitive removal

Why it is tempting:

- several individual nested fields had already been removed successfully.

Why it loses:

- from this boundary, the strongest mismatch was no longer a single derivable
  top-level field;
- the main defect was the broad mixed return shape itself.

### Candidate B — first bounded object split

Why it is viable:

- split canonical kernel residue from broad evidence bundles without redesigning
  the whole stop path;
- preserve the existing transition carrier for `S_t`;
- reduce top-level shape honestly under the locked semantics.

Winning bounded split:

- `StopPathKernelState(objective_gap_signature)`
- `StopPathEvidence(challenge_report, invariant_report, requirement_audit, truth_claims)`
- `StopPathTransition(stop_attempt_signature)`

### Candidate C — closure

Why closure is tempting:

- `session_status`, progress transport, and top-level `S_t` transport were
  already gone.

Why closure loses:

- the returned stop object was still broad enough that one stronger bounded
  shape-reduction move clearly beat closure.

## 4. Decision

The winning next slice is:

- `C-S-41 — first bounded split of stop kernel state from stop evidence`

Reason:

- it is the smallest honest move that reduces top-level stop-object shape from
  the current boundary;
- it respects the locked semantics without forcing a bigger redesign;
- it keeps humane/adaptor-facing explanation subordinate to canonical kernel
  meaning plus evidence witnesses.

## 5. Exact Implementation Seam

Target files:

- `cortex/stop_runtime.py`
- `cortex/core.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_41.md`
- `docs/KERNEL_MATH_SLICE_C_S_41_AUDIT.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Primitives expected to disappear:

- broad top-level `challenge_report`, `invariant_report`, `requirement_audit`,
  `truth_claims`, and `objective_gap_signature` transport directly on
  `StopPathOutcome`

Expected proof shape:

- `run(...)` returns a wrapper with explicit `kernel_state` and `evidence`
  carriers plus the existing `transition` carrier;
- boundary metadata, warnings, response payloads, and adapters preserve current
  outward behavior;
- no evidence-bundle redesign or semantic widening occurs.

Abort condition:

- if the split requires deleting or redesigning the evidence bundles
  themselves, reject it and reopen exact candidate selection honestly.
