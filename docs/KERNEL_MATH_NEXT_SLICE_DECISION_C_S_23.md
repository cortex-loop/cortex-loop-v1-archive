# Kernel Math Next Slice Decision C-S-23

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_31.md`.
- It is now consumed decision provenance after Slice `C-S-23`.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-31`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from another evidence micro-slice or
heuristic tune (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_31.md:176-247`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-31`.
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
exact remaining pressure is now the stop warning transport in
`cortex/stop_runtime.py:105-175`, `cortex/stop_runtime.py:330-340`, and
`cortex/core.py:439-447`.

## 4. Surviving Candidate Set

### Candidate S-23: Remove `StopPathOutcome.warnings` Transport

**Exact seam**

- warning accumulation in `cortex/stop_runtime.py:105-175` and
  `cortex/stop_runtime.py:330-340`
- internal stop object in `cortex/stop_runtime.py:49-61`
- stop response return in `cortex/core.py:439-447`
- assisted consumer usage in `cortex_ops_cli/openai_app_server_bridge.py:490-495`

**Current grounded reality**

- `observed`: `run(...)` accumulates warnings from `stop_contract.warnings`,
  challenge validation, requirement/truth warnings, invariant failure, and
  loop/objective-gap messaging in `cortex/stop_runtime.py:105-175` and
  `cortex/stop_runtime.py:330-340`.
- `observed`: `StopPathOutcome` still stores that accumulated warnings list in
  `cortex/stop_runtime.py:49-61` and `cortex/stop_runtime.py:339-342`.
- `observed`: `core.on_stop(...)` currently returns warnings only by reading
  `stop_outcome.warnings` in `cortex/core.py:439-447`.
- `observed`: the warning sources already remain available at response time:
  `stop_contract`, `challenge_report`, `requirement_audit`, `truth_claims`,
  `invariant_report`, `objective_gap_state`, and prior stop-attempt signature.
- `inferred`: this makes `warnings` a pure outward messaging transport, not an
  irreducible part of `B_t`, `D_t`, or `M_t`.

**What it would remove**

- internal `StopPathOutcome.warnings` transport

**What it leaves untouched**

- outward `warnings` compatibility
- strict message-fallback warning wording
- no challenge-coverage warning wording
- requirement and truth warning wording
- loop/objective-gap warning wording
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it removes one stored outward consequence from the stop object rather than a
  primary state carrier;
- the necessary warning sources are already available at response time, so the
  slice can derive warnings at the boundary instead of transporting them
  through `StopPathOutcome`;
- it improves whole-kernel elegance by tightening the stop object without
  weakening humane outward explanation.

**What it risks**

- if preserving the current warning wording requires storing new parallel
  warning-source scaffolding on `StopPathOutcome`, reject it;
- if any warning class cannot be reproduced from current stop-contract,
  challenge, requirement, truth, invariant, and loop/objective-gap inputs,
  reject it;
- if the slice changes outward warning ordering or drops current warning text
  without a stronger product reason, reject it.

### Candidate S-24: Remove The No-Report `challenge_diagnostics` Fallback Transport

**Exact seam**

- no-report challenge fallback in `cortex/stop_runtime.py:127-175`
- effective diagnostic derivation in `cortex/stop_runtime.py:630-636`
- repair-target gap-description usage in `cortex/stop_runtime.py:732-824`
- outward assisted consumer usage in
  `cortex_ops_cli/openai_app_server_bridge.py:487-495`

**Current grounded reality**

- `observed`: after `C-S-22`, `challenge_diagnostics` now survives only on the
  no-report path in `cortex/stop_runtime.py:127-175`.
- `observed`: those diagnostics still carry humane explanatory text and payload
  detail, including invalid payload type in
  `cortex/challenges.py:151-159` and no-report gap descriptions in
  `cortex/challenges.py:139-147`.
- `observed`: repair targets still consume that no-report diagnostic wording
  through `_first_gap_description(challenge_diagnostics)` in
  `cortex/stop_runtime.py:744-824`.
- `inferred`: this field is no longer a simple duplicated projection. It is
  the bounded humane fallback evidence surface for cases where no
  `challenge_report` exists.

**What it would remove**

- internal no-report `StopPathOutcome.challenge_diagnostics` transport

**Why it loses**

- unlike `warnings`, this path still carries real humane explanatory evidence,
  not only a stored outward consequence;
- removing it cleanly would likely require broader fallback redesign or extra
  raw coverage/context threading to preserve current invalid-shape and missing
  coverage detail;
- that makes it less bounded and less clearly part of shrinking the kernel's
  stop-time object than removing `warnings`.

## 5. Selected Slice

Selected winner:

- `Slice C-S-23 — remove StopPathOutcome.warnings transport`

Exact primitive expected to disappear:

- internal `StopPathOutcome.warnings` transport

Required invariants:

- outward `warnings` compatibility preserved
- warning wording and ordering preserved unless exact evidence justifies a
  change
- strict message-fallback warning preserved
- no challenge-coverage warning preserved
- requirement and truth warning preserved
- loop/objective-gap warning preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving warnings requires adding new parallel warning-source
  scaffolding to `StopPathOutcome`;
- stop if any current warning class cannot be reproduced from existing
  stop-contract, challenge, requirement, truth, invariant, and loop/objective
  inputs;
- stop if the slice weakens current humane outward explanation.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a real outward-consequence
transport from the still-broad stop-time object without attacking humane
evidence surfaces or forcing a broader redesign.

The key fact is that `warnings` currently survive only to leave `run(...)` and
be returned by `core.on_stop(...)`. They are built from existing stop-contract,
challenge, requirement, truth, invariant, and loop/objective-gap facts, but
they are not themselves irreducible kernel state.

Removing that transport would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `B_t`, `D_t`, and `M_t` by
  shrinking the stop-time object itself;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward warnings while reducing internal overlap.

The nearby no-report `challenge_diagnostics` candidate loses because it still
owns bounded humane evidence and payload-shape detail rather than a mere
duplicated state/object projection.
