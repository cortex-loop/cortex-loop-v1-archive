# Kernel Math Slice C-F-17 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: this pass started from a clean tree on the manual branch after
  `C-S-19`.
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
- `REPO_WORKFLOW.md`

## 3. Current Grounded Reality

- `observed`: `C-S-19` closed the active implementation seam and returned the
  branch to a clean slice boundary with no live next implementation artifact.
- `observed`: the A2 plan already required clean-boundary re-evaluation before
  any further implementation work in
  `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:499-519`.
- `observed`: the ideal formalism already pressured later slices to remove
  broad mixed transport and duplicated derivation in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`.
- `observed`: the recent latency/workflow investigation showed that some timing
  evidence is dominated by subprocess startup and storage/runtime envelope cost
  rather than by kernel-math changes:
  - bridge hooks construct a fresh `CortexKernel` per event in
    `cortex_ops_cli/gemini_hooks.py:36-45`;
  - store writes open a new SQLite connection per operation in
    `cortex/store.py:155-173`;
  - in-process hook recording writes through store persistence in
    `cortex/core.py:459-470`;
  - the bridge latency suite shells out through `subprocess.run(...)` in
    `tests/test_runtime_latency_regression.py:81-96`.
- `observed`: despite that, the active plan and ideal formalism did not yet say
  explicitly that host-envelope evidence and kernel-math evidence are different
  truth classes.

## 4. First-Principles Framing

- `observed`: Cortex remains one humane executive-layer product with a hard
  completion-boundary enforcement kernel, not a local cleanup or benchmark
  contest (`SOUL.md:29-47`, `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:505-519`).
- `observed`: the intended formal target remains explicit `X_t = (B_t, D_t,
  M_t)` plus bounded control, so mathematical elegance should be judged by that
  object and its derivations, not by environment-sensitive runtime envelope
  noise alone (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`).
- `inferred`: after `C-S-19`, the most important small move was not immediate
  new candidate selection. It was promoting the exposed kernel-vs-host
  distinction into active authority so the next decision pass uses the right
  evidence class.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
  - `docs/KERNEL_MATH_SLICE_C-F-17_AUDIT.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: exact primitive expected to disappear:
  - implicit ambiguity in active Phase C authority about whether host-envelope
    latency evidence should count as kernel-math truth by itself
- `observed`: invariants that could not move:
  - no runtime/product behavior change
  - no realization-model score change
  - keep host-envelope evidence visible
  - keep clean-boundary re-evaluation mandatory
  - keep Cortex's humane-executive / hard-enforcement product mission central
- `observed`: strongest nearby alternative that lost:
  - reopening candidate comparison immediately without authority sync, because
    that would leave the recent structural lesson easy to forget or
    misclassify in the next Phase C decision pass.

## 6. Implementation

- `observed`: `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md` now adds an explicit
  `Kernel Truth vs Host-Envelope Truth` rule beside the clean-boundary Phase C
  questions.
- `observed`: `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md` now states that
  subprocess startup, SQLite connection churn, git probing, bridge shelling,
  and similar operational-envelope costs are outside `B_t`, `D_t`, and `M_t`
  unless they directly change the kernel object or bounded transition law.
- `observed`: the formalism note now also marks treating host-envelope noise as
  kernel-math truth without a demonstrated change in `B_t`, `D_t`, `M_t`, or
  bounded transition law as a losing move.
- `observed`: `docs/KERNEL_MATH_HARDENING_LEDGER.md` now records this
  authority-sync slice and keeps the branch at a clean slice boundary with no
  live next-slice artifact yet.

## 7. Hardening Review

- `observed`: this slice changed no runtime code, no product behavior, and no
  realization scores.
- `observed`: the change keeps latency and workflow evidence visible rather
  than hiding it, but reclassifies it correctly as host-envelope evidence
  unless it changes the kernel object itself.
- `inferred`: this is the smallest honest move that keeps a real structural
  lesson active before the next Phase C candidate comparison.

## 8. Closure Review

- `observed`: the branch remains at a clean slice boundary after this pass.
- `observed`: there is still no live next implementation artifact selected yet.
- `inferred`: the next Phase C move should be fresh candidate comparison from
  the clean boundary, now using the explicit kernel-truth vs host-envelope-
  truth distinction carried by active authority docs.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_docs_hygiene.py`
- `python3 scripts/repo_workflow.py finalize --message "docs: sync kernel and host truth boundaries"`

## 10. Final Verdict

- `observed`: Slice `C-F-17` promotes the kernel-truth vs host-envelope-truth
  distinction into active Phase C authority without changing runtime behavior.
- `inferred`: this is the right next move for Cortex because it keeps the next
  candidate decision focused on whole-kernel elegance, the intended
  mathematical object, and the humane-executive / hard-enforcement product
  mission rather than on environment-sensitive latency noise.
