# Kernel Math Next Slice Decision

Date: 2026-03-10

Status note:

- This note is the current campaign-level next-slice decision artifact.
- It exists because the branch is back at a clean slice boundary after the
  recent Phase C work, and the next move must be re-won in writing rather than
  taken by implementation momentum.
- It is not a code change, not a release note, and not permission to start a
  broader redesign.

## 1. Why This Note Exists

`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md` concluded that the current branch work
is coherent and valuable, but that the campaign is no longer in the “obvious
next micro-slice” phase. The branch now needs a fresh candidate comparison from
the whole-kernel view before any further implementation starts
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:320`).

This note exists to answer one narrower question:

- what is the best next implementation slice from the current clean branch
  state?

The answer must be strong enough to support the next implementation prompt and
bounded enough to avoid another round of “next available cleanup.”

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: the tree is clean at this decision point.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-83`).
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation are explicitly outside this pass.

## 3. Current Campaign Reality

The whole-branch rebaseline still leaves three major open areas:

1. evidence / deficit representation
2. state / object-model structure
3. heuristic / policy rationalization

That inventory still stands after the recent branch work
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:264-297`).

The branch has already removed several redundant internal transport primitives
without disturbing outward compatibility:

- `proceed`
- `enforcement_pass`
- `loop_detected`
- `terminate_session`

Those removals make the remaining stop-runtime object breadth easier to inspect
honestly. The strongest current object-model question is now:

- which remaining internal control-summary fields are still real, and which are
  only stored compatibility projections?

## 4. Surviving Candidate Set

### Candidate S-6: Internal `feedback_mode` Transport Removal

**Exact seam**

- internal storage in `StopVerdict` and `StopPathOutcome`
  (`cortex/stop_policy.py:6-10`, `cortex/stop_runtime.py:48-66`)
- outward metadata/response transport
  (`cortex/stop_runtime.py:448`, `cortex/stop_runtime.py:497`)
- stop-runtime compatibility consumers
  (`cortex/hooks/_shared.py:163`, `cortex_ops_cli/gemini_hooks.py:184`,
  `cortex_ops_cli/openai_app_server_bridge.py:580`)

**Current grounded reality**

- `observed`: `feedback_mode` is still stored internally in both `StopVerdict`
  and `StopPathOutcome`.
- `observed`: the runtime does not use `outcome.feedback_mode` for internal
  enforcement. It only forwards it outward in metadata/response payloads
  (`cortex/stop_runtime.py:448`, `cortex/stop_runtime.py:497`).
- `observed`: downstream hook/bridge consumers only need the outward field, not
  the internal stored copy.
- `observed`: in the live runtime path, `feedback_mode` is determined by the
  stronger control/status surface:
  - `session_status == "stuck"` implies `feedback_mode == "stuck"`
  - `stop_stage == "reorient"` implies `feedback_mode == "reconsider_approach"`
  - current runtime-generated `stop_stage == "halt"` also implies terminal
    identical-gap control and therefore `feedback_mode == "reconsider_approach"`
  - otherwise it is `normal`

**What it would remove**

- at minimum: internal `StopPathOutcome.feedback_mode`
- likely later, if the first slice proves out: internal `StopVerdict.feedback_mode`

**What it leaves untouched**

- hard verdict law in `cortex/stop_policy.py`
- stop-stage law in `cortex/stop_policy.py:27-51`
- outward `feedback_mode` compatibility field
- stuck detection semantics in hooks/bridges

**Why it is viable**

- it removes a real internal transport primitive at equal outward behavior;
- it continues the now-proven pattern of “derived outward compatibility, slimmer
  internal stop object.”

**What it risks**

- if widened too far, it could become a stop-policy contract rewrite instead of
  a bounded transport reduction;
- if it removes `StopVerdict.feedback_mode` too early, it may outrun what the
  current pure policy seam can honestly express without additional argument.

### Candidate B-3: Typed Gap Entries On Evidence Reports

**Exact seam**

- `ChallengeReport.gap_entries` producers in `cortex/challenges.py`
- `RequirementAuditEvaluation.details["gap_entries"]` in `cortex/requirements.py`
- `TruthClaimsEvaluation.report["gap_entries"]` in `cortex/requirements.py`
- internal consumers in `cortex/stop_signals.py`

**Current grounded reality**

- `observed`: objective-gap signature transport is now typed internally
  (`cortex/objective_gap_entries.py:20-49`,
  `cortex/stop_signals.py:56-85`,
  `cortex/stop_runtime.py:69`).
- `observed`: evidence reports still feed that seam through string `gap_entries`
  that are reparsed into `ObjectiveGapEntry` during signature construction
  (`cortex/stop_signals.py:225-284`).

**What it would remove**

- string `gap_entries` as the internal report-to-signature representation

**What it leaves untouched**

- outward report serialization could stay string-based if needed
- stop relation/control law
- repair-target taxonomy

**Why it is viable**

- it is the next natural evidence/representation seam after `C-B-2`.

**Why it does not win now**

- it touches multiple evidence report objects at once;
- it is broader than the strongest remaining object-model redundancy;
- it is closer to evidence-algebra redesign than to one bounded primitive
  removal.

### Candidate H-5: Heuristic / Policy Rationalization Next

**Exact seam**

- graveyard weights (`cortex/graveyard.py:121-133`)
- retry reason limits (`cortex/retry.py:15-21`)
- loop threshold (`cortex/stop_runtime.py:265`)

**Current grounded reality**

- `observed`: these are still real heuristic seams.
- `observed`: unlike earlier honesty slices, they are no longer obviously
  literal math dishonesty. They are now design choices that need a stronger
  justification for change.

**Why it is viable**

- this remains a major open area.

**Why it does not win now**

- none of these heuristics currently presents as the most obvious next
  primitive removal;
- changing them now would be closer to policy redesign than to the smallest
  honest next move.

## 5. Comparative Elimination

### Candidate B-3

`status`: still viable, but not preferred now

Reason:

- It is a genuine open seam.
- But it is broader than the strongest currently available object-model win.
- It should not come first unless state/object compression no longer offers a
  bounded primitive reduction.

### Candidate H-5

`status`: not preferred now

Reason:

- It remains an open mathematical area.
- But at current branch state it does not offer the clearest next
  primitive-disappearance win.

### Candidate S-6

`status`: currently preferred

Reason:

- It continues the now-proven internal transport simplification line in the stop
  object model.
- It is smaller than B-3 and more concrete than H-5.
- It removes a real stored compatibility projection without widening into
  broader redesign.

## 6. Chosen Next Target

The chosen next target is:

- **bounded state/object-model compression via internal
  `StopPathOutcome.feedback_mode` removal**

Important boundary:

- this choice does **not** automatically authorize removal of
  `StopVerdict.feedback_mode` in the same slice.
- The first implementation should prove the bounded runtime/object transport
  seam only.

That makes the chosen slice smaller than a stop-policy contract rewrite and
stronger than another micro-cleanup with no clear primitive reduction.

## 7. Why This Is The Best Small Solution

This target wins because it meets the campaign’s current bar:

- it is **more structurally honest at equal complexity**:
  `feedback_mode` is still a real outward compatibility field, but no longer
  obviously needs to be stored inside the runtime outcome object;
- it is **smaller than the nearby alternatives**:
  it does not widen into report object redesign or heuristic policy change;
- it is **part of one coherent product simplification**:
  the stop-runtime object has already shed several redundant internal transport
  fields, and this slice continues that same internal-honesty line;
- it is **auditable**:
  the primitive to disappear is concrete and the surviving outward field is
  explicit.

## 8. Exact Next-Slice Decision Artifact

### Thesis

Remove internal `StopPathOutcome.feedback_mode` transport and derive outward
`feedback_mode` from stronger surviving stop primitives, while preserving the
current outward compatibility field and all stop-boundary behavior.

### Exact seam

- primary: `cortex/stop_runtime.py`
- secondary proof seams:
  - `tests/test_stop_runtime.py`
  - `tests/test_core.py`
  - narrow hook/bridge compatibility tests only if needed

### Current grounded reality

- `observed`: `StopPathOutcome.feedback_mode` is stored internally but only
  forwarded outward.
- `observed`: live runtime enforcement already depends on `session_status`,
  `recommend_revert`, `stop_stage`, `objective_gap_state`, and
  `objective_gap_signature`, not on `feedback_mode`.
- `observed`: outward stuck detection still depends on the compatibility field
  today, so that outward field must remain.

### Observed vs inferred vs uncertain

- `observed`: internal `StopPathOutcome.feedback_mode` is redundant in the live
  runtime path.
- `inferred`: outward `feedback_mode` can be derived in stop-runtime response
  construction from `session_status` and `stop_stage` without weakening live
  behavior.
- `uncertain`: whether `StopVerdict.feedback_mode` should also disappear in the
  same slice. This note says **no** for now; keep that for a later decision if
  the bounded runtime transport slice succeeds cleanly.

### Primitive that must disappear

- `StopPathOutcome.feedback_mode`
- direct internal transport of `verdict.feedback_mode -> outcome.feedback_mode`

### Invariants that must not move

- hard verdict law in `cortex/stop_policy.py`
- bounded action set and `stop_stage`
- outward `feedback_mode` field in stop metadata/response
- stuck detection behavior in shared/hooks/bridges
- no runtime doc or release-surface change

### Strongest nearby alternative that lost

- `Candidate B-3` lost because it is broader and touches multiple evidence
  report objects before the current strongest object-model redundancy is removed.

### What is deliberately not touched

- `StopVerdict.feedback_mode`
- challenge/requirement/truth/invariant report structures
- graveyard/retry/loop heuristics
- runtime adapters / profiles / release surfaces

### Verification plan

- prove `StopPathOutcome` no longer stores `feedback_mode`
- prove outward metadata/response still emit the same `feedback_mode` values
  for:
  - normal failed repair case
  - reorient case
  - stuck case
  - current halt case
- prove hook/bridge stuck handling still works without code changes outside the
  bounded seam, unless a compatibility test needs a narrow update

### Abort conditions

- abort if the slice forces a stop-policy contract rewrite
- abort if outward `feedback_mode` cannot be derived honestly for the current
  live runtime path
- abort if the slice widens into hook/bridge redesign rather than bounded
  compatibility preservation

### Definition of done

- internal `StopPathOutcome.feedback_mode` is gone
- outward `feedback_mode` remains unchanged for current live cases
- no hard truth/control behavior moved
- proof shows real primitive disappearance rather than a parallel alias

## 9. Next Prompt Guidance

The next implementation prompt should be:

- **Phase C, state/object-model slice implementation**
- one seam only
- governed by this note plus the active plan/method/ledger stack
- no publish/reconcile
- no broader evidence or heuristic work

If implementation evidence shows that outward `feedback_mode` is not honestly
derivable in this bounded seam, the slice should stop and reopen candidate
selection instead of widening itself.
