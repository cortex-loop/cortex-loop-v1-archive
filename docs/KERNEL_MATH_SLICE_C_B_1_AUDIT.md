# Kernel Math Slice C-B-1 Audit

## 1. Repo / Workflow State

- `observed`: the slice ran on the explicit manual branch
  `codex/kernel-math-method-hardening`, not on canonical `main`.
- `observed`: the branch started from a clean tree and stayed inside a single
  evidence / deficit representation seam.
- `observed`: local `main` was behind `origin/main` at slice start
  (`4d0efb0ea143031a042dee9e90aadf38c3d0132d` vs
  `ce040685e9aee75951d833332e443153e892130b`), so this pass was correctly
  treated as manual-branch work rather than canonical-state editing.

Why it matters:

- the repo contract in `AGENTS.md:73-82` allows explicit non-session manual
  branches, but requires bounded branch-local work and `repo_workflow.py finalize`
  rather than managed-session workflow.

## 2. Authority Surfaces Read / Missing

- `observed`: read
  - `AGENTS.md:45-57`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:141-194`
  - `docs/KERNEL_MATH_NOTE.md:490-619`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md:372-620`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md:24-430`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md:69-134`
- `observed`: no required authority file for this slice was missing.
- `observed`: no material code-vs-doc contradiction was found for the chosen seam.

Why it matters:

- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:191-194` keeps release parked behind
  solid-foundation hardening.
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md:379-457` keeps Candidate B/C/D/E
  alive as alternatives that must be rejected honestly, not assumed away.
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md:240-264` requires primitive
  disappearance before simplicity claims.

## 3. Current Grounded Reality

- `observed`: unresolved obligations still moved through string gap entries in
  `cortex/challenges.py:110-160`, `cortex/requirements.py:38-394`, and
  `cortex/stop_signals.py:239-323`.
- `observed`: stop-runtime repair-target construction reparsed those entries
  through ad hoc local string parsing in the target seam represented by
  `cortex/stop_runtime.py:592-780`.
- `inferred`: the representation itself was still load-bearing and useful, but
  the distributed hand-written encoding/parsing was a real structural weakness.
- `uncertain`: a broader typed deficit algebra may still be better later, but
  current evidence did not justify pulling it into this first slice.

Why it matters:

- the live weakness was not that gap entries were strings per se; it was that the
  wire format had no canonical producer/consumer seam.

## 4. First-Principles Framing

- `observed`: the kernel must carry unresolved obligations in a way that is
  truthful, auditable, and bounded (`docs/KERNEL_MATH_NOTE.md:503-617`).
- `observed`: this slice did not need to solve typed deficits, evidence algebra,
  or object splitting to improve that honesty.
- `inferred`: the smallest real improvement was to canonicalize the current
  objective-gap entry wire format rather than widen representation or control.

Why it matters:

- this keeps the slice inside one seam and avoids confusing “better object model”
  with “better kernel truth.”

## 5. Slice Decision Artifact

- `observed`: chosen slice = canonical objective-gap entry codec over the current
  string wire format (`docs/KERNEL_MATH_HARDENING_LEDGER.md:96-133`).
- `observed`: target files:
  - `cortex/challenges.py`
  - `cortex/requirements.py`
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - targeted tests
- `observed`: primitive expected to disappear:
  - local hand-written `f"{subject}:{gap_kind}"` /
    `f"{field}:{subject}:{gap_kind}"` producers
  - local `partition(":")` / `rpartition(":")` repair-target parsing in
    `cortex/stop_runtime.py:592-780`
- `observed`: invariants protected:
  - hard verdict law in `cortex/stop_policy.py:16-88`
  - bounded action set in `cortex/stop_policy.py:115-127`
  - truthful stuck behavior
  - current gap-entry wire format
- `observed`: strongest nearby alternative that lost = typed deficit algebra
  first, because it would have widened representation and object-model work in
  the same slice (`docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md:399-432`).

## 6. Implementation

### 6.1 Exact seams changed

- `observed`: new canonical codec file:
  `cortex/objective_gap_entries.py:6-64`
- `observed`: active producer seams now encode through the codec in:
  - `cortex/challenges.py:110-160`
  - `cortex/requirements.py:38-394`
  - `cortex/stop_signals.py:239-323`
- `observed`: active repair-target consumers now parse through the codec in
  `cortex/stop_runtime.py:603-780`

### 6.2 What changed

- `observed`: introduced `ObjectiveGapEntry`, `encode_gap_entry`,
  `encode_gap_entry_with_detail`, and `parse_objective_gap_entry` in
  `cortex/objective_gap_entries.py:6-64`.
- `observed`: replaced live producer-side string assembly with helper calls in
  `cortex/challenges.py:112-159`, `cortex/requirements.py:44-390`, and
  `cortex/stop_signals.py:267-322`.
- `observed`: replaced live consumer-side `partition` / `rpartition` parsing with
  `parse_objective_gap_entry(...)` in `cortex/stop_runtime.py:603-780`.

### 6.3 What did not change

- `observed`: no change to `cortex/stop_policy.py`.
- `observed`: no change to hard verdict priorities or bounded action set.
- `observed`: no change to runtime adapters, public docs, release surfaces, or
  object model.

### 6.4 Diff summary before final branch finalize

- `observed`: code seam diff summary at implementation review time:
  - `cortex/challenges.py`: `+7 / -6`
  - `cortex/requirements.py`: `+29 / -18`
  - `cortex/stop_runtime.py`: `+15 / -14`
  - `cortex/stop_signals.py`: `+7 / -6`
  - `cortex/objective_gap_entries.py`: new file
  - `tests/test_objective_gap_entries.py`: new file

Why it matters:

- the blast radius stayed inside one representation seam.

## 7. Hardening Review

- `observed`: the new primitive is real, not decorative:
  - active producer seams now route through the codec;
  - active repair-target seams now route through the codec.
- `observed`: the old local parsing primitive is gone from the active consumer
  seam; there are no remaining `partition(":")` / `rpartition(":")` branches in
  `cortex/stop_runtime.py`.
- `observed`: the current wire format still supports both pair entries like
  `REQ-1:missing` and triple entries like
  `modified_files:src/app.py:unverified` through
  `cortex/objective_gap_entries.py:12-49`.
- `inferred`: this is more structurally honest because the current string wire
  format now has one codec rather than many local conventions.
- `uncertain`: this does not settle typed deficits or evidence algebra; it only
  makes the current representation less brittle.

## 8. Closure Review

- `observed`: Candidate B-1 did the exact job it claimed:
  canonicalized the current objective-gap entry encoding/parsing seam.
- `observed`: the remaining weaknesses are later-phase concerns:
  - typed deficit algebra
  - evidence algebra unification
  - object/state compression
  - heuristic/policy rationalization
- `inferred`: keeping this slice open would widen it beyond its own candidate.
- `inferred`: stopping here is integrity, not fatigue, because the chosen
  primitive really disappeared and the remaining work is not codec-local.

## 9. Commands Run

### 9.1 Repo / state inspection

```text
git status -sb
git rev-parse --abbrev-ref HEAD
git rev-parse main origin/main
git diff --stat
git diff --numstat
```

### 9.2 Targeted proof surface

```text
python3 -m pytest -q tests/test_objective_gap_entries.py tests/test_challenges.py tests/test_requirements.py tests/test_stop_signals.py tests/test_stop_runtime.py
```

Observed output:

```text
50 passed in 0.19s
```

## 10. What The Proof Surface Proves

- `observed`: codec round-trip for pair and triple entries is proven in
  `tests/test_objective_gap_entries.py:11-29`.
- `observed`: malformed entry rejection is proven in
  `tests/test_objective_gap_entries.py:41-45`.
- `observed`: challenge producer-side wire values are still the same in
  `tests/test_challenges.py:27-36`, `tests/test_challenges.py:96-112`, and
  `tests/test_challenges.py:134-148`.
- `observed`: requirement and truth-claim producer-side wire values are still the
  same in `tests/test_requirements.py:13-27`, `tests/test_requirements.py:53-69`,
  `tests/test_requirements.py:170-216`, and `tests/test_requirements.py:236-247`.
- `observed`: stop-runtime consumer behavior over unchanged wire values is still
  proven in `tests/test_stop_runtime.py:184-296`.

What it does not prove:

- `observed`: there is no dedicated negative stop-runtime test for malformed
  codec entries.
- `inferred`: that is non-blocking for this slice because malformed entries are
  already tolerated as ignorable input in the current consumer seam and the slice
  does not widen control behavior.

## 11. Rejected Alternatives

- `observed`: typed deficit algebra first was rejected because it would widen into
  representation and object-model work before the current codec seam was made
  canonical (`docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md:399-432`).
- `observed`: smaller object split first remained the wrong first move because it
  would not remove the current distributed string encoding/parsing primitive.
- `observed`: minimal evidence algebra first remained broader than the chosen seam
  and would not by itself canonicalize the live transport path.

## 12. Blockers / Non-Blockers / Out Of Scope

### Blockers

- `observed`: none found inside Candidate B-1 after targeted proof.

### Non-blocking later-phase concerns

- `observed`: typed deficit algebra is still open.
- `observed`: evidence algebra unification is still open.
- `observed`: object/state compression is still open.
- `observed`: heuristic / policy rationalization is still open.

### Out of scope for this slice

- `observed`: release/version work remained parked.
- `observed`: runtime/product surfaces remained untouched.
- `observed`: no public truth or realization-model surfaces moved.

## 13. Publish / Reconcile Verdict

- `observed`: publish/reconcile is not part of this pass.
- `observed`: the correct workflow end for the manual branch is local finalize on
  the branch after closure, not PR publication by momentum.

## 14. Final Verdict

- `inferred`: Slice C-B-1 is the smallest honest codec improvement to the current
  objective-gap entry transport seam.
- `inferred`: it is ready to be finalized on the manual branch and then treated as
  closed work for later publication/reconciliation.
