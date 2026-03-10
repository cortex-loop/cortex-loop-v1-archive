# Kernel Math Next Slice Decision C-S-29

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_48.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_29_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-48`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_48.md:88-220`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-48`.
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
`TruthClaimsEvaluation.gap_entries`, because canonical truth-claim gap entries
already feed `objective_gap_signature` before the returned outcome is built, so
the nested `gap_entries` list no longer carries live post-run kernel
information.

## 4. Surviving Candidate Set

### Candidate S-29: Remove Post-Run `TruthClaimsEvaluation.gap_entries` Transport

**Exact seam**

- post-run truth-claims gap-entry transport through the returned outcome in
  `cortex/stop_runtime.py:307-312`
- canonical objective-gap consumption already happens earlier in
  `cortex/stop_runtime.py:224-234`
- canonical truth-claims gap-entry read happens in
  `cortex/stop_signals.py:242-249`

**Current grounded reality**

- `observed`: `objective_gap_signature` is built before the post-run truth
  object is assembled in `cortex/stop_runtime.py:224-234`.
- `observed`: `_truth_claims_gap_entries(...)` reads
  `truth_claims.gap_entries` only while assembling the objective-gap signature
  in `cortex/stop_signals.py:242-249`.
- `observed`: repo search shows no post-run consumer of
  `outcome.truth_claims.gap_entries`; after `run(...)`, the field is only
  returned inside `TruthClaimsEvaluation`.
- `inferred`: once canonical typed gap entries have already been consumed into
  `objective_gap_signature`, post-run `truth_claims.gap_entries` are redundant
  nested transport rather than irreducible stop-time state.

**What it would remove**

- post-run transport of `TruthClaimsEvaluation.gap_entries` through
  `StopPathOutcome`
- reliance on the nested `truth_claims.gap_entries` field after `run(...)`

**What it leaves untouched**

- canonical typed truth-claims gap entries before return
- outward `truth_claims_report`
- outward `truth_claims_diagnostics`
- outward truth warnings
- truth-claims taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes a nested transport field that no longer has any live post-run
  consumer;
- it makes the returned stop object smaller without weakening truth-gap truth;
- it advances the returned kernel object toward explicit stop-time state rather
  than outward compatibility churn.

**What it risks**

- if any hidden post-run consumer still relies on typed
  `truth_claims.gap_entries`, reject it;
- if preserving any outward metadata or repair-target surface requires the
  nested list after `objective_gap_signature` assembly, reject it.

### Candidate S-30: Remove Post-Run `TruthClaimsEvaluation.gap` Transport

**Exact seam**

- post-run truth-gap boolean transport through the returned outcome in
  `cortex/stop_runtime.py:307-312`
- post-run consumers in `cortex/stop_runtime.py:373-374`,
  `cortex/stop_runtime.py:517-518`,
  `cortex/stop_runtime.py:852`, and
  `cortex/core.py:395`

**Current grounded reality**

- `observed`: `truth_claims.gap` is still read by metadata, response,
  `requirements_gate_gap`, and post-run verdict recomputation.
- `inferred`: although it may later become derivable from
  `truth_claims.report["ok"]`, it is still an active post-run truth carrier,
  unlike `truth_claims.gap_entries`, which are already dead transport from this
  boundary.

**What it would remove**

- post-run `TruthClaimsEvaluation.gap` transport

**Why it loses**

- it is weaker from this boundary because the field still has several live
  post-run consumers;
- the dead `gap_entries` transport is the smaller and more obviously redundant
  nested seam.

## 5. Selected Slice

Selected winner:

- `Slice C-S-29 — remove post-run TruthClaimsEvaluation.gap_entries transport`

Exact primitives expected to disappear:

- post-run transport of `TruthClaimsEvaluation.gap_entries` through
  `StopPathOutcome`
- reliance on the nested `truth_claims.gap_entries` field after
  `objective_gap_signature` is already assembled

Required invariants:

- truth-claims gap taxonomy preserved
- `objective_gap_signature` preserved
- outward `truth_claims_report` compatibility preserved
- outward `truth_claims_diagnostics` preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs
  `truth_claims.gap_entries`;
- stop if removing the field weakens `objective_gap_signature` assembly or
  outward stop surfaces;
- stop if the slice widens into truth-report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly dead nested state
transport from the returned stop object without widening into outward contract
or report redesign.

Canonical typed truth-claims gap entries already feed the kernel's actual
deficit object before return. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by deleting
  transport that no longer belongs to the returned kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving truthful deficit assembly while shrinking internal post-run state.

The nearby truth-gap boolean candidate loses because it is still actively read
post-run and is therefore a weaker next cut from this boundary.
