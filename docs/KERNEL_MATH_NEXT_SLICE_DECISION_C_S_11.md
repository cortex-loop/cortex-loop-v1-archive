# Kernel Math Next Slice Decision C-S-11

Date: 2026-03-10

Status note:

- This note records the next implementation-slice decision after
  `docs/KERNEL_MATH_SLICE_C_B_5_AUDIT.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_S_11_AUDIT.md`.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use `docs/KERNEL_MATH_SLICE_C_S_11_AUDIT.md` for live
  post-implementation references.

## 1. Why This Note Exists

After `C-B-5`, the branch returned to a clean slice boundary again. The ledger
still forbids continuing by momentum from consumed decisions and requires one
fresh candidate comparison before more implementation continues
(`docs/KERNEL_MATH_HARDENING_LEDGER.md`).

The current formalism pressure is now sharper:

- evidence / deficit representation is materially stronger after internal typed
  truth-claim entries landed;
- the larger remaining elegance defect is still the broad stop-runtime object,
  not another internal truth-gap parsing seam.

So the next question is:

- which remaining primitive disappearance best improves the stop object without
  reopening runtime/product drift?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The campaign-level rebaseline still says the remaining major areas are:

1. evidence / deficit representation
2. state / object-model structure
3. heuristic / policy rationalization

(`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:268-301`)

After `C-B-5`, the strongest live state/object pressure remains the broad mixed
`StopPathOutcome` surface in `cortex/stop_runtime.py:49-71`. The strongest
nearby evidence-side competitor is now outward compatibility only, not an
internal typed-deficit seam.

That means the next best move should likely come from state/object-model
compression, unless the remaining outward compatibility seam gives a clearly
better mathematical gain with a smaller blast radius.

## 4. Surviving Candidate Set

### Candidate S-11: Internal `StopPathOutcome.required_requirement_ids_source` Transport Removal

**Exact seam**

- reconciliation source selection in `cortex/stop_contract.py:178-194`
- internal storage in `cortex/stop_runtime.py:185-190` and
  `cortex/stop_runtime.py:350-359`
- outward metadata emission in `cortex/stop_runtime.py:416-417`

**Current grounded reality**

- `observed`: `required_requirement_ids_source` is currently stored as an
  internal `StopPathOutcome` field in `cortex/stop_runtime.py:59`.
- `observed`: after `run(...)`, the field is not used for internal controller
  logic; it is only forwarded outward in close-session metadata at
  `cortex/stop_runtime.py:416-417`.
- `observed`: the field does not appear in the outward stop response payload,
  only in metadata.
- `observed`: the source itself is still a real provenance fact, but it is not
  part of irreducible `B_t`, `D_t`, or `M_t`.

**What it would remove**

- internal `StopPathOutcome.required_requirement_ids_source`

**What it leaves untouched**

- outward metadata `required_requirement_ids_source`
- the requirement contract ids themselves
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap relation/state law in `cortex/stop_signals.py:97-177`

**Why it is viable**

- it removes one more stored stop-object provenance field with no controller
  role;
- it directly pressures the broad mixed stop object named in
  `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:344-350`;
- the source can still be derived from raw session-vs-stop requirement-contract
  inputs if the boundary wiring remains bounded.

**What it risks**

- if preserving the outward metadata field requires broad store re-reads or
  parallel transport that merely recreates the same field elsewhere, the slice
  is not worth taking;
- if implementation pressure spreads into broader requirement-contract redesign,
  reject it.

### Candidate B-6: Outward `truth_claims_report["gap_entries"]` Compatibility Removal

**Exact seam**

- outward truth-claim report assembly in `cortex/requirements.py:115-137` and
  `cortex/requirements.py:217-243`
- outward stop response emission in `cortex/stop_runtime.py:465-468`
- live truth-claim response proofs in `tests/test_requirements.py:197-280`

**Current grounded reality**

- `observed`: internal truth-claim deficit state is now typed in
  `cortex/requirements.py:28-33` and consumed typed in
  `cortex/stop_signals.py:272-282`.
- `observed`: the surviving `gap_entries` field on `truth_claims_report` is now
  outward compatibility only.
- `observed`: current adapter consumers read truth-claim `errors` rather than
  `gap_entries` directly in `cortex_ops_cli/gemini_hooks.py:223-225`.

**What it would remove**

- outward `truth_claims_report["gap_entries"]`

**Why it loses**

- it is now mostly a runtime-facing compatibility drift, not an internal kernel
  compression;
- it yields less mathematical gain than shrinking `StopPathOutcome`, because the
  internal truth-claim deficit representation is already typed;
- there is no current authority pressure to spend the next slice on outward
  report shape instead of the broader stop-object structure.

## 5. Selected Slice

Selected winner:

- `Slice C-S-11 — internal StopPathOutcome.required_requirement_ids_source transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.required_requirement_ids_source`

Required invariants:

- outward metadata `required_requirement_ids_source` compatibility preserved
- requirement id set semantics unchanged
- hard verdict law unchanged
- bounded action set unchanged
- no requirement-contract redesign
- no outward stop-response drift

Abort conditions:

- stop if preserving the outward metadata field requires new broad transport
  scaffolding;
- stop if the slice forces store/session lookups to spread through unrelated
  runtime layers;
- stop if the seam grows into outward metadata redesign rather than one internal
  field removal.

## 6. Why This Is The Best Next Move

This is the best next move because the evidence-side truth seam just closed in
`C-B-5`, while the stop object still carries provenance fields outside
irreducible `B_t`, `D_t`, and `M_t`.

So the next honest gain is not more outward compatibility drift. It is one more
bounded stop-object compression slice, provided the metadata provenance can be
preserved by derivation rather than storage.
