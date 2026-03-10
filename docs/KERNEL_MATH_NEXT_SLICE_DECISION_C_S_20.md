# Kernel Math Next Slice Decision C-S-20

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_18.md`.
- It is now the live next implementation artifact from the clean `C-F-18`
  boundary.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-18`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from another evidence-family cleanup or a
heuristic tweak (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_18.md:168-220`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-18`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove broad mixed
outcome transport and overlapping projections where possible
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the inferred stop-attempt scalar and the richer
challenge evidence transport in `cortex/stop_runtime.py:49-64` and their later
outward projections in `cortex/stop_runtime.py:436-443`,
`cortex/stop_runtime.py:504-511`, and `cortex/stop_runtime.py:683-707`.

## 4. Surviving Candidate Set

### Candidate S-20: Internal `StopPathOutcome.loop_similarity` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-64`
- stop-attempt signature and loop-similarity computation in
  `cortex/stop_runtime.py:242-254`
- warning behavior in `cortex/stop_runtime.py:331-339`
- outward metadata/response consumers in `cortex/stop_runtime.py:436-438` and
  `cortex/stop_runtime.py:504-506`
- current boundary call site in `cortex/core.py:380-443`

**Current grounded reality**

- `observed`: `loop_similarity` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:60`.
- `observed`: the runtime computes `loop_similarity` from the previous
  `stop_attempt_signature` and the current `stop_attempt_signature` in
  `cortex/stop_runtime.py:249-254`.
- `observed`: after warnings are decided inside `run(...)`, the stored scalar is
  consumed only to derive:
  - outward `loop_similarity`,
  - outward `loop_detected`
  (`cortex/stop_runtime.py:436-438`,
  `cortex/stop_runtime.py:504-506`).
- `observed`: the current kernel note already treats
  `stop_attempt_signature`, `objective_gap_signature`, and unchanged-attempt
  count as the canonical memory-bearing primitives, while classifying
  `loop_similarity` as an inferred quantity
  (`docs/KERNEL_MATH_NOTE.md:232-243`, `docs/KERNEL_MATH_NOTE.md:335-337`).
- `observed`: `core.on_stop(...)` already loads prior session metadata before
  calling the close-session and response boundary helpers in
  `cortex/core.py:380-443`, so the prior `stop_attempt_signature` is already
  available at the boundary.

**What it would remove**

- internal `StopPathOutcome.loop_similarity`

**What it leaves untouched**

- outward `loop_similarity`
- outward `loop_detected`
- loop threshold `0.85`
- loop-warning behavior
- canonical `stop_attempt_signature`
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap taxonomy and unchanged-gap semantics

**Why it is viable**

- it removes one more inferred scalar transport that is already downstream of
  the canonical memory-bearing signature rather than an irreducible part of
  `B_t`, `D_t`, or `M_t`;
- it pressures the kernel toward explicit memory/state primitives instead of
  keeping both a canonical signature and a stored derived similarity;
- it stays inside Cortex's product mission because the humane outward loop
  signal remains available, but the internal stop object gets smaller.

**What it risks**

- if implementation cannot preserve outward `loop_similarity` and
  `loop_detected` from already-available boundary inputs, reject it;
- if loop warning behavior would need to move or weaken, reject it;
- if deriving the outward fields requires adding parallel stored loop state,
  reject it.

### Candidate S-21: Internal `StopPathOutcome.challenge_diagnostics` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-64`
- challenge diagnostic construction in `cortex/stop_runtime.py:127-176`
- outward metadata/response consumers in `cortex/stop_runtime.py:393` and
  `cortex/stop_runtime.py:475`
- repair-target consumers in `cortex/stop_runtime.py:683-707`
- assisted prompt composition in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`

**Current grounded reality**

- `observed`: `challenge_diagnostics` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:53`.
- `observed`: when `challenge_report` is `None` because challenge coverage is
  missing or invalid, these diagnostics are the only rich challenge evidence
  later carried to outward response and metadata
  (`cortex/stop_runtime.py:160-176`,
  `cortex/stop_runtime.py:393`,
  `cortex/stop_runtime.py:475`).
- `observed`: repair targets still use `challenge_diagnostics` for
  human-readable gap descriptions in `cortex/stop_runtime.py:683-707`.
- `observed`: assisted OpenAI prompt composition still consumes outward
  `challenge_diagnostics` text directly in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`.
- `observed`: the objective-gap signature preserves typed challenge entries, but
  not the richer explanatory diagnostic structure used by humane correction
  surfaces.

**What it would remove**

- internal `StopPathOutcome.challenge_diagnostics`

**Why it loses**

- unlike `loop_similarity`, this field is not just an inferred scalar already
  downstream of a canonical primitive;
- removing it now would either erase humane explanatory detail or recreate that
  prose from scratch, which would widen logic and risk drift;
- Cortex's product mission still needs this richer challenge evidence surface
  for humane repair prompts and auditable outward diagnostics.

## 5. Selected Slice

Selected winner:

- `Slice C-S-20 — internal StopPathOutcome.loop_similarity transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.loop_similarity`

Required invariants:

- outward `loop_similarity` compatibility preserved
- outward `loop_detected` compatibility preserved
- loop threshold `0.85` unchanged
- loop-warning behavior unchanged
- canonical `stop_attempt_signature` preserved
- hard verdict law unchanged
- bounded action set unchanged
- objective-gap taxonomy unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving outward `loop_similarity` requires keeping the internal
  scalar in parallel;
- stop if derivation requires widening the canonical stop-attempt signature into
  a new transport object;
- stop if warning behavior or bounded identical-gap control semantics would
  change.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one more stored stop-object fact
that the repo already classifies as inferred rather than canonical.

`loop_similarity` still matters while warning text is assembled inside
`run(...)`, but after that it is just a transport scalar derived from canonical
stop-attempt memory. Removing that transport would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `M_t` by keeping the signature as
  the memory primitive and dropping the redundant derived scalar;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward loop guidance while shrinking redundant internal state.

The nearby `challenge_diagnostics` candidate loses because it still carries
distinct rich explanatory evidence needed by the product's outward correction
and audit surfaces; removing it now would shrink explanation quality rather
than improve the mathematical object.
