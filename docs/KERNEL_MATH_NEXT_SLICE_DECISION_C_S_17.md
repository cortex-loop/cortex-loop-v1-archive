# Kernel Math Next Slice Decision C-S-17

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_11.md`.
- It is the live next-slice artifact until a later implementation audit closes
  or rejects it.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-11`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the broad stop-time state, not from another outward compatibility cleanup
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_11.md:139-204`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-11`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove broad mixed
outcome transport and overlapping control projections where possible
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the terminal/control core in
`cortex/stop_runtime.py:49-65` and its outward derived projections in
`cortex/stop_runtime.py:412-503`.

## 4. Surviving Candidate Set

### Candidate S-17: Internal `StopPathOutcome.stop_stage` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-65`
- objective-gap classification in `cortex/stop_signals.py:119-151`
- stop-stage computation in `cortex/stop_policy.py:70-78` and
  `cortex/stop_policy.py:106-118`
- stop-path verdict assembly in `cortex/stop_runtime.py:309-353`
- outward/derived consumers in `cortex/stop_runtime.py:425-430`,
  `cortex/stop_runtime.py:483-501`, and `cortex/stop_runtime.py:581-608`

**Current grounded reality**

- `observed`: `stop_stage` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:60`.
- `observed`: at decision time, `stop_stage` is computed from the already
  available `session_status` plus the bounded reconsider/terminate signals that
  themselves come directly from `objective_gap_state`
  (`cortex/stop_runtime.py:309-333`, `cortex/stop_signals.py:139-150`,
  `cortex/stop_policy.py:70-78`, `cortex/stop_policy.py:106-118`).
- `observed`: after `run(...)`, the stored field is consumed only to derive:
  - outward `stop_stage`,
  - outward `terminate_session`,
  - outward `feedback_mode`,
  - outward `proceed`,
  - repair-target gating
  (`cortex/stop_runtime.py:425-430`, `cortex/stop_runtime.py:483-501`,
  `cortex/stop_runtime.py:581-608`).

**What it would remove**

- internal `StopPathOutcome.stop_stage`

**What it leaves untouched**

- outward `stop_stage`
- outward `terminate_session`
- outward `feedback_mode`
- outward `proceed`
- repair-target taxonomy and bounded repair/reorient gating
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap taxonomy and unchanged-gap semantics

**Why it is viable**

- it removes one more stored stop-object control projection whose value is
  already implied by surviving stop-time state;
- it pressures the kernel toward explicit `B_t`, `D_t`, and `M_t` rather than
  toward another compatibility cleanup;
- it stays inside the humane-executive product mission because it makes the
  stop-time controller smaller without weakening truthful bounded enforcement.

**What it risks**

- if implementation duplicates stop-stage semantics in a way that can drift from
  `compute_stop_outcome(...)`, reject it;
- if repair-target gating cannot be derived from the same bounded state without
  carrying parallel transport, reject it;
- if preserving outward `stop_stage` requires keeping the internal field in
  parallel, reject it.

### Candidate S-18: Internal `StopPathOutcome.recommend_revert` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-65`
- recommend-revert computation in `cortex/stop_policy.py:64-69`
- outward `recommend_revert` / `proceed` emission in
  `cortex/stop_runtime.py:497-501`

**Current grounded reality**

- `observed`: `recommend_revert` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:59`.
- `observed`: `recommend_revert` is not a pure projection of `session_status`
  or `stop_stage`; it depends on mode/config and gate-specific inputs in
  `cortex/stop_policy.py:64-69`.
- `observed`: the same `session_status` can legitimately have different
  `recommend_revert` values depending on policy context, for example
  `failed_stop_contract` is `recommend_revert=True` in strict mode but
  `recommend_revert=False` in advisory mode
  (`tests/test_stop_policy.py:22-43`, `tests/test_stop_policy.py:45-66`).

**What it would remove**

- internal `StopPathOutcome.recommend_revert`

**Why it loses**

- deriving it from surviving stop-time state would require replaying policy law
  with mode/config and gate inputs that are not all preserved on
  `StopPathOutcome`;
- preserving it without replay would likely require adding new parallel policy
  transport, which is the opposite of the current minification goal;
- this makes it a weaker fit than `stop_stage`, whose derivation pressure is
  already carried by surviving state.

## 5. Selected Slice

Selected winner:

- `Slice C-S-17 — internal StopPathOutcome.stop_stage transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.stop_stage`

Required invariants:

- outward `stop_stage` compatibility preserved
- outward `terminate_session` compatibility preserved
- outward `feedback_mode` compatibility preserved
- outward `proceed` compatibility preserved
- repair-target taxonomy unchanged
- hard verdict law unchanged
- bounded action set unchanged
- objective-gap taxonomy unchanged
- no runtime/product drift

Abort conditions:

- stop if implementation requires storing both `stop_stage` and a newly derived
  stage in parallel;
- stop if derivation would fork or duplicate stop-stage law away from the
  bounded control semantics already owned by `compute_stop_outcome(...)`;
- stop if `recommend_revert` or `session_status` must be widened or replayed in
  parallel to preserve current outward behavior.

## 6. Why This Is The Best Next Move

This is the best next move because it is the strongest surviving exact example
of broad stop-object transport that is now only a stored control projection.

`stop_stage` is still live on the internal outcome, but its value is already a
bounded consequence of surviving stop-time state. Removing it would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `B_t`, `D_t`, and `M_t`;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  shrinking control transport without softening truth.

The nearby `recommend_revert` candidate loses because it is not yet derivable
from the surviving stop object without replaying policy/config inputs or adding
new transport.
