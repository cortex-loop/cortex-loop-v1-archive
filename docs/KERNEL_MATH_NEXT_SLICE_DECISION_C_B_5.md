# Kernel Math Next Slice Decision C-B-5

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_S_10_AUDIT.md`.
- Slice C-B-5 has now been implemented on the active manual branch.
- It remains decision provenance, not a release note or a license to widen the
  kernel.
- If the selected slice had required outward truth-claim format drift or a
  broader truth-model rewrite, it should have been rejected rather than widened
  by momentum.

## 1. Why This Note Exists

After `C-S-10`, the branch returned to a clean slice boundary, but the ledger
explicitly required a fresh candidate comparison before any new implementation
continued (`docs/KERNEL_MATH_HARDENING_LEDGER.md`).

The ideal-formalism note still puts deletion pressure on two areas:

- explicit deficit representation;
- residual stop-object transport outside irreducible `B_t`, `D_t`, and `M_t`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`).

So the next question was not "what can be cleaned up next?" It was:

- which remaining primitive disappearance best improves the explicit deficit
  state without weakening the completion boundary?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The campaign-level rebaseline still says evidence / deficit representation and
state / object-model structure are the two strongest open families
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`).

After `C-S-10`, the strongest surviving live candidates were:

1. remove the last remaining internal truth-claims string transport and
   reparsing seam;
2. remove another small `StopPathOutcome` transport field with no controller
   role.

The winning slice should therefore:

- delete one real primitive;
- make `D_t` more explicit rather than only shrinking audit provenance;
- preserve hard verdict law, bounded action set, and outward report
  compatibility.

## 4. Surviving Candidate Set

### Candidate B-5: Internal typed `TruthClaimsEvaluation.gap_entries`

**Exact seam**

- `cortex/requirements.py:28-33`
- `cortex/requirements.py:98-243`
- `cortex/stop_signals.py:58-71`
- `cortex/stop_signals.py:272-282`

**Why it is viable**

- it removes the last live internal reparsing seam on the truth-claims side of
  `D_t`;
- it keeps outward `truth_claims_report["gap_entries"]` string-encoded while
  making the internal deficit state typed;
- it matches the challenge and requirement direction already landed in earlier
  `B` slices.

**Exact primitive expected to disappear**

- internal string transport for truth-claim gap entries
- reparsing of those strings inside `_truth_claims_gap_entries(...)`

### Candidate S-11: Internal `StopPathOutcome.required_requirement_ids_source` Transport Removal

**Exact seam**

- `cortex/stop_runtime.py:185-190`
- `cortex/stop_runtime.py:350-359`
- `cortex/stop_runtime.py:416-417`

**Why it is viable**

- it would remove one more stored stop-object transport field with no direct
  controller role.

**Why it loses**

- it compresses audit provenance more than deficit state;
- the source field is not re-derivable from `outcome + stop_contract` alone, so
  the slice would either widen metadata inputs or re-read session context;
- that makes it a weaker mathematical gain than removing the remaining
  truth-claim transport/reparse seam.

## 5. Selected Slice

Selected winner:

- `Slice C-B-5 — internal typed TruthClaimsEvaluation.gap_entries`

Required invariants:

- outward `truth_claims_report["gap_entries"]` stays string-encoded;
- truth-claim taxonomy stays unchanged;
- objective-gap relation and state law stay unchanged;
- hard verdict law stays unchanged;
- bounded action set stays unchanged;
- no broader truth-claims report redesign.

Abort conditions:

- stop if the slice requires outward truth-claim report format drift;
- stop if it requires changing truth-gap taxonomy or repair-target semantics;
- stop if it requires a broader truth-model abstraction than one internal typed
  gap-entry surface.

## 6. Why This Is The Best Next Move

This was the best next move because it directly advances the ideal kernel state:

- it makes the truth-claims part of `D_t` explicit rather than encoded;
- it removes a real internal string transport plus a live reparsing path;
- it is still bounded enough to preserve the current outward report contract.
