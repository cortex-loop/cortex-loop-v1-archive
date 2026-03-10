# Kernel Math Next Slice Decision C-S-21

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_23.md`.
- It is now the live next implementation artifact from the clean `C-F-23`
  boundary.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-23`, the branch still needed one more exact decision artifact inside
the winning `state / object-model structure` family before implementation could
begin.

The family-level comparison already said the next honest move should come from
the still-broad stop-time object, not from another evidence-family cleanup or a
heuristic tweak (`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_23.md:179-246`).

So the next question is:

- which exact state/object primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-23`.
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
exact remaining pressure is now the overlapping control projection and the
richer challenge evidence transport in `cortex/stop_runtime.py:49-62`,
`cortex/stop_runtime.py:372-520`, `cortex/stop_runtime.py:641-755`, and
`cortex/stop_policy.py:13-79`.

## 4. Surviving Candidate Set

### Candidate S-21: Internal `StopPathOutcome.recommend_revert` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-62`
- verdict assembly in `cortex/stop_runtime.py:265-350`
- bounded verdict law in `cortex/stop_policy.py:13-79`
- outward metadata/response consumers in `cortex/stop_runtime.py:391-449` and
  `cortex/stop_runtime.py:479-523`
- bridge forwarding surface in `cortex_ops_cli/openai_app_server_bridge.py:43-60`
- current proof in `tests/test_stop_runtime.py:240-260`,
  `tests/test_core.py:986-1000`, `tests/test_core.py:1656-1695`,
  and `tests/test_openai_app_server_bridge.py:1412-1469`

**Current grounded reality**

- `observed`: `recommend_revert` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:58`.
- `observed`: `recommend_revert` is already a consequence of the bounded verdict
  law in `cortex/stop_policy.py:64-79`, not an irreducible evidence object.
- `observed`: after `run(...)`, the stored field is consumed only by outward
  metadata/response projection in `cortex/stop_runtime.py:445-449` and
  `cortex/stop_runtime.py:519-523`, plus outward bridge forwarding in
  `cortex_ops_cli/openai_app_server_bridge.py:43-60`.
- `observed`: the boundary helpers already derive other control projections
  from canonical state, including `stop_stage`, `feedback_mode`, and
  `terminate_session`, in `cortex/stop_runtime.py:372-390` and
  `cortex/stop_runtime.py:463-478`.
- `observed`: the inputs needed to reproduce the current `recommend_revert`
  law are mostly already present at the boundary:
  - `session_status`, `challenge_report`, `invariant_report`,
    `requirement_audit`, `truth_claims`, `stop_contract`, and
    `objective_gap_signature` on `StopPathOutcome` / `StopContract`
    (`cortex/stop_runtime.py:49-62`, `cortex/stop_runtime.py:366-390`,
    `cortex/stop_runtime.py:460-478`);
  - hook configuration remains available at the `core.on_stop(...)` call site,
    which already passes other config-derived values like
    `challenge_coverage_required` into the boundary helpers
    (`cortex/core.py:380-443`).

**What it would remove**

- internal `StopPathOutcome.recommend_revert`

**What it leaves untouched**

- outward `recommend_revert`
- outward `proceed`
- outward `feedback_mode`
- outward `terminate_session`
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- challenge/requirement/truth/invariant taxonomy
- no runtime/product drift

**Why it is viable**

- it removes one more overlapping control projection that is already defined by
  the bounded verdict law rather than by distinct stop-time evidence;
- it pressures the kernel toward explicit `B_t`, `D_t`, and `M_t` by keeping
  the verdict inputs canonical and dropping one stored verdict consequence;
- it stays inside Cortex's product mission because humane and assisted surfaces
  can keep the same outward `recommend_revert` behavior if the boundary derives
  it from the current verdict inputs plus existing hook configuration.

**What it risks**

- if implementation must replay a broader or divergent policy law to preserve
  outward `recommend_revert`, reject it;
- if preserving the field requires introducing a new parallel policy transport
  object, reject it;
- if strict/advisory behavior diverges from the current proof in
  `tests/test_core.py:1656-1695`, reject it.

### Candidate S-22: Internal `StopPathOutcome.challenge_diagnostics` Transport Removal

**Exact seam**

- internal stop outcome storage in `cortex/stop_runtime.py:49-62`
- challenge diagnostic construction in `cortex/stop_runtime.py:128-176`
- outward metadata/response consumers in `cortex/stop_runtime.py:395` and
  `cortex/stop_runtime.py:482`
- repair-target consumers in `cortex/stop_runtime.py:641-755`
- assisted prompt composition in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`

**Current grounded reality**

- `observed`: `challenge_diagnostics` is still stored on `StopPathOutcome` in
  `cortex/stop_runtime.py:53`.
- `observed`: when `challenge_report` is `None` because challenge coverage is
  missing or invalid, these diagnostics are the only rich challenge evidence
  later carried to outward response and metadata
  (`cortex/stop_runtime.py:160-176`,
  `cortex/stop_runtime.py:395`,
  `cortex/stop_runtime.py:482`).
- `observed`: repair targets still use `challenge_diagnostics` for
  human-readable gap descriptions in `cortex/stop_runtime.py:698-755`.
- `observed`: assisted OpenAI prompt composition still consumes outward
  `challenge_diagnostics` text directly in
  `cortex_ops_cli/openai_app_server_bridge.py:487-490`.
- `observed`: the objective-gap signature preserves typed challenge entries, but
  not the richer explanatory diagnostic structure used by humane correction
  surfaces.

**What it would remove**

- internal `StopPathOutcome.challenge_diagnostics`

**Why it loses**

- unlike `recommend_revert`, this field is not just a verdict consequence
  already downstream of canonical state and current hook config;
- removing it now would either erase humane explanatory detail or recreate
  diagnostic prose from scratch, which would widen logic and risk drift;
- Cortex's product mission still needs this richer challenge evidence surface
  for humane repair prompts and auditable outward diagnostics.

## 5. Selected Slice

Selected winner:

- `Slice C-S-21 — internal StopPathOutcome.recommend_revert transport removal`

Exact primitive expected to disappear:

- internal `StopPathOutcome.recommend_revert`

Required invariants:

- outward `recommend_revert` compatibility preserved
- outward `proceed` compatibility preserved
- outward `feedback_mode` compatibility preserved
- outward `terminate_session` compatibility preserved
- hard verdict law unchanged
- bounded action set unchanged
- challenge/requirement/truth/invariant taxonomy unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving outward `recommend_revert` requires broader policy replay
  than the current bounded verdict law;
- stop if implementation requires a new parallel policy transport object;
- stop if strict/advisory behavior or bridge forwarding semantics drift from
  current proof.

## 6. Why This Is The Best Next Move

This is the best next move because it removes one more stored stop-object fact
that is already a bounded verdict consequence rather than a distinct kernel
state object.

`recommend_revert` still matters to outward product behavior, but it is already
defined by the current verdict law and current stop inputs. Removing that
transport would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `B_t`, `D_t`, and `M_t` by
  dropping one overlapping control projection from the stop object;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward retry/revert behavior while shrinking redundant internal
  transport.

The nearby `challenge_diagnostics` candidate loses because it still carries
distinct rich explanatory evidence needed by the product's outward correction
and audit surfaces; removing it now would shrink explanation quality rather
than improve the mathematical object.
