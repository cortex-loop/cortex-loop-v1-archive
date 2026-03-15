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
- Active net-positive campaign authority: `docs/MASTER_PLAN.md`, `docs/ARCHITECT_AUDITOR_INIT_PROMPT.md`, `docs/WORKER_PROMPT_TEMPLATE.md`
- Executive compatibility authority: `docs/EXECUTIVE_CONSTITUTION.md`, `docs/EXECUTIVE_STATE_SPEC.md`, `docs/EXECUTIVE_INTERFACES.md`
- Executive compatibility support: `docs/EXECUTIVE_MECHANISM_TRACKER.md`, `docs/EXECUTIVE_PACKET_FINISHED_AUDIT.md`, `docs/EXECUTIVE_PROOF_SKETCHES.md`, `docs/ARBITRATION_AND_CONTROL_ALLOCATION.md`, `docs/BIOLOGY_TO_MATH_TO_CODE.md`, `docs/GEOMETRY_AND_EVALUATION_SPEC.md`, `docs/OFFLINE_CONSOLIDATION_AND_BMR.md`, `docs/FINAL_INTEGRATED_AUDIT.md`
- Critique-support only: `docs/dossiers/`, `docs/CLAUDE_BOUNDEDNESS_POSTMORTEM.md`, `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`
- Maintainer workflow authority: `REPO_WORKFLOW.md`
- Historical context only: `docs/archive/plans/` and `_governance_archive/`

## Cortex Net-Positive Architect / Worker Workflow

- `docs/MASTER_PLAN.md` is the active campaign authority and default status-board surface for the net-positive program.
- The architect chooses one exact seam at a time, maps it to the master plan, and emits one worker prompt.
- The worker lands one seam or one blocker artifact only; do not widen scope.
- Keep benchmark truth current. If a slice changes benchmark interpretation, fixtures, or scorecards, update that status in the same slice or mark it stale.
- Do not do release, publish, or reconcile work by default during this campaign.
- Do not open executive expansion before the master plan re-entry gate is earned.
- Route process, not truth: regime, assurance, routing, and review objects stay control-only and do not rewrite kernel truth carriers.
- Keep regime and assurance separate; do not collapse assurance need into task size or boundedness.
- Do not add hard boundedness law before benchmark lane split, routing objects, and diagnostic evidence are live enough to justify promotion.
- If hard-law objects move, re-earn theorem closure, benchmark proof, and affected realization claims.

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
