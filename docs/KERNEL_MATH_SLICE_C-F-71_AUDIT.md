# Kernel Math Slice C-F-71 Audit

Date: 2026-03-11

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`.
- `observed`: the pass began from a clean tree after `C-F-70`.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- live code in `cortex/stop_runtime.py`, `cortex/stop_signals.py`,
  `cortex/stop_policy.py`, `cortex/requirements.py`, `cortex/invariants.py`,
  `cortex_ops_cli/gemini_hooks.py`, and
  `cortex_ops_cli/openai_app_server_bridge.py`

## 3. Current Grounded Reality

- `observed`: the first paper draft was strong as a narrative scaffold but
  still read too much like a confident position paper and not enough like an
  implementation-grounded formalization.
- `observed`: the live implementation still returns a mixed stop object in
  `cortex/stop_runtime.py:55-71`, so the paper needed a sharper live-vs-target
  distinction.
- `observed`: adapter preservation is part of the kernel mission, so the paper
  needed a more explicit adapter-preservation principle.

## 4. First-Principles Framing

- `inferred`: a mathematically serious paper draft must distinguish:
  - what the formal object is;
  - what the implementation already embodies;
  - what remains theorem-shaped intent rather than proof.
- `inferred`: the paper becomes more useful for kernel-perfecting work if it
  is more critical, less triumphant, and more explicit about live code limits.

## 5. Decision Artifact

- `observed`: chosen seam:
  - `docs/KERNEL_MATH_PAPER_DRAFT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
  - `docs/KERNEL_MATH_SLICE_C-F-71_AUDIT.md`
- `observed`: exact governance gain:
  - the paper draft now distinguishes the live implementation from the target
    kernel object, makes adapter preservation explicit, and states claim
    discipline clearly enough for publication-oriented refinement

## 6. Implementation

- `observed`: no runtime code changed.
- `observed`: `docs/KERNEL_MATH_PAPER_DRAFT.md` was rewritten around:
  - scope and claim discipline
  - live kernel versus target kernel
  - explicit adapter-preservation principle
  - a clearer humane-support-as-projection argument
  - a more honest section on implementation gaps that still matter

## 7. Hardening Review

- `observed`: this slice does not make the implementation more elegant by
  itself.
- `inferred`: it raises the bar on later implementation slices by making the
  paper scaffold harder to satisfy with residue-only cleanup.

## 8. Closure Review

- `observed`: the branch returned to a clean boundary after this slice.
- `observed`: this slice does not declare closure or select a live
  implementation seam.
- `inferred`: the next honest move remains a fresh clean-boundary comparison
  under the stronger paper-ready standard.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 -m pytest -q tests/test_adapters.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py tests/test_gemini_fixture_hygiene.py tests/test_gemini_fixture_provenance.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: refine kernel paper draft"`

## 10. Final Verdict

- `observed`: the second draft is more precise, more critical, and more
  implementation-grounded than the first.
- `observed`: it is now a better scaffold both for publication and for judging
  whether later kernel work really improves the formal core.
- `inferred`: this is the smallest honest paper-draft refinement slice before
  any later structural implementation choice.
