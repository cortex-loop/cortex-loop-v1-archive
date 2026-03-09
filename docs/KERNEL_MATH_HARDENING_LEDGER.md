# Kernel Math Hardening Ledger

Date: 2026-03-09

## 1. Purpose

This file is the living audit ledger for Phase C kernel-math hardening.

It exists so later reviewers do not have to reconstruct the campaign from chat
transcripts, memory, or scattered commit history.

This ledger should record the reasoning product of each slice, not raw
chain-of-thought.

That means:

- exact repo/workflow state;
- exact authority surfaces used;
- first-principles framing;
- chosen seam and rejected alternatives;
- primitives expected to disappear;
- commands and tests run;
- strongest proof;
- residual defects versus later-phase concerns;
- final verdict and current remaining inventory.

## 2. Audit Discipline

For important claims in this ledger:

- cite exact file + line references when the claim is about live code or active
  docs;
- label important claims as `observed`, `inferred`, or `uncertain` when that
  distinction matters;
- keep the prose technical and auditable;
- do not dump raw chain-of-thought.

## 3. Active Authority Stack

Current-cycle authority for kernel-math work:

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`

## 4. Current Phase C Status Snapshot

Status:

- `Phase A`: complete and landed.
- `Phase B`: complete as a release gate; publish remains parked behind the known
  version/tag/changelog blocker and broader Phase C completion.
- `Phase C`: open.

Current reading:

- `observed`: Candidate A is completed first-slice work and landed on `main`.
  The live relation seam is now `cortex/stop_signals.py:110-192`, with runtime
  consumption in `cortex/stop_runtime.py:322-355`.
- `observed`: the active plan still requires broader kernel hardening before
  outside-alpha release in `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:151-159`,
  `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:191-194`, and
  `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md:669-684`.
- `inferred`: the current cycle is ready for further implementation slices, but
  only one seam at a time and only after a fresh decision artifact wins.

## 5. Completed Slice Ledger

### Slice C-B-1 — canonical objective-gap entry codec

- `status`: closed on manual branch
- `phase family`: evidence / deficit representation
- `branch`: `codex/kernel-math-method-hardening`
- `mode`: closure complete

`observed before implementation`

- unresolved obligations traveled through string-encoded gap entries in
  `cortex/stop_signals.py:239-323` and `cortex/requirements.py:38-394`;
- repair-target construction reparsed those entries through local
  `partition(":")` and `rpartition(":")` branches in
  `cortex/stop_runtime.py:592-780`;
- the current representation was live and load-bearing, but the distributed
  hand-written encoding/parsing was a real structural weakness.

`first-principles framing`

- the kernel needs a canonical way to carry unresolved obligations that is small,
  auditable, and honest about current structure;
- this slice does not attempt typed deficits or evidence algebra unification;
- it only aims to replace scattered string conventions with one canonical codec
  while preserving the current wire format.

`decision artifact`

- chosen seam: objective-gap entry encoding/parsing over the current string wire
  format
- target files:
  - `cortex/challenges.py`
  - `cortex/requirements.py`
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - `tests/test_stop_runtime.py`
  - targeted new codec tests if needed
- primitive expected to disappear:
  - local hand-written `f"{subject}:{gap_kind}"` / `f"{field}:{subject}:{gap_kind}"`
    conventions at active producer seams
  - local `partition(":")` / `rpartition(":")` repair-target parsing in
    `cortex/stop_runtime.py`
- invariants that must not move:
  - hard verdict law in `cortex/stop_policy.py:16-88`
  - bounded action set in `cortex/stop_policy.py:115-127`
  - current gap-entry wire format at response/metadata boundaries
  - repair-target taxonomy and runtime/public surfaces
- strongest alternative that lost:
  - typed deficit algebra first; it still has too much blast radius because it
    would pull broader representation and object work into the same slice
- what is deliberately not touched:
  - `StopPathOutcome`
  - verdict/control law
  - runtime adapters / bridges
  - public docs / release surfaces

`verification plan`

- prove canonical round-trip for pair and triple gap-entry families
- prove current stop-runtime repair-target coverage still passes on unchanged wire
  entries
- re-run targeted stop-signal, requirement, challenge, and stop-runtime tests
- close only if the old local parsing branches are actually gone
- abort if the codec requires wire-format changes or broader evidence/object work
  to stay honest

`observed after implementation`

- the canonical codec now lives in `cortex/objective_gap_entries.py:6-64`;
- active producer seams now use the codec in:
  - `cortex/challenges.py:110-160`
  - `cortex/requirements.py:38-394`
  - `cortex/stop_signals.py:239-323`
- active repair-target consumers now parse through the codec in
  `cortex/stop_runtime.py:603-780`;
- the active string wire format was preserved, so runtime/public surfaces did not
  change;
- targeted proof surface passed:
  - `python3 -m pytest -q tests/test_objective_gap_entries.py tests/test_challenges.py tests/test_requirements.py tests/test_stop_signals.py tests/test_stop_runtime.py`
  - result: `50 passed in 0.19s`

`inferred`

- this slice removed a real primitive rather than wrapping it: active producer
  seams no longer hand-build objective-gap entry strings, and active
  repair-target seams no longer hand-parse them;
- the remaining weaknesses belong to later evidence/object-model hardening, not
  to closure of this codec slice.

`later-phase concerns`

- typed deficit algebra is still open;
- evidence algebra unification is still open;
- state/object-model compression is still open;
- heuristic/policy rationalization is still open.

### Slice C-A-1 — richer objective-gap relation

- `status`: closed and landed
- `phase family`: Candidate A
- `landing`: landed on canonical `main` after the Candidate A review flow
- `thesis`: replace the old binary changed/not-changed unresolved-gap comparison
  with the smallest richer relation the current canonical signatures can support
  honestly

`observed`

- the old binary seam is gone from live code;
- the live relation is `identical / reduced / expanded / substituted` in
  `cortex/stop_signals.py:110-129`;
- the live classifier is in `cortex/stop_signals.py:132-192`;
- the runtime consumes the new seam in `cortex/stop_runtime.py:322-355`.

`observed`

- Candidate A preserved the hard verdict law in `cortex/stop_policy.py:16-88`
  and the bounded action set in `cortex/stop_policy.py:115-127`.

`observed`

- strongest proof surfaces were:
  - `tests/test_stop_signals.py:157-305`
  - `tests/test_core.py:1115-1290`
  - `tests/test_openai_app_server_bridge.py:1010-1109`

`inferred`

- Candidate A is a real mathematical honesty gain, not just label churn,
  because the old primitive disappeared and the new relation became the live
  control seam.

`later-phase concerns`

- evidence/deficit representation was not addressed;
- state/object-model compression was not addressed;
- heuristic/policy rationalization was not addressed except where Candidate A
  had to preserve boundedness.

## 6. Remaining Hardening Inventory

The remaining kernel-math hardening work is currently grouped into three major
areas.

| Area | Status | Strongest live seams | Why still open | Candidate families still alive |
| --- | --- | --- | --- | --- |
| Evidence / deficit representation | open | `cortex/stop_signals.py:200-284`, `cortex/stop_runtime.py:553-720`, `docs/KERNEL_MATH_NOTE.md:395-412` | unresolved obligations still travel through string-encoded entries and partially split evidence surfaces | deficit algebra first; deficit algebra + richer relation; minimal evidence algebra |
| State / object-model structure | open | `cortex/stop_runtime.py:47-77`, `cortex/stop_policy.py:81-88`, `docs/KERNEL_MATH_NOTE.md:414-446` | terminal/control meaning and outcome transport remain broader and more distributed than ideal | smaller kernel object model; object compression after stronger representation work |
| Heuristic / policy rationalization | open | `cortex/graveyard.py:121-133`, `cortex/retry.py:15-23`, `cortex/retry.py:96-112`, `cortex/executive.py:67-74`, `cortex/stop_signals.py:156-168` | transparent heuristics and local special cases remain real mathematical seams | narrow heuristic cleanup slices; broader abstraction if it removes local branches |

Cross-cutting structural pressures:

- symptom-specific flags, branches, and local handlers may still be patch
  accumulation rather than irreducible kernel law;
- state, evidence, and outcome surfaces may still be broader or more
  distributed than necessary.

## 7. Next Implementation Prompt Gate

Before the next implementation prompt is allowed to turn into code, it should be
able to answer all of these from current code and current authority docs:

- which one of the open hardening areas is being addressed now;
- what exact seam inside that area wins as the best small slice;
- what exact primitive, flag, branch, or object should disappear if that slice
  is real;
- what strongest nearby alternative lost and why;
- what invariants must not move;
- what files are in scope and what files are explicitly out of scope;
- what commands and tests will be required before closure.

If the next prompt cannot answer those concretely, it should stop at candidate
selection rather than implementation.

## 8. Standard Slice Entry Template

Copy this section for each later kernel-math slice.

### Slice ID / title

- `status`:
- `branch`:
- `date`:
- `mode`: implementation candidate selection | implementation | hardening review | closure review

### Repo / workflow state

- current branch:
- tree clean?:
- local `main` vs `origin/main`:
- canonical or intermediate state?:

### Authority surfaces read

- observed:
- missing:

### First-principles framing

- problem being solved:
- irreducible requirements involved:
- implementation choices under pressure:

### Decision artifact

- chosen seam:
- target files:
- primitive expected to disappear:
- invariants that must not move:
- strongest alternative that lost:
- what is deliberately not touched:

### Implementation trace

- exact files changed:
- exact seam changed:
- LOC / diff summary:

### Commands and proof

- commands run:
- strongest outputs:
- tests / invariant results:

### Verdict

- strongest proof:
- residual defects:
- later-phase concerns:
- final verdict:

## 9. What Counts As A Good Ledger Entry

A good entry makes it easy for a later reviewer to answer:

- why this slice existed;
- why this candidate won;
- what primitive it was supposed to remove;
- whether it really removed it;
- what proof supported closure;
- what remained open after it landed.

If the ledger entry cannot answer those questions, the slice was not recorded
well enough.
