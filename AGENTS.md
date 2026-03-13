# Cortex Repo Agent Contract

This file applies to agents editing this repository.
It does not define runtime policy for downstream Cortex users.

## Required decision loop

Run this loop three times: before coding, before finalizing a change, and before handoff.

1. `PHI_MINIFY` — Is this the smallest change that solves the problem?
2. `PHI_MISSION` — Does this improve Cortex’s completion-boundary enforcement mission directly?
3. `PHI_NICHE` — Is this the right mechanism for this problem, or generic bloat?

If any answer is no, redesign or cut scope.

## Hard stops

- Do not add complexity without measured reliability gain.
- Do not add abstractions broader than the target problem.
- Do not keep dead scaffolding.
- Do not treat archived plan docs as active authority.
- Do not treat `eval/study/` as product or kernel design authority unless the task explicitly asks for study verification or study recovery.

## Repo Hygiene Guard (Contributor workflow only)

These rules apply to people/agents editing this repository. They are not runtime
gates for downstream Cortex users.

- Do not commit personal/client project names, domains, or account handles.
- Do not commit absolute local paths.
- Keep docs/comments/commit messages in neutral technical language.
- Avoid persona branding in repo text.
- Use anonymized labels in evidence artifacts (`project_a`, `workspace_b`).
- If a claim needs private evidence, summarize it and keep private artifacts out of git.

## Change Narration Discipline

To keep the repository looking professionally maintained:

- Commit and PR titles must describe the resulting state, not internal cleanup process.
- Prefer concise end-state wording (`Initial snapshot`, `docs: adjust wording in README`).
- Avoid transitional/meta phrasing (`scrubbed`, `final polish`, `public snapshot`, `quick fix`).
- Keep language stable and technical; no dramatic or temporary-sounding narration.

## Authority and planning

- Active launch/status authority: `docs/LAUNCH_PLAN.md`, `docs/ALPHA_RELEASE_PLAN.md`, `docs/INSTALL.md`, `docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`, `docs/CORTEX_REALIZATION_MODEL.md`
- Parked release-linked plan authority: `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- Current governing kernel-program authority: `docs/KERNEL_COMPLETION_MASTER_GUIDE.md`, `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- Active response-edge minimality follow-on authority: `docs/S_TIER_FINAL_POLISH_PROGRAM.md`
- Landed prior follow-on provenance: `docs/POST_GUIDE_S_TIER_ELEGANCE_PROGRAM.md`
- Current kernel-math technical authority: `docs/KERNEL_MATH_NOTE.md`, `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`, `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`, `docs/KERNEL_MATH_MASTER_PLAN.md`, `docs/KERNEL_MATH_HARDENING_LEDGER.md`, `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`, `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`, `docs/KERNEL_MATH_PAPER_DRAFT.md`, `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- Historical or old-threshold kernel provenance: `docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`, `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md`, `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md`, `docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md`
- Maintainer workflow authority: `REPO_WORKFLOW.md`
- Historical context only: `docs/archive/plans/`, `_governance_archive/`

## Kernel-Math Audit Discipline

- For active kernel-program work, keep `docs/KERNEL_MATH_HARDENING_LEDGER.md` current.
- Every kernel-math slice or governance pass should record, at minimum: repo/workflow state, authority surfaces used, first-principles framing, decision artifact, exact seam, primitives expected to disappear, commands/tests run, strongest proof, residual defects, later-phase concerns, and final verdict.
- Keep that ledger audit-grade: use exact file + line references, label important claims as observed/inferred/uncertain when helpful, and do not dump raw chain-of-thought.

## Kernel-Math Strategy Guard

- For active kernel-program work, do not treat the release plan's initial slices or the old Phase C closure threshold as standing permission either to keep exhausting local candidates by habit or to stop by default once the branch feels calmer.
- At each clean kernel-program boundary, reopen candidate comparison from the remaining major areas before starting another implementation slice.
- Keep Cortex's product mission central: one humane executive-layer product with a hard completion-boundary enforcement kernel. Kernel-math work that improves local neatness but weakens truthful completion, boundedness, or humane support is drift.
- Treat shipped adapters as part of product truth. A kernel hardening story is incomplete if adapter-preservation is not still true or is only assumed.
- Before selecting a kernel slice or preserving a defer, ask whether a mathematically serious external reviewer would judge the kernel more explicit, minimal, and robust after the change. If the answer is no, reopen strategy instead of continuing by momentum.
- Prefer slices that move the kernel toward explicit hard-gate facts `H_t`, deficit state `D_t`, current stop signature `S_t` where needed for dynamics, and minimal memory `M_t`, and that remove live primitives rather than adding terminology or local compatibility machinery.
- Prefer slices where humane explanation and adapter-facing stop explanation become boundary projections from canonical kernel state rather than extra kernel-owned transport.
- In late kernel hardening, prefer slices that reduce top-level kernel-object shape or collapse a full projection path. If a candidate only strips nested residue while adding similar projection scaffolding, it should lose unless the shape reduction or proof gain is still clear.
- Treat the late-phase target as a bounded internal split between canonical kernel state, surviving evidence boundary, and outward projection helpers. That split is representation discipline, not permission to create a second kernel or broader subsystem.
- In late kernel hardening, prefer slices and plans that make the formal maps explicit: hard-fact extraction `eta`, deficit abstraction `alpha`, stop-signature extraction `sigma`, verdict `nu`, dynamics `rho`, bounded control `pi`, canonical claims `Sigma`, and output/witness projection `Omega`.
- If the next honest gain is a broader bounded structural or theorem-facing candidate, choose that over another micro-slice.

## Kernel Completion Architect / Worker Workflow

- The architect chooses one exact seam at a time from `docs/KERNEL_COMPLETION_MASTER_GUIDE.md` and locks prior wins unless live repo truth falsifies them.
- The worker lands one seam or one blocker artifact, not multi-phase cleanup.
- Every kernel-completion slice must map to the guide status board, keep `docs/KERNEL_MATH_HARDENING_LEDGER.md` current, and re-earn theorem closure after any object-model change.
- No release, publish, or reconcile work is in scope by default for completion slices.
- Do not open `U_t`, `V_t`, identity/social expansion, or adapter movement unless the current seam honestly requires it and the guide permits it.
- After the completion-guide and post-guide finish lines are landed, stricter response-edge minimality work is governed by `docs/S_TIER_FINAL_POLISH_PROGRAM.md`; do not reopen `docs/KERNEL_COMPLETION_MASTER_GUIDE.md` or `docs/POST_GUIDE_S_TIER_ELEGANCE_PROGRAM.md` as if they were unfinished.

## Realization model guard

- `docs/CORTEX_REALIZATION_MODEL.md` is a protected truth surface. Do not edit realization scores, runtime-strength claims, blocker summaries, or host-limitation claims casually.
- No realization-model score change, runtime-strength change, or major runtime summary change is allowed without exact evidence from the current repo or committed runtime evidence artifacts, including file + line citations and an explicit reason for the change.
- If a landed change materially affects any scored runtime function, either update `docs/CORTEX_REALIZATION_MODEL.md` in the same change or state explicitly in the handoff why the realization score does not change.
- Do not raise realization because confidence increased. Do not raise confidence because implementation improved. Update those separately and say which one changed.
- If new evidence conflicts with prior evidence, do not overwrite the old story silently. Preserve the contradiction in notes/provenance, lower confidence or mark the affected runtime/function mixed or stale when appropriate, and keep the historical evidence legible.
- If a host/runtime version changes, review the affected realization rows for staleness even if the score does not move yet.
- Keep the realization model publicly readable. Do not turn it into maintainer shorthand, private jargon, or aspirational marketing copy.
- If `docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`, and `docs/CORTEX_REALIZATION_MODEL.md` disagree materially on runtime status, blocker shape, or realization claims, treat that as a truth mismatch and fix it before handoff.
- Do not describe bridge- or assisted-mode compensation as a different Cortex philosophy. If a runtime-specific layer adds meaning the kernel does not own, treat that as drift, not realization.

## Session-close contract

Follow `REPO_WORKFLOW.md` for the managed session workflow.

- Canonical development and release repo: `github.com/cortex-loop/cortex-loop`.
- The personal `howaeri/cortex-loop` repo is archive-only and is not a default editing target.
- If the clone `origin` is not the canonical org repo, stop immediately unless the task explicitly targets archive recovery or historical reference.
- If the canonical clone public identity is not configured or does not match the repo-local `configure-clone` values, stop immediately and fix that before editing.
- In this maintainer workspace, the expected public identity is `howaeri <32343362+howaeri@users.noreply.github.com>`, not `erika504` or any private/employer email.
- Before the first repo-editing step of a chat, make sure local `main` is reconciled with `origin/main`. If it is not, run `python scripts/repo_workflow.py sync-main` or reconcile manually before editing.
- At the first repo-editing step of a chat, if `HEAD` is `main` and local `main` matches `origin/main`, run `python scripts/repo_workflow.py start-session --agent codex`.
- If tracked edits already exist on `main`, do not keep working there. Either discard them and restart from synced `main`, or move them immediately to an explicit manual branch and use `python scripts/repo_workflow.py finalize --message "<scope>: <end-state summary>"`.
- If `HEAD` is not `main` and not a managed session branch created for the current chat, say so immediately and reconcile before editing, unless the task explicitly requires staying on an existing non-session review/manual branch.
- If the task explicitly requires an existing non-session review/manual branch, do not run `start-session` or `close-session`; stay on that branch, use `python scripts/repo_workflow.py finalize --message "<scope>: <end-state summary>"`, and leave merge/reconciliation to the manual branch owner. Managed session branches created by `start-session` must use `close-session`; `finalize` is only for explicit non-session review/manual branches.
- If a task is explicitly bound to an existing non-session branch, keep implementation, verification, and handoff on that same branch unless the user explicitly approves branch reconciliation. Treat same-task work that lands on another branch as unreconciled drift until it is moved back or the branch binding is explicitly changed.
- For managed session branches, before final handoff run `python scripts/repo_workflow.py close-session --message "<scope>: <end-state summary>"`.
- After `close-session`, local `main` is intentionally ahead of `origin/main`. Do not start a second managed session from that state. The next step is to push a review branch, open a PR, and then reconcile local `main` with `python scripts/repo_workflow.py sync-main --adopt-origin` after merge.
- Do not bump package versions, create release tags, or move `CHANGELOG.md` entries from `Unreleased` into a version heading unless the task explicitly says release-prep or release.
- Final handoff must include the ending branch, commit hash or `no commit`, verification summary, and `PHILOSOPHY_AUDIT`.
- If the change should land publicly, also report the landed local commit, whether a review branch was pushed, the PR URL if one exists, and whether local `main` was resynced after merge.
- If nothing changed, explicitly say `no commit` and `clean tree`.
- Never end a managed session off `main` after closeout. Intentional review/manual branches are the only exception, and that exception must be explicit up front.

## Required handoff block

Every final summary from an agent editing this repo should include:

`PHILOSOPHY_AUDIT`
- `PHI_MINIFY`: pass|fail + one-line evidence
- `PHI_MISSION`: pass|fail + one-line evidence
- `PHI_NICHE`: pass|fail + one-line evidence
- `CUT_LIST`: what was removed, or why nothing could be removed
