# Kernel Math Slice C-F-14 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-F-13`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `SOUL.md`
- `docs/ALPHA_RELEASE_PLAN.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current Grounded Reality

- `observed`: `C-F-13` selected `evidence / deficit representation` as the
  winning family from the clean `C-S-17` boundary.
- `observed`: the requirement deficit path still carries both:
  - typed canonical `details["gap_entries"]` from requirement evaluation in
    `cortex/requirements.py:44-64` and `cortex/requirements.py:386-414`;
  - a second `required_requirement_ids` input into objective-gap assembly in
    `cortex/stop_signals.py:58-90` and `cortex/stop_signals.py:251-269`.
- `observed`: outward `requirement_audit_report["gap_entries"]` still exists,
  but it is compatibility-only in `cortex/requirements.py:246-255`, and current
  assisted consumer logic reads requirement `errors`, not that field, in
  `cortex_ops_cli/gemini_hooks.py:218-223`.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a race to exhaust leftover local
  candidates (`docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-519`, `SOUL.md:29-47`).
- `observed`: the formal target remains explicit `X_t = (B_t, D_t, M_t)` and
  later slices should delete duplicated derivation paths and encoded deficit
  compatibility where typed state already exists
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).
- `inferred`: the next honest move inside the evidence family had to choose
  between internal deficit-source compression and outward compatibility cleanup.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_6.md`
  - `docs/KERNEL_MATH_SLICE_C-F-14_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - internal parallel `required_requirement_ids` transport inside requirement
    deficit assembly
- `observed`: invariants that could not move:
  - outward `required_requirement_ids`
  - outward `required_requirement_ids_source`
  - outward `requirement_audit_report["gap_entries"]`
  - requirement-gap taxonomy
  - hard verdict law
  - bounded action set
  - no runtime/product drift
- `observed`: strongest nearby alternative that lost:
  - outward `requirement_audit_report["gap_entries"]` compatibility removal,
    because it is now mostly payload churn rather than internal deficit-object
    compression.

## 6. Implementation

- `observed`: `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_B_6.md` compares two
  exact candidates inside the surviving evidence/deficit family:
  - internal parallel required-id transport removal from requirement deficit
    assembly;
  - outward `requirement_audit_report["gap_entries"]` compatibility removal.
- `observed`: the note selects `C-B-6` because:
  - requirement evaluation already canonicalizes missing requirement deficits
    into typed `details["gap_entries"]`;
  - `_requirement_gap_entries(...)` already prefers those typed details;
  - the remaining external required-id fallback is now a duplicated internal
    derivation path rather than the truthful primary source.
- `observed`: the note explicitly keeps outward requirement-id and outward
  report compatibility invariant and leaves implementation for the next slice.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the decision stays inside the evidence/deficit family selected by
  `C-F-13`.
- `inferred`: this is the smallest honest move that restores one explicit live
  next implementation artifact without drifting back into momentum-based code
  changes.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: the branch now has one explicit live next implementation artifact
  again: `C-B-6`.
- `inferred`: the next Phase C move should be implementation of `C-B-6`, not
  another family-level recompare.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: select next evidence slice"`

## 10. Final Verdict

- `observed`: Slice `C-F-14` restores one exact live implementation target by
  selecting `C-B-6`, internal parallel required-id transport removal from
  requirement deficit assembly.
- `inferred`: this is the right next step for Cortex because it best improves
  the explicit deficit object while preserving the humane-executive product
  mission and hard completion-boundary truth.
