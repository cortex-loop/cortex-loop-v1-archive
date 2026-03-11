# Slice C-S-45 Audit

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
  `d67366928559f4f893d2c69622edd969bdbfcf60`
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
  even after explicit `H_t`, bounded `rho`, and bounded `C_t`-like carriers had
  landed, the live returned stop boundary still split semantics across
  `StopPathOutcome(kernel_state=..., evidence=...)`, a separate returned
  `StopPathTransition(...)`, and helper-mediated `canonical_claims(...)`
  rebuilding.
- irreducible requirements involved:
  keep outward payload and adapter-visible meaning materially unchanged; preserve
  `StopPathEvidence`, `StopPathTransition`, and `StopPathClaims`; avoid evidence
  redesign, adapter redesign, and broad rewrite pressure.
- implementation choice under pressure:
  move one step closer to a smaller explicit returned kernel object by grouping
  `state`, `transition`, and `claims` inside one kernel boundary carrier, while
  removing the main-path helper recomputation of claims.

## 5. Decision Artifact

- chosen seam:
  introduce `StopPathKernelBoundary(state=..., transition=..., claims=...)`
  inside `StopPathOutcome(kernel=..., evidence=...)`, make `run(...)` return
  only that boundary object plus evidence, and build `claims` once from the
  final stop verdict and transition.
- target files:
  `cortex/stop_runtime.py`, `cortex/core.py`, `tests/test_stop_runtime.py`,
  `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`,
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`,
  `docs/KERNEL_MATH_PAPER_DRAFT.md`,
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`,
  `docs/KERNEL_MATH_HARDENING_LEDGER.md`,
  `docs/KERNEL_MATH_SLICE_C_S_45_AUDIT.md`
- primitive expected to disappear:
  separate returned `StopPathTransition` peer transport plus main-path
  helper-mediated canonical-claim recomputation
- invariants that must not move:
  outward payload shape, adapter-visible meaning, `StopPathEvidence`,
  `StopPathTransition`, `StopPathClaims`, current objective-gap taxonomy, and
  bounded control semantics
- strongest alternative that lost:
  theorem/proof-facing tightening of projection conservativity lost because the
  critic-visible structural split across returned semantic carriers was still a
  stronger live primitive than another proof-facing note or helper refactor
- what is deliberately not touched:
  evidence redesign, adapter redesign, theorem-target rewording without code
  change, and full `K_t` / `O_t` embodiment

## 6. Implementation Trace

- exact seam changed:
  `StopPathRunner.run(...)` now returns one `StopPathOutcome` carrying
  `kernel=StopPathKernelBoundary(...)` plus `evidence`;
  `StopPathKernelBoundary` groups explicit `state`, `transition`, and `claims`;
  `claims` are built once from the final verdict/transition inside `run(...)`;
  `cortex/core.py` now consumes `stop_outcome.kernel` directly;
  `response_warnings(...)`, `close_session_metadata(...)`, and
  `response_payload(...)` default to stored kernel claims and only re-derive
  claims on explicit override paths.
- strongest proof:
  the live runtime now has one explicit returned kernel boundary object instead
  of a peer tuple plus helper rebuilding, while the outward payload and metadata
  surfaces still read the same claim-bearing values.

## 7. Verification

- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session"`
- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_gemini_hooks_bridge.py tests/test_adapters.py tests/test_structure_boundaries.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

## 8. Verdict

- `observed`: `StopPathKernelBoundary` is now live in
  `cortex/stop_runtime.py:96-106`
- `observed`: `run(...)` now builds `claims` once and returns one explicit
  kernel boundary plus evidence in `cortex/stop_runtime.py:321-360`
- `observed`: `core.on_stop(...)` now reads stored returned claims rather than
  calling the helper path in `cortex/core.py:379-465`
- `observed`: outward payload and metadata behavior remain materially unchanged
  because response helpers still project from the same explicit claims plus
  evidence
- residual defects:
  `StopPathKernelBoundary` is still a returned boundary carrier, not the final
  minimal `K_t`; broad evidence bundles still survive; theorem targets remain
  open
- final verdict:
  this slice makes the returned stop boundary materially smaller and more
  explicit for outside critique without widening into rewrite theater
