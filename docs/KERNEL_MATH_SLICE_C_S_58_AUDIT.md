# C-S-58 Audit — Remove Synthetic Unknown-Stop Fallback After Direct Gap Proof

## 1. Repo / Workflow State

- `observed`: branch at slice start was `codex/kernel-math-method-hardening`
- `observed`: tree was clean at slice start
- `observed`: `HEAD` at slice start was `5de5df648096a4797f2c9741ac2cfe22a871575c`
- `observed`: this remained the explicit non-session manual branch, so
  `python3 scripts/repo_workflow.py finalize --message "..."`
  was the correct closeout path
- `observed`: publish/reconcile remained out of scope

## 2. Authority Surfaces Read

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

## 3. True Current Boundary

- `observed`: the true current boundary was post-`C-S-57`, not an older
  pre-theorem boundary.
- `observed`: challenge, requirement/truth, contract, and invariant
  namespace-local canonicality tightenings had already landed.
- `observed`: the strongest remaining Gap-1 pressure was no longer a local
  namespace fallback hole; it was cross-namespace completeness /
  composition.
- `observed`: `run(...)` still carried a synthetic `unknown_stop_failure`
  branch at `cortex/stop_runtime.py:307`.

## 4. Why This Candidate Won

Internal Gap-1 comparison from the true current boundary:

- cross-namespace completeness / composition: **winner**
- remaining negative-boundary holes: lost
- canonical normalization / dedupe / ordering holes: lost
- remaining fallback / authority-order holes: lost

Why cross-namespace completeness / composition won:

- `observed`: stop runtime still had a branch intended to repair a failing
  verdict with an empty `objective_gap_signature`
- `observed`: that meant the repo still had not earned the claim that current
  live non-`completed`, non-`stuck` verdict producers already induce canonical
  deficits directly
- `observed`: the synthetic branch was also inert because
  `"unknown_stop_failure"` is not a parseable objective-gap entry under
  `cortex/objective_gap_entries.py:37`
  and `cortex/objective_gap_entries.py:59`

This was stronger than another namespace-local theorem note because it sat at
the whole-`alpha_c(E)` composition boundary.

## 5. Exact Mathematical Gap At Session Start

At slice start, live code still said:

- if `verdict.session_status != "completed"`
- and `verdict.session_status != "stuck"`
- and `objective_gap_signature` is empty
- then append `"unknown_stop_failure"` into the `contract` slice and renormalize

That happened at `cortex/stop_runtime.py:307`.

This fell short mathematically in two ways:

1. It showed the repo still had not proved that current live failing verdict
   producers induce canonical deficits directly.
2. The injected token was not a valid canonical gap entry, so even as a
   fallback it did not actually survive normalization.

## 6. Exact Files Changed

- `cortex/stop_runtime.py`
- `tests/test_stop_runtime.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_SLICE_C_S_58_AUDIT.md`

## 7. Exact Seam Changed

- removed the inert synthetic `unknown_stop_failure` branch from
  `cortex/stop_runtime.py:307`
- added focused runtime proofs that the current live failing verdict producers
  already induce canonical deficits directly:
  - contract failure
  - challenge failure
  - requirement failure
  - invariant failure

## 8. Strongest Proof Added

Focused proof added in `tests/test_stop_runtime.py`:

- failing stop-contract runs keep canonical contract deficits without synthetic
  fallback
- failing challenge runs keep canonical challenge deficits without synthetic
  fallback
- failing requirement runs keep canonical requirement deficits without synthetic
  fallback
- failing invariant runs keep canonical invariant deficits without synthetic
  fallback

The theorem tightened here is:

- current live non-`completed`, non-`stuck` verdict producers induce direct
  canonical deficits, so no synthetic post-`alpha_c(E)` repair branch is
  needed

## 9. Commands Run

- `git branch --show-current`
- `git rev-parse HEAD`
- `git status --short --branch`
- `python3 -m pytest -q tests/test_stop_runtime.py -k "gap_complete or missing_challenge_gap_entries_without_diagnostic_carrier"`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_stop_signals.py tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: remove synthetic stop failure fallback"`

## 10. Residual Theorem Gap After Landing

- `observed`: this slice does **not** prove full broader deficit
  soundness/canonicality across every possible future producer shape
- `observed`: it proves the current live failure producers no longer need a
  synthetic post-`alpha_c(E)` fallback
- `observed`: open theorem pressure still includes:
  - broader deficit canonicality beyond current bounded surfaces
  - memory sufficiency / `rho` sufficiency
  - projection conservativity beyond current shared seams
  - adapter-preservation proof pressure

## 11. Final Verdict

- `observed`: the slice removed one live primitive
- `observed`: the removed primitive was exactly weakening the theorem surface
  because it signaled incomplete `alpha_c(E)` composition while not actually
  repairing it
- `inferred`: this is real mathematical progress because the repo now earns a
  sharper claim: current live failing verdict paths induce canonical deficits
  directly, rather than relying on a dead synthetic backfill branch
