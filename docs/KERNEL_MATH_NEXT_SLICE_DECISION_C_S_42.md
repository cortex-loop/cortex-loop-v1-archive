# Kernel Math Next Slice Decision C-S-42

Date: 2026-03-11

Status note:

- This note records the next exact implementation-slice decision after
  `C-S-41` and the post-`C-S-41` authority sync.
- It is a decision artifact, not permission to widen the kernel.
- It does not authorize evidence redesign, `C_t`/`O_t` embodiment, or adapter
  redesign.

## 1. Purpose

This note selects one exact implementation move from the clean boundary after
`C-S-41`.

The decision is constrained by the locked working semantics:

- `K_t = (H_t, D_t, M_t)` remains the canonical kernel object;
- `B_t = nu(H_t)` must become more explicit without reopening the semantic
  stack;
- `StopPathEvidence` and `StopPathTransition` must remain intact;
- a new slice must still clearly beat closure from the current boundary.

## 2. Grounded Current Reality

- `observed`: the stop path already returns
  `StopPathOutcome(kernel_state=..., evidence=...)` plus
  `StopPathTransition(stop_attempt_signature=...)` in
  `cortex/stop_runtime.py:61-82` and `cortex/stop_runtime.py:320-325`.
- `observed`: `kernel_state` still carries only `objective_gap_signature`, so
  the live `kernel_state` is still basically `D_t` residue rather than an
  explicit `K_t`, in `cortex/stop_runtime.py:62-77`.
- `observed`: hard verdict formation still consumes loose hard-fact inputs in
  `cortex/stop_policy.py:13-79` rather than one explicit hard-fact object.
- `observed`: downstream claim and control projections still reconstruct hard
  facts indirectly from `objective_gap_signature`, evidence bundles, and local
  helpers in `cortex/stop_runtime.py:338-628` and
  `cortex/stop_runtime.py:967-1047`.
- `observed`: no residue-only evidence trim now beats closure, but closure also
  loses because one stronger bounded semantic-object embodiment seam remains.

## 3. Compared Candidates

### Candidate A — carry explicit hard facts with kernel-owned state

Why it is viable:

- introduce `StopPathHardFacts` as the explicit `H_t` carrier;
- make `StopPathKernelState` closer to `(H_t, D_t)` instead of `D_t` residue
  alone;
- route `nu(H_t)` and downstream projection helpers from that explicit
  hard-fact object rather than reconstructing hard facts indirectly from
  evidence plus deficits;
- preserve `StopPathEvidence` and `StopPathTransition` unchanged.

What would disappear:

- loose hard-fact boolean transport into `compute_stop_outcome(...)`;
- repeated hard-fact re-derivation paths that currently rebuild verdict-relevant
  gate truth from `objective_gap_signature` plus evidence helpers.

### Candidate B — local hard-fact helper only

Why it is tempting:

- it is smaller than carrying a new object in kernel-owned state;
- it could make local verdict code easier to read without touching returned
  state shape.

Why it loses:

- it leaves `kernel_state` semantically as `D_t` residue rather than moving it
  toward `K_t`;
- it keeps `H_t` as local implementation structure instead of repo-legible
  kernel-owned state;
- it reduces local friction but does not remove the main clean-boundary
  ambiguity that still blocks closure.

### Candidate C — closure

Why closure is tempting:

- the stop path is already split into `kernel_state`, `evidence`, and
  `transition`;
- no further residue-only transport seam clearly beats closure.

Why closure loses:

- the code still cannot point to first-class `H_t`, `K_t`, `C_t`, or `O_t`
  objects;
- `nu(H_t)` is still implementation-shaped rather than embodied in explicit
  kernel-owned state;
- one bounded semantic-object embodiment seam still clearly improves the kernel
  more than closure would.

## 4. Decision

The winning next slice is:

- `C-S-42 — embody explicit hard facts inside kernel-owned stop state`

Reason:

- it is the smallest honest move that makes `nu(H_t)` explicit;
- it stops reconstructing hard facts indirectly from `D_t` plus evidence;
- it moves `kernel_state` toward actual `K_t` without widening into evidence,
  claim, output, or adapter redesign.

## 5. Exact Implementation Seam

Target files:

- `cortex/stop_runtime.py`
- `cortex/stop_policy.py`
- `cortex/core.py`
- `tests/test_stop_runtime.py`
- `tests/test_stop_policy.py`
- `tests/test_core.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_42.md`
- `docs/KERNEL_MATH_SLICE_C_S_42_AUDIT.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

Winning seam:

- add `StopPathHardFacts` as the explicit `H_t` carrier;
- carry that object inside `StopPathKernelState` beside
  `objective_gap_signature`;
- route `compute_stop_outcome(...)`, `session_status`, and bounded control
  projections from explicit hard facts instead of loose booleans and indirect
  helper reconstruction.

Invariants:

- preserve `StopPathEvidence` unchanged as the evidence/witness carrier;
- preserve `StopPathTransition` unchanged as the `S_t` carrier;
- do not redesign evidence bundles;
- do not widen into `C_t` or `O_t` embodiment;
- do not widen into adapter redesign;
- outward metadata, response payloads, warnings, and adapter-facing behavior
  remain unchanged.

Primitive expected to disappear:

- loose hard-fact verdict inputs and their repeated downstream re-derivation
  path.

Expected proof shape:

- `run(...)` returns a `StopPathOutcome` whose `kernel_state` now carries
  explicit hard facts plus `objective_gap_signature`;
- `compute_stop_outcome(...)` consumes explicit hard facts rather than a loose
  boolean bundle;
- `session_status`, `recommend_revert`, and related claim/control projections
  read the explicit hard-fact object instead of reconstructing `H_t` from `D_t`
  plus evidence;
- outward payloads and adapter-facing stop behavior remain unchanged.

Abort conditions:

- if explicit `H_t` embodiment requires redesigning `StopPathEvidence` or
  `StopPathTransition`, reject the slice;
- if it forces simultaneous `C_t`/`O_t` embodiment, reject the slice;
- if it changes outward adapter payload shape rather than only the internal
  semantic carrier, reject the slice;
- if the only achievable change is a local helper with no carried hard-fact
  state, reject Candidate A and reopen exact selection honestly.
