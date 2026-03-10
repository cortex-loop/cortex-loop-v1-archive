# Kernel Math Next Slice Decision C-S-28

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_46.md`.
- It is now consumed decision provenance after implementation audit
  `docs/KERNEL_MATH_SLICE_C_S_28_AUDIT.md`.
- It is a decision artifact, not a release note or permission to widen the
  kernel.

## 1. Why This Note Exists

After `C-F-46`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad returned stop object rather than the next weaker evidence
residue or heuristic seam
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_46.md:98-206`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-46`.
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
`TruthClaimsEvaluation.warnings`, because the truth report already carries the
raw warning ingredients and the returned stop object still transports the
composed warning list only for post-run warning aggregation.

## 4. Surviving Candidate Set

### Candidate S-28: Remove Post-Run `TruthClaimsEvaluation.warnings` Transport

**Exact seam**

- post-run truth-claims warning transport through the returned outcome in
  `cortex/stop_runtime.py:307-312`
- post-run warning aggregation consumer in `cortex/stop_runtime.py:686`
- canonical outward truth surface already carried by `TruthClaimsEvaluation.report`
  in `cortex/requirements.py:228-239`

**Current grounded reality**

- `observed`: `TruthClaimsEvaluation.report` already carries outward
  `warnings` and `errors` in `cortex/requirements.py:228-239`.
- `observed`: after `run(...)`, `truth_claims.warnings` is read only by
  `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:686`.
- `inferred`: once the truth report already preserves both `errors` and
  report-level `warnings`, post-run `truth_claims.warnings` are redundant
  stop-object transport rather than irreducible kernel state because the same
  composed warning text can be reconstructed at the boundary.

**What it would remove**

- post-run transport of `TruthClaimsEvaluation.warnings` through
  `StopPathOutcome`
- reliance on the nested `truth_claims.warnings` field after `run(...)` when
  `truth_claims.report["errors"]` and `truth_claims.report["warnings"]`
  already preserve the warning ingredients

**What it leaves untouched**

- canonical typed `truth_claims.gap_entries`
- outward `truth_claims_report`
- outward `truth_claims_diagnostics`
- truth-claims taxonomy
- truth-claims warning wording
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it makes the returned stop object smaller without weakening truth-claims gap
  truth;
- it removes a nested transport field that no longer carries live stop-time
  kernel information after report assembly;
- it keeps Cortex's humane-executive / hard-enforcement product mission
  central because outward truth-claims explanation remains unchanged.

**What it risks**

- if any live post-run path still needs truth-claims warning text not
  reconstructible from `report["errors"]` plus `report["warnings"]`, reject it;
- if preserving current warning ordering requires keeping the nested warnings
  field as a distinct post-run truth source, reject it.

### Candidate S-29: Remove Post-Run `RequirementAuditEvaluation.warnings` Transport

**Exact seam**

- post-run requirement warning transport through the returned outcome in
  `cortex/stop_runtime.py:299-305`
- post-run warning aggregation consumer in `cortex/stop_runtime.py:685`

**Current grounded reality**

- `observed`: post-run requirement warnings are still read directly by
  `_derived_stop_warnings(...)` in `cortex/stop_runtime.py:685`.
- `observed`: unlike truth claims, the public requirement report does not
  preserve a `warnings` field in `cortex/requirements.py:246-255`.
- `inferred`: removing requirement warnings would therefore widen into outward
  report redesign or a new report-side warning transport, which is broader than
  the smallest honest state/object deletion from this boundary.

**What it would remove**

- post-run `RequirementAuditEvaluation.warnings` transport

**Why it loses**

- it is less clean from this boundary because removing it would require a
  broader outward warning redesign or a new report-side warning carrier;
- from this boundary that widens the slice beyond the best bounded state/object
  compression move.

## 5. Selected Slice

Selected winner:

- `Slice C-S-28 — remove post-run TruthClaimsEvaluation.warnings transport`

Exact primitives expected to disappear:

- post-run transport of `TruthClaimsEvaluation.warnings` through
  `StopPathOutcome`
- reliance on `truth_claims.warnings` after `run(...)` when
  `truth_claims.report["errors"]` plus `truth_claims.report["warnings"]`
  already carry the same outward warning ingredients

Required invariants:

- outward `truth_claims_report` compatibility preserved
- truth-claims warning wording preserved
- warning ordering preserved
- truth-claims taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live post-run consumer still needs warning text only available on
  `truth_claims.warnings`;
- stop if preserving current stop warning ordering requires keeping the nested
  warnings field as a distinct truth source;
- stop if the slice widens into truth-claims report redesign.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one clearly redundant nested
state transport from the returned stop object without widening into outward
report redesign.

The truth-claims report already preserves the warning ingredients and typed
truth-claims deficit state already remains canonical. So this slice would:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit stop-time state by removing
  post-run transport that no longer belongs to the kernel object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving truth-claims warning behavior while shrinking internal state.

The nearby requirement-warnings candidate loses because it is still less clean
from this boundary: requirement warnings are still unique post-run humane
output not preserved by the outward requirement report.
