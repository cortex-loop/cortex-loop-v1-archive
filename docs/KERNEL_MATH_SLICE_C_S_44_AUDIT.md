# Kernel Math Slice C-S-44 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the slice began from the clean post-`C-S-43` boundary at
  `4d254764cdfcc3a6a2d9a86c45520694407593a2`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this slice.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_SLICE_C_S_42_AUDIT.md`
- `docs/KERNEL_MATH_SLICE_C_S_43_AUDIT.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_policy.py`,
  `cortex/stop_signals.py`, and `cortex/core.py`

## 3. First-Principles Framing

- `observed`: after `C-S-43`, the live stop path already carried explicit
  `H_t`, `D_t`, `S_t`, and first bounded `rho` outputs through
  `StopPathKernelState` and `StopPathTransition` in
  `cortex/stop_runtime.py:61-85`.
- `observed`: the strongest remaining exact mismatch was no longer transport
  residue. It was the distributed claim-bearing stop semantics still being
  recomputed across `response_warnings(...)`,
  `close_session_metadata(...)`, `response_payload(...)`, and the
  `core.on_stop(...)` close-session path in
  `cortex/stop_runtime.py:348-541` and `cortex/core.py:427-470`.
- `observed`: active authority was clean enough to judge this honestly. The
  post-`C-S-43` plan/spec/formalism surfaces agreed that explicit canonical
  claims versus closure was the right live comparison.
- `inferred`: closure therefore still had to compete against one bounded
  semantic-object seam: the first explicit canonical-claim carrier.

## 4. Clean-Boundary Decision

- winning candidate:
  first bounded explicit canonical-claim embodiment
- losing candidate:
  closure
- losing candidate:
  docs-only authority sync first

Why canonical claims won:

- it removes one live primitive rather than adding a parallel abstraction;
- it makes `Sigma(H_t, D_t, M_t, R_t, A_t)` more explicit with one narrow
  carrier that has a natural home beside the existing stop runtime projection
  helpers;
- it preserves `StopPathEvidence`, `StopPathTransition`, outward payload shape,
  and adapter-facing meaning.

Why closure lost:

- one bounded semantic-object seam still clearly beat closure from the current
  boundary;
- the repeated local derivation of `session_status`, `stop_stage`,
  `recommend_revert`, `proceed`, `feedback_mode`, `terminate_session`,
  `objective_gap_reason`, and `enforcement_pass` was still a concrete live
  primitive that obviously should disappear next.

Why docs-only sync first lost:

- no active-authority contradiction blocked candidate selection;
- the required authority sync could be completed inside the same bounded
  implementation pass.

Primitive expected to disappear:

- repeated local canonical-claim derivation across stop payload, stop metadata,
  warning generation, and the core close-session path

## 5. Implementation

- `cortex/stop_runtime.py`
  - added `StopPathClaims` in `cortex/stop_runtime.py:88-99`
  - added `StopPathRunner.canonical_claims(...)` and
    `_build_stop_path_claims(...)` in `cortex/stop_runtime.py:543-638`
  - changed `response_warnings(...)`, `close_session_metadata(...)`, and
    `response_payload(...)` to consume explicit claims instead of re-deriving
    them locally in `cortex/stop_runtime.py:348-541`
  - removed `_derived_session_status(...)` and `_derived_recommend_revert(...)`
    because the claim carrier now subsumes that local re-derivation path
- `cortex/core.py`
  - builds the explicit claim carrier once with
    `self.stop_path.canonical_claims(...)` and uses it for
    `close_session(...)`, stop metadata, warnings, and response payload in
    `cortex/core.py:427-470`
- `tests/test_stop_runtime.py`
  - added explicit proof for `StopPathClaims`
  - added proof that warnings, close-session metadata, and response payload all
    read the explicit claim carrier rather than recomputing claim semantics
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - records that the first bounded canonical-claim embodiment is now live
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - maps `Sigma(H, D, M, R, A)` to the new `StopPathClaims` carrier
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - syncs the live mismatch section to the landed bounded canonical-claim seam
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - updates late-phase deletion pressure so it no longer treats claim
    distribution as if the first bounded claim carrier were still absent

## 6. Strongest Proof

- `observed`: `StopPathRunner.canonical_claims(...)` now returns one explicit
  `StopPathClaims` carrier built from explicit hard facts plus explicit
  transition state in `cortex/stop_runtime.py:543-638`.
- `observed`: response warnings, close-session metadata, and response payload
  now accept `claims=` and read the explicit claim carrier rather than
  re-deriving claim-bearing semantics locally in
  `cortex/stop_runtime.py:348-541`.
- `observed`: `core.on_stop(...)` now computes canonical claims once and uses
  that carrier for close-session status and outward stop projection in
  `cortex/core.py:427-470`.
- `observed`: focused runtime and core tests still preserve the same outward
  stop behavior, and bridge tests still preserve adapter-facing behavior.

## 7. Commands / Verification

- `git branch --show-current`
- `git status --short --branch`
- `git rev-parse HEAD`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_adapters.py tests/test_structure_boundaries.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

## 8. Residual Defects

- `observed`: there is still no first-class explicit `K_t` or `O_t` object.
- `observed`: `StopPathClaims` is a bounded explicit claim carrier, but it is
  still not the final returned semantic kernel object.
- `observed`: broad evidence bundles still survive beside kernel state and
  transition.
- `observed`: closure still requires a fresh adapter-preservation and
  current-boundary audit rather than assumption from earlier slices.

## 9. Final Verdict

- `observed`: `C-S-44` landed as the strongest bounded move from the true
  post-`C-S-43` boundary.
- `observed`: the live stop path now carries explicit `H_t`, `D_t`, `S_t`,
  first bounded `rho` outputs, and one bounded explicit canonical-claim
  carrier without widening into evidence redesign or adapter redesign.
- `inferred`: candidate selection must now reopen from the true post-`C-S-44`
  boundary, where closure must compete honestly against any remaining `K_t` /
  `O_t` structural move rather than against the stale distributed-claims story.
