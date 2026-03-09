# Kernel Math Next Slice Decision C-S-10

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`.
- Slice C-S-10 has now been implemented on the active manual branch.
- It remains decision provenance, not an implementation, release note, or
  permission to widen the kernel.
- If the selected slice turns out not to remove the named primitive cleanly, it
  should be rejected rather than widened by momentum.

## 1. Why This Note Exists

`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:242-333` now makes the target kernel
state explicit:

- irreducible state should be `X_t = (B_t, D_t, M_t)`;
- terminal/control meaning should be derived from that state where possible;
- later slices should remove live fields outside that core rather than adding a
  parallel theory layer.

That leaves one narrower question:

- what is the best next implementation slice from the current clean branch
  state?

This note exists to answer that question with one exact
primitive-disappearance target.

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: the tree is clean at this decision point.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The new ideal-formalism note puts the strongest deletion pressure on fields that
are not irreducible `B_t`, `D_t`, or `M_t`
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:248-340`).

The live code still has two serious candidate families that fit that pressure:

1. state / object-model compression
2. evidence / deficit representation

Both remain open at campaign level
(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:271-301`).

From the live stop-runtime surface, the broadest non-irreducible transport still
in view is `StopPathOutcome` in `cortex/stop_runtime.py:49-72`.

The current question is not "which area matters in the abstract?" It is:

- which current primitive can disappear next with the clearest gain in
  mathematical compression and the smallest blast radius?

## 4. Surviving Candidate Set

### Candidate S-10: Internal `StopPathOutcome.repair_targets` Transport Removal

**Exact seam**

- eager repair-target assembly and internal storage in
  `cortex/stop_runtime.py:351-385`
- outward metadata/response derivation in
  `cortex/stop_runtime.py:455-457` and `cortex/stop_runtime.py:509-511`
- repair-target derivation helper in `cortex/stop_runtime.py:561-837`
- outward consumers in
  `cortex_ops_cli/gemini_hooks.py:269-296` and
  `cortex_ops_cli/openai_app_server_bridge.py:527-545`

**Current grounded reality**

- `observed`: `_build_repair_targets(...)` already derives repair guidance from
  `stop_stage`, `contract_diagnostic`, `objective_gap_signature`,
  `requirement_audit`, `truth_claims`, and `invariant_report` in
  `cortex/stop_runtime.py:561-837`.
- `observed`: `StopPathOutcome.repair_targets` is then stored as an internal
  field in `cortex/stop_runtime.py:351-385`.
- `observed`: the runtime does not use `outcome.repair_targets` for internal
  boundary enforcement after construction. It is only forwarded outward through
  close-session metadata and stop response payloads in
  `cortex/stop_runtime.py:455-457` and `cortex/stop_runtime.py:509-511`.
- `observed`: live downstream consumers read the outward field only, not the
  internal stored copy, in
  `cortex_ops_cli/gemini_hooks.py:269-296` and
  `cortex_ops_cli/openai_app_server_bridge.py:541-545`.

**What it would remove**

- internal `StopPathOutcome.repair_targets`

**What it leaves untouched**

- outward `repair_targets` response / metadata field
- repair-target taxonomy and wording
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap relation/state law in `cortex/stop_signals.py:99-153`

**Why it is viable**

- it removes a real stored derived surface that is not part of `B_t`, `D_t`, or
  `M_t`;
- it directly shrinks the broad stop-runtime object the formalism note now puts
  under pressure;
- it preserves the user-facing repair help that adapters currently realize.

**What it risks**

- if implemented carelessly, repair-target derivation could be duplicated across
  output paths instead of centralized;
- if widened too far, the slice could drift into repair-target taxonomy redesign
  rather than bounded internal transport removal.

### Candidate B-5: Internal Typed `TruthClaimsEvaluation.report["gap_entries"]`

**Exact seam**

- internal truth-claims report construction in
  `cortex/requirements.py:96-231`
- current outward report serialization surface in
  `cortex/requirements.py:234-245`
- reparsing in `_truth_claims_gap_entries(...)` at
  `cortex/stop_signals.py:274-291`

**Current grounded reality**

- `observed`: `TruthClaimsEvaluation` still exposes only `report`, `gap`,
  `diagnostics`, and `warnings` in `cortex/requirements.py:27-31`.
- `observed`: `evaluate_truth_claims_payload(...)` still builds
  `report["gap_entries"]` as `list[str]` internally in
  `cortex/requirements.py:136-231`.
- `observed`: `_truth_claims_gap_entries(...)` reparses those internal strings
  back into `ObjectiveGapEntry` in `cortex/stop_signals.py:274-291`.
- `observed`: this is the last unresolved typed-gap-entry seam after challenge
  and requirement internal typing, but truth claims currently lack a separate
  internal `details` surface analogous to `RequirementAuditEvaluation.details`.

**What it would remove**

- internal string transport for `TruthClaimsEvaluation.report["gap_entries"]`
- reparsing of those strings in `_truth_claims_gap_entries(...)`

**What it leaves untouched**

- outward `truth_claims_report["gap_entries"]` string encoding
- truth-claim taxonomy
- objective-gap relation/state law
- repair-target taxonomy

**Why it is viable**

- it is a genuine remaining evidence / deficit representation seam;
- it would make `D_t` more explicit on the truth-claims surface.

**What it risks**

- unlike challenge and requirement, truth claims do not yet have a separate
  internal typed detail object, so the slice likely needs a broader object-shape
  argument first;
- it moves through representation redesign pressure faster than the current
  object-model seam does.

## 5. Comparative Elimination

### Candidate B-5

`status`: viable, but not preferred now

Reason:

- it is a real remaining deficit/evidence seam;
- but it likely requires widening `TruthClaimsEvaluation` before it can remove
  the string transport honestly;
- the formalism note now puts more immediate pressure on broad stop-object
  transport than on this remaining typed-evidence seam.

### Candidate S-10

`status`: currently preferred

Reason:

- it removes an internal stored derived surface with no direct enforcement role;
- it moves the live stop object closer to the explicit `B_t` / `D_t` / `M_t`
  target;
- it is smaller than B-5 because the derivation function already exists and the
  outward contract can stay unchanged.

## 6. Selected Slice

Selected winner:

- `Slice C-S-10 — internal StopPathOutcome.repair_targets transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.repair_targets`

Expected proof shape:

- `StopPathOutcome` no longer stores `repair_targets`;
- close-session metadata still emits outward `repair_targets`;
- stop response payload still emits outward `repair_targets`;
- Gemini and OpenAI assisted consumers still receive the same repair-target
  guidance shape;
- no change to repair-target taxonomy, wording, or bounded stop behavior.

Required invariants:

- hard verdict law unchanged;
- bounded action set unchanged;
- outward `repair_targets` compatibility preserved;
- no heuristic retuning;
- no evidence algebra redesign.

Abort conditions:

- stop if the slice requires outward `repair_targets` removal or format drift;
- stop if it requires changing repair-target taxonomy or semantics;
- stop if it forces a broader `StopPathOutcome` redesign beyond this one
  primitive.

## 7. Why This Is The Best Next Move

This is the strongest next move because it satisfies the formalism note's
standard directly:

- it deletes a field outside irreducible `B_t`, `D_t`, and `M_t`;
- it preserves the live user-facing repair-help surface;
- it continues the already-proven internal-transport simplification line;
- it avoids turning the next slice into premature truth-claims object redesign.

The evidence / deficit family remains the next strongest alternative after this.
If `C-S-10` closes cleanly, the truth-claims typed-gap-entry seam should be
re-evaluated again from the slimmer stop-object state.
