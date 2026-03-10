# Kernel Math Next Slice Decision C-S-30

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_50.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_30_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-50`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_50.md:173-219`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-50`.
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
`TruthClaimsEvaluation.gap`, because the truth report already preserves the
same outward boolean truth via `report["ok"]`, while the returned stop object
still transports the boolean only for post-run metadata, response, and verdict
recomputation.

## 4. Surviving Candidate Set

### Candidate S-30: Remove Post-Run `TruthClaimsEvaluation.gap` Transport

**Exact seam**

- post-run truth-gap boolean transport through the returned outcome in
  `cortex/stop_runtime.py:307-312`
- post-run consumers in `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:414-417`,
  `cortex/stop_runtime.py:515-518`,
  `cortex/stop_runtime.py:852`, and
  `cortex/core.py:394-396`
- canonical outward truth surface already carried by
  `evaluate_truth_claims_payload(...)` in `cortex/requirements.py:106-242`

**Current grounded reality**

- `observed`: when truth claims are present, the canonical truth report carries
  `ok`, `errors`, `warnings`, `diagnostics`, and `gap_entries` in
  `cortex/requirements.py:217-242`.
- `observed`: when truth claims are absent, `evaluate_truth_claims_payload(...)`
  returns `report=None` and `gap=False` in `cortex/requirements.py:106-113`.
- `observed`: after `run(...)`, `truth_claims.gap` is read only by post-run
  metadata, post-run response payloads, `requirements_gate_gap` composition,
  and post-run verdict recomputation in
  `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:414-417`,
  `cortex/stop_runtime.py:515-518`,
  `cortex/stop_runtime.py:852`, and
  `cortex/core.py:394-396`.
- `inferred`: once `truth_claims.report["ok"]` already preserves the same
  outward truth when a report exists, and the no-report case already implies
  `gap=False`, post-run `truth_claims.gap` is redundant stop-object transport
  rather than irreducible stop-time state.

**What it would remove**

- post-run transport of `TruthClaimsEvaluation.gap` through `StopPathOutcome`
- reliance on `truth_claims.gap` after `run(...)` when the same post-run truth
  can be derived from `truth_claims.report`

**What it leaves untouched**

- canonical typed truth-claims `gap_entries`
- outward `truth_claims_report`
- outward `truth_claims_diagnostics`
- outward truth-warning wording
- truth-claims taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes one nested post-run boolean that no longer carries unique kernel
  truth after report assembly;
- it makes the returned stop object smaller without weakening truth-gap truth;
- it advances the returned kernel object toward explicit stop-time state rather
  than outward compatibility churn.

**What it risks**

- if any live post-run consumer still needs `truth_claims.gap` as something
  other than report-derived truth, reject it;
- if deriving `truth_claims_gap` changes no-report behavior, reject it.

### Candidate S-31: Remove Post-Run `RequirementAuditEvaluation.gap` Transport

**Exact seam**

- post-run requirement-gap transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- post-run consumers in `cortex/stop_runtime.py:373-375`,
  `cortex/stop_runtime.py:410-413`,
  `cortex/stop_runtime.py:515-518`,
  `cortex/stop_runtime.py:852`, and
  `cortex/core.py:394-396`

**Current grounded reality**

- `observed`: `requirement_audit.gap` is still coupled closely to
  `requirement_audit.missing` in post-run stop metadata and
  `requirements_gate_gap`.
- `observed`: the requirement report already preserves `ok` and diagnostics in
  `cortex/requirements.py:246-255`, but the no-report case also carries a
  distinct `missing` state.
- `inferred`: this seam is viable later, but it is slightly less clean from
  this boundary because the surviving post-run requirement booleans are more
  entangled than the truth-claims case.

**What it would remove**

- post-run `RequirementAuditEvaluation.gap` transport

**Why it loses**

- it is weaker from this boundary because requirement post-run state is still
  more entangled with the distinct `missing` carrier;
- the truth-claims boolean is the cleaner and more obviously redundant next
  cut.

### Candidate S-32: Remove Post-Run `RequirementAuditEvaluation.missing` Transport

**Exact seam**

- post-run requirement-missing transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- post-run consumers in `cortex/stop_runtime.py:412`,
  `cortex/stop_runtime.py:515`,
  `cortex/stop_runtime.py:774-776`,
  `cortex/stop_runtime.py:853`, and
  `cortex/core.py:394-396`

**Current grounded reality**

- `observed`: when the requirement audit is optional and absent,
  `RequirementAuditEvaluation.report` is `None` and `missing=False` in
  `cortex/requirements.py:67-74`.
- `observed`: when the requirement audit is required and absent,
  `RequirementAuditEvaluation.report` is also `None` but `missing=True` in
  `cortex/requirements.py:47-66`.
- `inferred`: `missing` is not yet cleanly derivable from surviving post-run
  state, so it is not the smallest honest cut from this boundary.

**What it would remove**

- post-run `RequirementAuditEvaluation.missing` transport

**Why it loses**

- it is not yet cleanly derivable without widening into additional state or
  report redesign;
- from this boundary it loses decisively to the cleaner truth-gap boolean seam.

## 5. Selected Slice

Selected winner:

- `Slice C-S-30 — remove post-run TruthClaimsEvaluation.gap transport`

Exact primitives expected to disappear:

- post-run transport of `TruthClaimsEvaluation.gap` through `StopPathOutcome`
- reliance on `truth_claims.gap` after `run(...)` when the same post-run truth
  is derivable from `truth_claims.report`

Required invariants:

- outward `truth_claims_report` compatibility preserved
- outward `truth_claims_gap` preserved
- truth-claims taxonomy preserved
- `requirements_gate_gap` semantics preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs `truth_claims.gap` as unique
  truth rather than report-derived truth;
- stop if the no-report case is not preserved exactly;
- stop if the slice widens into truth-report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested
state transport from the returned stop object without widening into requirement
missing-state redesign.

Canonical truth-claims report truth already exists after `run(...)`, and the
no-report case already implies `gap=False`. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by deleting
  transport that no longer belongs to the returned kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving truthful deficit assembly while shrinking internal post-run state.

The nearby requirement-gap and requirement-missing candidates lose because they
remain more entangled with the surviving requirement post-run truth than this
cleaner truth-gap boolean seam.
