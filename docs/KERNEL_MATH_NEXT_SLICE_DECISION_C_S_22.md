# Kernel Math Next Slice Decision C-S-22

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_27.md`.
- It is now the live next implementation artifact from the clean `C-F-27`
  boundary.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-27`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from another evidence micro-slice or
heuristic tune (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_27.md:179-247`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-27`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove broad mixed
outcome transport and overlapping projections that are not actually part of
`B_t`, `D_t`, or `M_t`
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-351`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the challenge diagnostic duplication in
`cortex/stop_runtime.py:125-173`, `cortex/stop_runtime.py:389-446`,
`cortex/stop_runtime.py:490-520`, and `cortex/challenges.py:26-50`.

## 4. Surviving Candidate Set

### Candidate S-22: Remove Parallel `challenge_report.diagnostics` Transport On `StopPathOutcome.challenge_diagnostics`

**Exact seam**

- internal stop object in `cortex/stop_runtime.py:49-61`
- challenge report construction in `cortex/challenges.py:26-50`
- stop-path challenge assignment in `cortex/stop_runtime.py:143-157`
- outward stop metadata/response transport in
  `cortex/stop_runtime.py:389-446` and `cortex/stop_runtime.py:490-520`
- repair-target and assisted-consumer usage in
  `cortex/stop_runtime.py:689-699` and
  `cortex_ops_cli/openai_app_server_bridge.py:487-495`

**Current grounded reality**

- `observed`: when `challenge_coverage` is a mapping, `run(...)` builds a
  `ChallengeReport` and then also stores
  `challenge_diagnostics = list(challenge_report.diagnostics)` in
  `cortex/stop_runtime.py:143-157`.
- `observed`: `ChallengeReport` already owns `diagnostics` internally in
  `cortex/challenges.py:27-50`.
- `observed`: outward stop metadata and response payloads currently emit both
  `challenge_report` and `challenge_diagnostics` in
  `cortex/stop_runtime.py:389-446` and `cortex/stop_runtime.py:490-520`.
- `observed`: challenge repair targets and assisted correction prompts still
  consume `challenge_diagnostics` as humane explanatory evidence in
  `cortex/stop_runtime.py:743-810` and
  `cortex_ops_cli/openai_app_server_bridge.py:487-495`.
- `observed`: when `challenge_report is None`, `challenge_diagnostics` still
  carries the missing/invalid-shape no-report case in
  `cortex/stop_runtime.py:158-173` and
  `cortex/challenges.py:139-160`.
- `inferred`: the report-present path is now a parallel transport of the same
  challenge diagnostics through two internal carriers, while the no-report path
  is the only remaining reason the field still exists at all.

**What it would remove**

- parallel storage of `challenge_report.diagnostics` on
  `StopPathOutcome.challenge_diagnostics` when `challenge_report` is present

**What it leaves untouched**

- outward `challenge_diagnostics` compatibility
- outward `challenge_report.diagnostics` compatibility
- no-report missing / invalid-shape challenge diagnostics
- challenge repair-target taxonomy and humane explanatory text
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes an overlapping projection from the stop-time object rather than a
  primary state carrier;
- it keeps the humane outward challenge explanation surface intact by deriving
  effective challenge diagnostics from `challenge_report` when present;
- it keeps the no-report path bounded, because the stored fallback diagnostics
  would still exist only where no `challenge_report` exists.

**What it risks**

- if preserving no-report diagnostics requires broader config threading or
  challenge-object redesign, reject it;
- if any live consumer depends on `challenge_diagnostics` being populated even
  when `challenge_report.diagnostics` already exists internally, reject it;
- if the slice weakens current challenge repair wording or no-report taxonomy,
  reject it.

### Candidate S-23: Remove `StopPathOutcome.warnings` Transport

**Exact seam**

- warning accumulation in `cortex/stop_runtime.py:105-173` and
  `cortex/stop_runtime.py:328-336`
- stop response return in `cortex/core.py:439-452`
- assisted consumer usage in `cortex_ops_cli/openai_app_server_bridge.py:493-495`

**Current grounded reality**

- `observed`: `warnings` aggregate stop-contract warnings, challenge warnings,
  requirement/truth warnings, and loop/objective-gap messaging in
  `cortex/stop_runtime.py:105-173` and `cortex/stop_runtime.py:328-336`.
- `observed`: `core.on_stop(...)` returns those warnings directly from
  `stop_outcome.warnings` in `cortex/core.py:439-452`.
- `observed`: assisted consumers still use warnings as secondary explanatory
  text in `cortex_ops_cli/openai_app_server_bridge.py:493-495`.
- `inferred`: this is a mixed outward product-messaging surface, not an
  overlapping state projection.

**What it would remove**

- internal `StopPathOutcome.warnings` transport

**Why it loses**

- unlike parallel challenge diagnostics, warnings are not duplicated inside a
  second canonical object already carried by the stop path;
- removing them cleanly would require broader warning-source transport or
  message recomputation, which is less bounded and less clearly part of
  shrinking the kernel's stop-time object;
- that makes it weaker against the current whole-kernel elegance and mission
  test.

## 5. Selected Slice

Selected winner:

- `Slice C-S-22 — remove parallel challenge_report diagnostics transport`

Exact primitive expected to disappear:

- parallel storage of `challenge_report.diagnostics` on
  `StopPathOutcome.challenge_diagnostics` when `challenge_report` is present

Required invariants:

- outward `challenge_diagnostics` compatibility preserved
- outward `challenge_report.diagnostics` compatibility preserved
- no-report challenge diagnostics preserved
- challenge repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving no-report challenge diagnostics requires broader config
  threading or challenge-object redesign;
- stop if any live consumer depends on current duplicated `challenge_diagnostics`
  population rather than effective derivation from `challenge_report`;
- stop if the slice weakens current humane challenge explanation or no-report
  taxonomy.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a real overlapping projection
from the still-broad stop-time object without attacking humane outward evidence
or forcing a broader redesign.

The key fact is that `challenge_report` already owns `diagnostics`, yet the
stop path still stores the same diagnostics a second time on
`StopPathOutcome.challenge_diagnostics` whenever a report exists. That makes
the report-present path a true structural duplication, not an irreducible piece
of `B_t`, `D_t`, or `M_t`.

Removing that parallel transport would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `B_t`, `D_t`, and `M_t` by
  shrinking the stop-time object itself;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward challenge diagnostics and repair guidance while reducing
  internal overlap.

The nearby warnings candidate loses because it is a broader outward messaging
transport question, not the strongest remaining overlapping state/object
projection.
