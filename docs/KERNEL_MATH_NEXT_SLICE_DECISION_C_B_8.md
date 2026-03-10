# Kernel Math Next Slice Decision C-B-8

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_25.md`.
- It is now consumed decision provenance after
  `docs/KERNEL_MATH_SLICE_C_B_8_AUDIT.md`.
- It is not a release note or a license to widen the kernel.
- Historical code references below describe the decision-time seam before
  implementation; use the later slice audit for live post-implementation
  references.

## 1. Why This Note Exists

After `C-F-25`, the branch still needed one more exact decision artifact inside
the winning `evidence / deficit representation` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
the kernel's still-heterogeneous deficit representation, not from another
state/object shave or heuristic tune
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_25.md:182-239`).

So the next question is:

- which exact deficit-representation primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-25`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove remaining
encoded outward compatibility and reparsing/duplicated deficit derivation where
canonical typed state already exists
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-388`).

Inside the surviving `evidence / deficit representation` family, the strongest
exact remaining pressure is now the challenge-side no-report deficit path in
`cortex/challenges.py:124-254`, `cortex/stop_signals.py:219-291`, and
`cortex/stop_runtime.py:125-173`.

## 4. Surviving Candidate Set

### Candidate B-8: Internal Typed `challenge_diagnostics[*]["gap_entries"]`

**Exact seam**

- challenge diagnostic constructors in `cortex/challenges.py:124-254`
- challenge-gap assembly in `cortex/stop_signals.py:219-291`
- outward stop metadata/response transport in `cortex/stop_runtime.py:390-446`
  and `cortex/stop_runtime.py:449-536`
- current proof in `tests/test_challenges.py:27-38`,
  `tests/test_stop_signals.py:492-541`,
  `tests/test_stop_runtime.py:604-645`,
  and `tests/test_core.py:831-853`

**Current grounded reality**

- `observed`: `ChallengeReport.gap_entries` are already typed internally in
  `cortex/challenges.py:37-50` and serialized only at `to_dict()` boundary in
  `cortex/challenges.py:41-50`.
- `observed`: challenge diagnostics still carry internal string
  `gap_entries` through `encode_gap_entry(...)` in
  `cortex/challenges.py:147`, `cortex/challenges.py:159`,
  `cortex/challenges.py:232`, `cortex/challenges.py:245`, and
  `cortex/challenges.py:254`.
- `observed`: when `challenge_report is None`,
  `_challenge_gap_entries(...)` reparses those strings through
  `_diagnostic_gap_entries(...)` in `cortex/stop_signals.py:224-225` and
  `cortex/stop_signals.py:284-291`.
- `observed`: outward `challenge_diagnostics` are still product-facing and
  consumed as humane explanation surfaces in `cortex/stop_runtime.py:393`,
  `cortex/stop_runtime.py:493`, `cortex/stop_runtime.py:743-810`, and
  `cortex_ops_cli/openai_app_server_bridge.py:490`.
- `inferred`: this is now a parallel internal string transport because the
  challenge side already has a typed gap-entry object and the kernel is still
  reparsing strings only for the no-report deficit path.

**What it would remove**

- internal string transport for `challenge_diagnostics[*]["gap_entries"]`
- reparsing of those internal strings inside `_diagnostic_gap_entries(...)`

**What it leaves untouched**

- outward `challenge_diagnostics[*]["gap_entries"]` string compatibility
- outward `challenge_report["gap_entries"]` string compatibility
- outward `challenge_coverage_missing`
- challenge missing / invalid_shape / uncovered / unverified / uncheckable
  taxonomy
- challenge repair-target taxonomy and humane explanatory text
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- no runtime/product drift

**Why it is viable**

- it aligns the no-report challenge path with the repo's already-established
  typed internal deficit pattern used by `ChallengeReport`, requirement audit,
  and truth claims;
- it sharpens `D_t` by making no-report challenge deficits flow from typed
  entries rather than reparsed strings;
- it stays inside Cortex's product mission because the humane outward
  diagnostics can preserve their current string shape at the response boundary.

**What it risks**

- if preserving outward `challenge_diagnostics` compatibility requires a broad
  diagnostic object redesign, reject it;
- if any non-stop consumer depends on challenge diagnostics being internally
  string-encoded rather than boundary-serialized, reject it;
- if the slice weakens current no-report challenge taxonomy or humane repair
  wording, reject it.

### Candidate B-9: Outward Truth / Requirement `gap_entries` Compatibility Removal

**Exact seam**

- outward report serialization in `cortex/requirements.py:217-250`

**Current grounded reality**

- `observed`: truth-claims and requirement internals are already typed, while
  outward `gap_entries` remain string-encoded compatibility in
  `cortex/requirements.py:217-250`.
- `observed`: the active kernel no longer depends on those outward strings for
  internal deficit assembly.
- `observed`: this is now mainly a compatibility surface rather than a live
  internal kernel representation defect.

**What it would remove**

- outward string-encoded `gap_entries` compatibility from requirement/truth
  reports

**Why it loses**

- unlike `challenge_diagnostics[*]["gap_entries"]`, this is now mostly an
  outward compatibility seam, not a live internal deficit-representation seam;
- removing it now would spend a Phase C slice on product-facing contract churn
  rather than making `D_t` itself more canonical;
- that is weaker against the current whole-kernel elegance and mission test.

## 5. Selected Slice

Selected winner:

- `Slice C-B-8 — internal typed challenge_diagnostics gap-entry transport`

Exact primitives expected to disappear:

- internal string transport for `challenge_diagnostics[*]["gap_entries"]`
- reparsing of those internal strings inside `_diagnostic_gap_entries(...)`

Required invariants:

- outward `challenge_diagnostics[*]["gap_entries"]` compatibility preserved
- outward `challenge_report["gap_entries"]` compatibility preserved
- outward `challenge_coverage_missing` compatibility preserved
- challenge taxonomy preserved
- challenge repair-target taxonomy preserved
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if preserving outward `challenge_diagnostics` requires broader
  diagnostic-object redesign;
- stop if any live consumer depends on the current internal string transport
  rather than boundary serialization;
- stop if the slice would weaken current challenge deficit taxonomy or humane
  explanatory wording.

## 6. Why This Is The Best Next Move

This is the best next move because it removes a live internal string transport
and reparse seam from the challenge side of `D_t` without spending the slice on
weaker outward compatibility churn.

`challenge_diagnostics` still matter to outward product behavior, but the
current internal string `gap_entries` inside those diagnostics are no longer an
irreducible product surface. They are a leftover internal transport that the
kernel reparses only to reconstruct no-report challenge deficits. Removing that
transport would therefore:

- make the kernel more elegant as a whole rather than merely neater locally;
- move the code more directly toward explicit `D_t` by making the no-report
  challenge path typed internally;
- keep Cortex's humane-executive / hard-enforcement product mission central by
  preserving outward challenge diagnostics and repair guidance while shrinking
  internal representation noise.

The nearby outward-compatibility candidate loses because it is now mostly a
contract-shape cleanup, not the strongest remaining internal deficit
representation gain.
