# Host Invariant Consistency Fix Guide

Status: proposed bounded follow-up
Scope: operational validation consistency for host invariant tooling
Non-goals: kernel-ontology work, theorem-gap work, adapter-semantics work, release/publish/reconcile, or generic Python environment management

This guide is a working follow-up for the host invariant consistency issue. It does not by itself reopen kernel-completion phases or change runtime-status truth surfaces.

## 1. Governing Goal

Make the user-facing installed `cortex check` and actual host invariant execution tell the same truth on the observed host split.

This is an operational truth fix, not a kernel-math refactor.

The fix is done only when the installed CLI path and the actual host invariant execution path either:

- both succeed through the same bounded interpreter/pytest resolution rule, or
- both fail for the same reason.

Anything weaker is still drift.

## 2. Why This Is In Scope

Cortex is a hard completion-boundary product, and invariants are part of the stop-path evidence surface that makes completion trustworthy. Shipped runtime and adapter surfaces are part of product truth, so a mismatch between preflight/check reporting and actual invariant execution is in scope as an operational validation integrity defect. It is not a theorem defect unless it changes kernel-owned state or claim-bearing meaning.

This guide stays bounded by `PHI_MINIFY`, `PHI_MISSION`, and `PHI_NICHE`: fix the observed consistency defect, do not expand Cortex into a general interpreter-selection framework.

Relevant authority context:

- [../AGENTS.md](../AGENTS.md)
- [KERNEL_COMPLETION_MASTER_GUIDE.md](KERNEL_COMPLETION_MASTER_GUIDE.md)
- [ADAPTERS.md](ADAPTERS.md)
- [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md)
- [CORTEX_REALIZATION_MODEL.md](CORTEX_REALIZATION_MODEL.md)
- [KERNEL_MATH_MASTER_PLAN.md](KERNEL_MATH_MASTER_PLAN.md)
- [KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md](KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md)
- [../SOUL.md](../SOUL.md)
- [../SOUL_ADDENDUM.md](../SOUL_ADDENDUM.md)

## 3. Current Known State

From the current audit:

- repo code already landed the shared host-pytest resolution seam;
- focused tests passed;
- direct runner behavior under the pipx interpreter is fixed;
- the remaining mismatch is that the installed `cortex` CLI in this workspace still points at stale site-packages code.

Therefore the active problem is no longer "find the bug in repo code."
It is "make the installed execution surface actually use the fixed code, then re-run the proof."

## 4. Classification

This issue belongs to:

- operational validation integrity
- host invariant tooling consistency
- installed-surface truth

It does not currently belong to:

- kernel integrity
- theorem closure
- `H/D/S/M/R/A/C/O` ontology work
- Claude native stop-boundary semantics
- the known Claude `SessionStart` caveat

Keep those locked unless the live repo directly falsifies that separation. The kernel-completion program remains a separate authority track.

## 5. Definition of Done

The seam is done only when all of the following are true:

1. the installed `cortex` command is confirmed to run the current fixed code;
2. installed `cortex check` and actual host invariant execution use the same bounded interpreter/pytest resolution rule;
3. the strict-path proof is rerun on the installed CLI surface, not only the repo checkout/module surface;
4. the installed CLI result and the direct runner result agree;
5. no runtime-status or realization-model docs changed unless the public truth actually changed.

Do not mark this complete from repo tests alone.

## 6. Architect Workflow

### Phase A - Freeze repo truth

The architect should first confirm that no new repo worker seam is justified yet.

Required checks:

- clean tree
- active branch / HEAD
- the landed repo patch is still present in the expected files
- focused tests still pass
- no kernel-completion phase is reopened by this issue

If all of that is true, mark the repo code seam as:

- `strong_enough` or `landed_in_repo`
- but not `fully_closed_in_workspace`

This avoids reopening code work by momentum. Cortex prefers truthful blockers over fake progress.

### Phase B - Installed CLI recovery

This is the next actual seam.

The architect should run an operator/environment recovery step, not a worker code step.

Required checks:

1. identify the actual installed `cortex` entrypoint in use;
2. identify its shebang / interpreter;
3. identify the site-packages source of `_check_report.py`;
4. confirm whether that installed copy is stale relative to the repo `HEAD`;
5. refresh/reinstall the local pipx Cortex install from the current checkout;
6. verify that the installed `_check_report.py` and installed `cortex/invariants.py` now contain the landed resolver logic.

The goal here is not "reinstall until green."
The goal is: prove the installed CLI surface now points at the same code boundary the repo tests exercised.

### Phase C - Re-run the proof matrix

After install recovery, rerun the same bounded proof across the three relevant surfaces:

1. installed CLI surface
   - `cortex check` under the strict `PATH` shape that originally failed

2. installed interpreter module surface
   - module invocation through the same interpreter backing the installed CLI

3. direct runner surface
   - direct `InvariantRunner` / `_host_pytest_command(...)` proof under the same `PATH` conditions

Optional:

- a fresh Claude live pass lane is not required unless something unexpectedly suggests stop-boundary drift

The proof succeeds only if the installed CLI and the execution path now agree.

### Phase D - Interpret honestly

The architect should then choose exactly one of these verdicts:

#### D1. Fully landed

Use this only if the installed CLI now agrees with actual host invariant execution and the strict-path proof passes or fails identically for the same reason.

#### D2. Bounded truthful failure

Use this if the installed CLI now agrees with execution, but both truthfully fail because no usable shared interpreter exists.

This is a valid end state.

#### D3. Install/workflow blocker

Use this if the repo patch is correct but the install surface still cannot be refreshed cleanly onto the current code.

This opens a new install/workflow seam, not a kernel seam.

#### D4. Policy blocker

Use this only if a fresh installed surface still reveals that the repo does not actually have a stable precedence rule for choosing the authoritative interpreter for host invariants.

This should produce a policy/blocker artifact, not a generic patch.

## 7. Only Reasons To Open Another Worker Chat

Do not open another repo worker seam unless one of these is true:

1. the normal local refresh path for the installed CLI is missing, broken, or misleading;
2. a fresh install still imports stale code;
3. a fresh install uses current code, but `cortex check` and actual host invariant execution still disagree;
4. the disagreement can no longer be fixed honestly without defining an explicit interpreter-authority policy.

If none of those are true, the architect should stay in operator-recovery mode.

## 8. Scope Guard

### In scope

- installed CLI drift
- check-path vs execution-path consistency
- bounded interpreter/pytest resolution truth
- tiny install/workflow clarifications if the public behavior is otherwise misleading

### Out of scope

- general Python environment management
- Poetry/uv/pyenv/asdf universal discovery
- Claude startup semantics
- kernel completion phases
- theorem-gap work
- broad realization-model rewrites

This stays consistent with the repo's smallest-useful-change rule and the requirement that bridges/runtime layers preserve kernel truth rather than widening product scope.

## 9. Docs / Truth-Surface Rule

Assume no public doc sync by default.

Only update docs if one of these becomes true:

- the install/refresh workflow the repo implicitly expects is not actually enough;
- the public claim about what `cortex check` guarantees is now inaccurate;
- the final installed behavior changes a runtime truth surface materially.

Do not edit runtime status or realization claims casually. That truth surface is protected.

## 10. Architect Output Format For This Fix

For each architect cycle, return exactly:

### SECTION 1 - RECONFIRMED BASELINE

- branch / tree / HEAD
- repo patch present or not
- issue class: operational only vs kernel/theorem

### SECTION 2 - INSTALL SURFACE STATUS

- installed CLI path
- interpreter path
- stale or fresh site-packages status
- whether repo and installed surfaces match

### SECTION 3 - PROOF MATRIX

- installed `cortex check`
- installed module invocation
- direct runner proof
- whether they agree

### SECTION 4 - VERDICT

Choose exactly one:

- fully landed
- bounded truthful failure
- install/workflow blocker
- policy blocker

### SECTION 5 - NEXT STEP

- none
- operator recovery step
- one exact worker prompt
- one blocker artifact prompt

### SECTION 6 - HONEST REMAINING RISK

State what remains open after the current cycle.

End with:

- `SEAM STATUS: <one line>`
- `INSTALLED CLI FRESH OR STALE: <one line>`
- `CHECK VS EXECUTION AGREEMENT: <one line>`
- `NEXT ACTION: <one line>`
- `WHY THIS IS THE STRONGEST HONEST MOVE: <2-5 sentences>`

## 11. Explicit Do-Not List

Do not:

- reopen kernel-ontology work
- reopen theorem-gap work
- widen into adapter-preservation proof work
- treat Claude `SessionStart` as part of this seam
- "fix" this by probing one interpreter in reporting and another in execution
- build a generic interpreter manager
- mark the seam done before the installed CLI proof passes

The failure mode to avoid is false confidence. A green check path on one interpreter with execution still running on another is worse than an obvious failure. Cortex is supposed to make the work more trustworthy, not merely more reassuring.
