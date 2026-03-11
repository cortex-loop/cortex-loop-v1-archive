# Slice C-S-46 Audit

Date: 2026-03-11

## 1. Status

- `status`: landed on `codex/kernel-math-method-hardening`
- `mode`: implementation
- `goal`: bounded semantic-compression progress under the active kernel-first
  pre-critique program

## 2. Repo / Workflow State

- `observed`: branch at slice start was `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was
  `392f4326b598c2b383ef3fe898fa2b029cfb8376`
- `observed`: this remained the explicit non-session manual branch
- `observed`: publish and reconcile remained out of scope

## 3. Authority Surfaces Read

- `observed`: `AGENTS.md`
- `observed`: `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `observed`: `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `observed`: `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `observed`: `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `observed`: `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

## 4. First-Principles Framing

- problem being solved:
  after `C-S-45`, the returned stop boundary was smaller, but
  `kernel.claims` still duplicated transition residue that already lived in
  `kernel.transition`. That overlap blurred `R` / `M_{t+1}` versus `C` in the
  one returned kernel boundary an outside critic would inspect first.
- irreducible requirements involved:
  preserve outward payload and adapter-visible meaning; preserve
  `StopPathKernelBoundary`, `StopPathTransition`, and `StopPathEvidence`; avoid
  evidence redesign, adapter redesign, and broad rewrite pressure.
- implementation choice under pressure:
  narrow `StopPathClaims` to verdict/control claims only, keep objective-gap
  progress residue solely in `StopPathTransition`, and make outward
  `objective_gap_reason` a projection from explicit transition state instead of
  a second claim copy.

## 5. Decision Artifact

- chosen seam:
  remove `objective_gap_state`, `objective_gap_unchanged_attempts`, and
  `objective_gap_reason` from `StopPathClaims`; make payload, metadata, and
  warning paths read those from `kernel.transition` or
  `objective_gap_reason_for_state(...)` while preserving the same outward stop
  surface.
- target files:
  `cortex/stop_runtime.py`, `tests/test_stop_runtime.py`,
  `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`,
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`,
  `docs/KERNEL_MATH_PAPER_DRAFT.md`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`,
  `docs/KERNEL_MATH_HARDENING_LEDGER.md`,
  `docs/KERNEL_MATH_SLICE_C_S_46_AUDIT.md`
- primitive expected to disappear:
  duplicated transition residue inside `kernel.claims`
- invariants that must not move:
  outward payload shape, adapter-visible meaning, `StopPathKernelBoundary`,
  `StopPathTransition`, `StopPathEvidence`, objective-gap taxonomy, and bounded
  control semantics
- strongest alternative that lost:
  theorem/proof-facing tightening lost because a critic-visible live primitive
  still remained in the returned boundary itself
- what is deliberately not touched:
  evidence redesign, adapter redesign, broad rewrite pressure, and theorem
  claims not yet earned from live code

## 6. Implementation Trace

- exact seam changed:
  `StopPathClaims` now carries only claim-bearing verdict/control semantics;
  `run(...)` builds that narrower claim surface from the final verdict only;
  `response_warnings(...)`, `close_session_metadata(...)`, and
  `response_payload(...)` now read objective-gap progress from
  `kernel.transition` and project outward `objective_gap_reason` from that
  explicit transition.
- strongest proof:
  the returned boundary no longer duplicates `objective_gap_state` or unchanged
  attempt count across both `kernel.transition` and `kernel.claims`, while the
  outward runtime and bridge surfaces still read the same public fields.

## 7. Verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session"`
- `python3 -m pytest -q tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

## 8. Verdict

- `observed`: `StopPathClaims` is now narrower in `cortex/stop_runtime.py`
- `observed`: `kernel.transition` is now the sole returned carrier for
  `objective_gap_state` and `objective_gap_unchanged_attempts`
- `observed`: outward `objective_gap_reason` remains preserved by projection from
  explicit transition state rather than stored claim duplication
- residual defects:
  `StopPathKernelBoundary` is still a boundary carrier rather than a final
  minimal `K_t`; broad evidence bundles still survive; theorem targets remain
  open; outward compatibility still includes string-shaped packaging
- final verdict:
  this slice removes one critic-visible overlap inside the returned kernel
  boundary and makes the `R` / `C` partition more explicit without widening
  scope
