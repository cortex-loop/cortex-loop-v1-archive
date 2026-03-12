# C-S-68 Audit — Bounded Witness-Surface Conservativity

## Repo / workflow state

- branch: `codex/kernel-math-method-hardening`
- start `HEAD`: `6aad961d8b938f565e986bb8b4e14cc375096efa`
- tree at session start: clean
- workflow mode: explicit non-session manual branch; no publish, no reconcile

## Authority surfaces used

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_61.md`
- `docs/KERNEL_MATH_SLICE_C_S_64_AUDIT.md`
- `docs/KERNEL_MATH_SLICE_C_S_65_AUDIT.md`
- `docs/KERNEL_MATH_SLICE_C_S_66_AUDIT.md`
- `docs/KERNEL_MATH_SLICE_C_S_67_AUDIT.md`

## First-principles framing

- Gap 3 was the active category and Gap 2 was treated as already strong enough
  from the true post-`C-S-67` boundary.
- The strongest honest bounded move was not another response-shape rewrite.
- The live runtime already shared the main outward claim projection through one
  helper over returned `kernel.claims` plus `kernel.transition`; the missing
  theorem surface was proof that witness-only evidence changes do not alter that
  claim-bearing outward meaning.

## Winner selection

- Winner: witness-surface conservativity.
- Why it beat the other candidates:
  - the main outward stop claim surface had already been structurally tightened
    by the shared projection helper, so the next honest gain was proof pressure
    rather than another local implementation move;
  - optional-evidence conservativity is a narrower subcase of witness-surface
    conservativity and did not dominate this broader bounded theorem;
  - no blocker boundary was needed because the claim-bearing subset is already
    explicit enough at the runtime boundary for this bounded proof.

## Exact theorem surface

The bounded theorem tightened here is:

- if returned `kernel.claims` and `kernel.transition` are fixed
- and only surviving challenge/requirement/truth/invariant witness surfaces are
  changed
- then the main outward claim-bearing stop subset projected by
  `response_payload(...)` and `close_session_metadata(...)` is unchanged

This is not yet a universal proof for every future `Omega(C, E)` producer or
every adapter boundary.

## Files changed

- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_SLICE_C_S_68_AUDIT.md`

## Strongest proof added

- `_projection_conservativity_outcomes()` now constructs two returned outcomes
  with identical `kernel.claims` and `kernel.transition` but materially
  different challenge, requirement, truth, and invariant witness bundles.
- Focused tests prove the claim-bearing subset of `response_payload(...)`
  remains identical across those two outcomes while `challenge_report`,
  `requirement_audit_diagnostics`, `truth_claims_diagnostics`, and
  `invariant_report` change.
- Focused tests also prove the claim-bearing subset of
  `close_session_metadata(...)` remains identical across those two outcomes
  while witness diagnostics change.

## Commands / verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py`
- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py`
- `python3 -m pytest -q tests/test_adapters.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

## Residual defect after landing

- This is still only the strongest bounded runtime proof for the main outward
  stop claim surface.
- It does not yet prove optional-evidence conservativity for every omitted
  witness carrier shape.
- It does not yet prove full adapter preservation.

## Final verdict

- `C-S-68` lands one real bounded Gap-3 theorem seam.
- The projection-conservativity story is now materially tighter without
  redesigning the returned boundary, evidence carriers, or adapter surfaces.
