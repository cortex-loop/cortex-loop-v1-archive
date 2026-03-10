# Kernel Math Next Slice Decision C-S-25

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_39.md`.
- It was the live exact implementation artifact until consumed by
  `docs/KERNEL_MATH_SLICE_C_S_25_AUDIT.md`.
- It is a decision artifact, not a release note or a license to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-39`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from the next weaker evidence seam or a
heuristic tune (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_39.md:173-212`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-39`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove mixed
transport that no longer belongs to the stop-time kernel object
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the post-run transport of
`RequirementAuditEvaluation.details`, because canonical requirement gaps are
already carried into `objective_gap_signature` and the outward requirement
report already carries the needed public truth.

## 4. Surviving Candidate Set

### Candidate S-25: Remove Post-Run `RequirementAuditEvaluation.details` Transport

**Exact seam**

- stop-time requirement details transport in `cortex/stop_runtime.py:168-175`
  and `cortex/stop_runtime.py:350-399`
- requirement gap extraction from `details["gap_entries"]` before outcome
  assembly in `cortex/stop_signals.py:233-239`
- outward requirement report carrying `ok` already in
  `cortex/requirements.py:246-253`
- live `details` consumer after `run(...)` in `cortex/stop_runtime.py:397-398`

**Current grounded reality**

- `observed`: requirement gap truth is already consumed into
  `objective_gap_signature` during `run(...)` by
  `_requirement_gap_entries(...)` in `cortex/stop_signals.py:233-239`.
- `observed`: `RequirementAuditEvaluation.report` already carries outward
  `ok`, `errors`, `gap_entries`, counts, and diagnostics in
  `cortex/requirements.py:246-253`.
- `observed`: after `run(...)`, the only live `details` read is
  `requirement_audit.details.get("ok")` in `cortex/stop_runtime.py:397-398`.
- `inferred`: once `objective_gap_signature` is built, `details` are no longer
  part of the stop-time kernel object; they are redundant post-run transport.

**What it would remove**

- post-run transport of `RequirementAuditEvaluation.details` through
  `StopPathOutcome`
- reliance on `details.get("ok")` for close-session metadata when the same
  truth already exists in `requirement_audit.report["ok"]`

**What it leaves untouched**

- canonical requirement gap extraction before `StopPathOutcome` is returned
- outward `requirement_audit_report`
- outward `requirement_audit_diagnostics`
- requirement gap taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the returned stop object smaller without weakening requirement-gap
- truth;
- it removes a nested transport field that no longer carries live stop-time
  kernel information after gap assembly;
- it keeps Cortex's humane-executive / hard-enforcement product mission
  central because outward requirement explanation remains unchanged.

**What it risks**

- if any live post-run path still needs requirement-only internals that are not
  already represented by `report`, `gap`, `missing`, or `diagnostics`, reject
  it;
- if preserving outward metadata requires keeping `details` as a post-run truth
  source, reject it.

### Candidate S-26: Remove `StopPathOutcome.invariant_report` Transport

**Exact seam**

- invariant report transport on `StopPathOutcome` in `cortex/stop_runtime.py:58`
- policy and outward consumers in `cortex/stop_runtime.py:349-366`,
  `cortex/stop_runtime.py:498`, `cortex/stop_runtime.py:677-678`,
  `cortex/stop_runtime.py:771-779`, and `cortex/core.py:393-415`

**Current grounded reality**

- `observed`: `invariant_report` still owns outward report payload content,
  executive-memory evidence, warning behavior, repair-target inputs, and
  `recommend_revert` policy inputs.
- `inferred`: from this boundary, removing it would drift into broader report
  redesign or recomputation, not one bounded redundant transport deletion.

**What it would remove**

- `StopPathOutcome.invariant_report`

**Why it loses**

- it still carries live humane/product evidence and policy inputs rather than a
  clearly redundant stop-time consequence;
- deleting it now would be broader and riskier than the requirement-details
  seam;
- from this boundary, it is not the smallest honest move toward a smaller
  formal core.

## 5. Selected Slice

Selected winner:

- `Slice C-S-25 — remove post-run RequirementAuditEvaluation.details transport`

Exact primitives expected to disappear:

- post-run transport of `RequirementAuditEvaluation.details` through
  `StopPathOutcome`
- reliance on `details.get("ok")` after `run(...)` when
  `requirement_audit.report["ok"]` already carries the same truth

Required invariants:

- outward `requirement_audit_report` compatibility preserved
- outward `requirement_audit_diagnostics` preserved
- requirement gap taxonomy preserved
- requirement warnings preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs data only present in
  `details`;
- stop if preserving current outward metadata requires keeping `details` as a
  post-run truth source;
- stop if the slice widens into requirement-report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested
state transport from the stop-time object without spending the slice on richer
report objects that still own live humane and policy behavior.

The requirement gap truth already flows into `objective_gap_signature`, and the
public requirement report already preserves the outward explanation. So this
slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by removing
  post-run transport that no longer belongs to the kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving requirement explanation while shrinking internal state.

The nearby invariant-report candidate loses because it is still a live product
report object, not a clean redundant consequence.
