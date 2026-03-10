# Kernel Math Next Slice Decision C-S-19

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_15.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_S_19_AUDIT.md`.
- The audit also records the bounded latency-test and workflow hardening that
  was needed to close the slice without treating host-noise spikes as kernel
  regressions.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-15`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from another evidence-family cleanup or a
heuristic tweak (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_15.md:157-197`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-15`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove broad mixed
outcome transport and overlapping projections that are not really part of
`B_t`, `D_t`, or `M_t`
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).

Inside the surviving `state / object-model structure` family, the strongest
exact remaining pressure is now the challenge-side stop transport in
`cortex/stop_runtime.py:49-64` and its later compatibility projections in
`cortex/stop_runtime.py:385-508`.

## 4. Surviving Candidate Set

### Candidate S-19: Internal `StopPathOutcome.missing_challenge_coverage` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-64`
- challenge coverage evaluation and gate boolean assembly in
  `cortex/stop_runtime.py:128-176`
- challenge deficit construction in `cortex/stop_runtime.py:256-266` and
  `cortex/stop_signals.py:58-83`
- missing-coverage canonical diagnostic in `cortex/challenges.py:139-148`
- outward metadata/response and executive-memory consumers in
  `cortex/stop_runtime.py:385-390`,
  `cortex/stop_runtime.py:463-466`,
  `cortex/core.py:392-400`, and
  `cortex_ops_cli/gemini_hooks.py:188-216`

**Current grounded reality**

- `observed`: `missing_challenge_coverage` is still stored on
  `StopPathOutcome` in `cortex/stop_runtime.py:54`.
- `observed`: during `run(...)`, the boolean is a real input to the bounded
  verdict law before the objective-gap signature is fully assembled
  (`cortex/stop_runtime.py:268-331`).
- `observed`: after `run(...)`, the stored field is consumed only to derive:
  - outward `challenge_coverage_missing`,
  - close-session metadata `challenge_coverage_missing`,
  - executive-memory `challenge_coverage_missing`
  (`cortex/stop_runtime.py:389-390`,
  `cortex/stop_runtime.py:465-466`,
  `cortex/core.py:392-400`).
- `observed`: the same fact is already encoded in the current challenge deficit
  state. Missing challenge coverage emits diagnostic gap entry
  `__all__:missing` in `cortex/challenges.py:139-148`, and
  `_challenge_gap_entries(...)` carries that into `objective_gap_signature`
  through diagnostic parsing in `cortex/stop_signals.py:221-231`.

**What it would remove**

- internal `StopPathOutcome.missing_challenge_coverage`

**What it leaves untouched**

- outward `challenge_coverage_missing`
- outward `challenge_diagnostics`
- challenge-gap taxonomy
- challenge repair-target taxonomy
- assisted retry/control semantics that still read outward
  `challenge_coverage_missing`
  (`cortex_ops_cli/gemini_hooks.py:188-216`)
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- after `run(...)`, the boolean is redundant with the already-carried challenge
  deficit state rather than an irreducible part of `B_t`, `D_t`, or `M_t`;
- derivation can remain exact because the live challenge gap taxonomy already
  distinguishes missing coverage (`__all__:missing`) from invalid shape
  (`__all__:invalid_shape`) in `cortex/challenges.py:139-155` and
  `cortex/stop_signals.py:221-231`;
- it makes the kernel more elegant as a whole by collapsing one parallel gate
  fact into the explicit deficit object instead of keeping both.

**What it risks**

- if implementation cannot preserve the distinction between missing coverage and
  invalid challenge shape from the surviving objective-gap state, reject it;
- if executive-memory or outward response compatibility requires keeping the
  boolean in parallel, reject it;
- if the slice weakens current assisted retry/control behavior around missing
  challenge coverage, reject it.

### Candidate S-20: Internal `StopPathOutcome.challenge_diagnostics` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-64`
- challenge diagnostic construction in `cortex/stop_runtime.py:128-176`
- outward metadata/response and repair-target consumers in
  `cortex/stop_runtime.py:389`,
  `cortex/stop_runtime.py:465`,
  `cortex/stop_runtime.py:596-710`
- assisted prompt composition in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`

**Current grounded reality**

- `observed`: `challenge_diagnostics` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:53`.
- `observed`: when `challenge_report` is `None` because challenge coverage is
  missing or invalid, these diagnostics are the only rich challenge evidence
  payload later carried to outward response and metadata
  (`cortex/stop_runtime.py:146-176`, `cortex/stop_runtime.py:389`,
  `cortex/stop_runtime.py:465`).
- `observed`: repair targets still use `challenge_diagnostics` for
  human-readable gap descriptions in `cortex/stop_runtime.py:653-710`.
- `observed`: assisted OpenAI prompt composition still consumes outward
  `challenge_diagnostics` text directly in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`, and the prompt proof is
  locked in `tests/test_openai_app_server_bridge.py:738-761`.
- `observed`: the objective-gap signature only preserves typed gap entries, not
  the richer `evidence_found`, `evidence_expected`, `gap_characterization`, or
  `distance_signal` diagnostic structure.

**What it would remove**

- internal `StopPathOutcome.challenge_diagnostics`

**Why it loses**

- unlike `missing_challenge_coverage`, this field is not yet redundant with the
  current deficit state;
- deriving it from surviving fields would either erase humane explanatory
  detail or recreate diagnostic prose from scratch, which would duplicate logic
  and risk drift;
- Cortex’s product mission still needs this richer challenge evidence surface to
  support humane correction prompts and auditable outward diagnostics.

## 5. Selected Slice

Selected winner:

- `Slice C-S-19 — internal StopPathOutcome.missing_challenge_coverage transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.missing_challenge_coverage`

Required invariants:

- outward `challenge_coverage_missing` compatibility preserved
- outward `challenge_diagnostics` compatibility preserved
- challenge-gap taxonomy unchanged
- challenge repair-target taxonomy unchanged
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if implementation cannot derive missing coverage exactly from surviving
  challenge deficit state;
- stop if preserving outward `challenge_coverage_missing` requires keeping the
  internal boolean in parallel;
- stop if the slice weakens executive-memory recording or assisted retry/control
  behavior around missing challenge coverage.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one more stored stop-object fact
that is now already represented inside the explicit deficit object.

`missing_challenge_coverage` still matters while the verdict law is being
computed, but after `run(...)` it is just a parallel transport boolean for a
challenge deficit that the kernel already carries as typed gap state. Removing
that duplication would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `D_t`;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward humane guidance while shrinking redundant internal state.

The nearby `challenge_diagnostics` candidate loses because it still carries
distinct rich evidence needed by the product's outward correction and audit
surfaces; removing it now would shrink explanation quality rather than improve
the mathematical object.
