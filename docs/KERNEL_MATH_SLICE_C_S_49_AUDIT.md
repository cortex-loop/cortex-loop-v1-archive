# Slice C-S-49 — reduce returned stop claims to the verdict core

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded implementation slice under the active kernel-first pre-critique
  program

`repo / workflow state`

- current branch: `codex/kernel-math-method-hardening`
- tree clean at slice start: yes
- local `main` vs `origin/main`: `0 1`
- canonical or intermediate state: explicit non-session manual branch; no
  publish/reconcile in this slice

`authority surfaces used`

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

`first-principles framing`

- problem being solved: after `C-S-48`, the strongest remaining critic-visible
  primitive was still inside the returned kernel object itself. `kernel.claims`
  stored several compatibility summaries that were derivable from a smaller
  claim core, so the returned `C` carrier still looked broader than the
  irreducible verdict/control semantics it was meant to expose.
- irreducible requirements involved:
  - preserve outward stop payloads and metadata;
  - preserve adapter-facing meaning;
  - do not widen into evidence redesign or broader object-model rewrite;
  - remove a real primitive rather than only renaming theorem targets.
- implementation choices under pressure:
  - Candidate A: theorem/proof surface. Strongest internal theorem candidate was
    hard-fact sufficiency, because `compute_stop_outcome(...)` already reads only
    `StopPathHardFacts` plus bounded control flags, but that would still leave
    the same critic-visible claim-carrier overlap alive.
  - Candidate B: semantic compression. Strongest live primitive was the
    overlapping terminal/control summaries stored inside returned
    `kernel.claims`.
  - Candidate C: evidence/output packaging. Broad `StopPathEvidence` remains,
    but no packaging primitive at this boundary beat shrinking the returned
    claim carrier itself.

`decision artifact`

- chosen seam: shrink `StopPathClaims` to the irreducible verdict core and
  derive compatibility projections only inside the shared outward claim-projection
  helper
- target files:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
  - `docs/KERNEL_MATH_SLICE_C_S_49_AUDIT.md`
- primitive expected to disappear: overlapping terminal/control compatibility
  summaries inside the returned claim carrier
- invariants that must not move:
  - `StopPathOutcome(kernel=..., evidence=...)` shape
  - `StopPathKernelBoundary(state, transition, claims)` shape
  - outward payload and close-session metadata fields
  - adapter-facing meaning
- strongest alternative that lost: theorem/proof hard-fact sufficiency
- what is deliberately not touched:
  - evidence bundle redesign
  - adapter redesign
  - release/publish workflow

`implementation trace`

- exact files changed:
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
  - `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
  - `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- exact seam changed:
  - `StopPathClaims` now stores only `session_status`, `stop_stage`, and
    `recommend_revert`;
  - `_project_stop_claim_surface(...)` now derives `feedback_mode`,
    `terminate_session`, `proceed`, and `enforcement_pass` from that smaller
    claim core plus the explicit returned transition;
  - focused tests now prove the returned claim carrier no longer stores those
    compatibility fields while outward behavior remains identical.

`commands and proof`

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session"`

`strongest proof`

- the returned claim carrier no longer has `feedback_mode`,
  `terminate_session`, `proceed`, or `enforcement_pass`, yet the shared outward
  projection still produces the same public stop fields from returned claims plus
  transition;
- the stop-runtime/core test surfaces stay green with outward behavior unchanged.

`residual defects`

- hard-fact sufficiency, deficit soundness/canonicality, memory sufficiency,
  broader projection conservativity, and adapter preservation remain open theorem
  targets;
- `StopPathKernelBoundary` is still not the final minimal `K_t`;
- `StopPathEvidence` remains broad beside the returned kernel boundary.

`later-phase concerns`

- none reopened in this slice; release remains parked and subordinate.

`final verdict`

- the strongest active obligation at this boundary was semantic compression, not
  theorem/proof or packaging;
- the primitive removed was overlapping terminal/control compatibility summaries
  inside `kernel.claims`;
- the returned kernel boundary is now smaller and more explicit without changing
  outward payloads or adapter-facing meaning.
