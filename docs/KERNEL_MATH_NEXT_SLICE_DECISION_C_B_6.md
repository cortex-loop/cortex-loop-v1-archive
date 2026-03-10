# Kernel Math Next Slice Decision C-B-6

Date: 2026-03-10

Status note:

- This note records the next exact implementation-slice decision after
  `docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_13.md`.
- It is the current live next-slice artifact unless later consumed by an
  implementation audit.
- It is not a release note or a license to widen the kernel.

## 1. Why This Note Exists

After `C-F-13`, the branch still needed one more exact decision artifact inside
the winning `evidence / deficit representation` family before implementation
could begin.

The family-level comparison already said the next honest move should come from
making the deficit object itself more explicit, not from another momentum-based
micro-cleanup
(`docs/KERNEL_MATH_REMAINING_AREA_COMPARISON_C_F_13.md:160-227`).

So the next question is:

- which exact evidence/deficit primitive should disappear next?

## 2. Repo / Workflow State

- `observed`: the active implementation branch is
  `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this remains an intentional non-session manual branch, so the
  correct workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:91-103`).
- `observed`: the branch is back at a clean slice boundary after `C-F-13`.
- `observed`: local `main` still differs from `origin/main`; publication and
  reconciliation remain outside this pass.

## 3. Current Formalism Pressure

The formal target remains explicit stop-time state:

- `X_t = (B_t, D_t, M_t)`
  (`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:247-267`)

The current deletion pressure still says later slices should remove remaining
encoded outward gap-entry compatibility and duplicated derivation paths where
typed deficit state is already canonical internally
(`docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md:341-379`).

Inside the surviving `evidence / deficit representation` family, the strongest
exact remaining pressure is now the requirement deficit path:

- `RequirementAuditEvaluation.details["gap_entries"]` already owns typed
  requirement deficits in `cortex/requirements.py:44-64` and
  `cortex/requirements.py:386-414`;
- yet `build_objective_gap_signature(...)` still carries a parallel
  `required_requirement_ids` input only so `_requirement_gap_entries(...)` can
  synthesize fallback `missing` entries in `cortex/stop_signals.py:58-90` and
  `cortex/stop_signals.py:251-269`.

## 4. Surviving Candidate Set

### Candidate B-6: Remove Parallel `required_requirement_ids` Requirement-Deficit Transport

**Exact seam**

- objective-gap assembly in `cortex/stop_signals.py:58-90`
- requirement-gap extraction in `cortex/stop_signals.py:251-269`
- requirement-audit evaluation in `cortex/requirements.py:44-64` and
  `cortex/requirements.py:386-414`
- stop-runtime call site in `cortex/stop_runtime.py:256-266`

**Current grounded reality**

- `observed`: `build_objective_gap_signature(...)` still accepts
  `required_requirement_ids` even though the same requirement-contract pressure
  already flows into `evaluate_requirement_audit_payload(...)` in
  `cortex/stop_runtime.py:202-206`.
- `observed`: when the requirement audit is missing but required,
  `evaluate_requirement_audit_payload(...)` already returns typed missing
  entries in `details["gap_entries"]`
  (`cortex/requirements.py:47-58`).
- `observed`: when a provided requirement audit omits required ids,
  `validate_requirement_audit(...)` already adds typed missing entries to the
  same canonical `gap_entries` set in `cortex/requirements.py:386-414`.
- `observed`: `_requirement_gap_entries(...)` already prefers typed internal
  `details["gap_entries"]` over outward string report data, and current proof
  covers that in `tests/test_stop_signals.py:409-425`.
- `inferred`: the fallback branch keyed by `required_requirement_ids` is now a
  parallel derivation path for requirement deficits rather than the primary
  truthful source.

**What it would remove**

- internal parallel `required_requirement_ids` transport inside requirement
  deficit assembly, specifically:
  - `required_requirement_ids` from `build_objective_gap_signature(...)`
  - `required_requirement_ids` from `_requirement_gap_entries(...)`
  - the fallback branch that synthesizes requirement `missing` entries from that
    external list

**What it leaves untouched**

- outward response/metadata `required_requirement_ids`
- outward metadata `required_requirement_ids_source`
- outward `requirement_audit_report["gap_entries"]` compatibility
- requirement-gap taxonomy
- hard verdict law in `cortex/stop_policy.py:13-79`
- bounded action set in `cortex/stop_policy.py:106-118`
- objective-gap relation taxonomy
- no runtime/product drift

**Why it is viable**

- it removes one more duplicated derivation path from the deficit object rather
  than another compatibility surface;
- it makes requirement deficits come from one canonical source:
  `RequirementAuditEvaluation.details["gap_entries"]`;
- it moves the code more directly toward explicit `D_t` because requirement
  deficits stop depending on both typed details and an external contract-id
  list.

**What it risks**

- if implementation reveals any live path where `RequirementAuditEvaluation`
  can be `missing=True` or `gap=True` without typed `details["gap_entries"]`,
  reject the slice;
- if preserving objective-gap behavior requires keeping both typed details and
  the external required-id fallback in parallel, reject the slice;
- if the seam widens into outward `required_requirement_ids` contract or report
  redesign, reject it.

### Candidate B-8: Outward `requirement_audit_report["gap_entries"]` Compatibility Removal

**Exact seam**

- outward requirement-audit report assembly in `cortex/requirements.py:246-255`
- outward stop response emission in `cortex/stop_runtime.py:469-470`
- live outward proof in `tests/test_core.py:1521-1529`

**Current grounded reality**

- `observed`: internal requirement deficit state is already typed in
  `RequirementAuditEvaluation.details["gap_entries"]` and consumed typed by
  `_requirement_gap_entries(...)`
  (`cortex/requirements.py:44-88`, `cortex/stop_signals.py:251-269`,
  `tests/test_stop_signals.py:409-425`).
- `observed`: the surviving `gap_entries` field on the outward
  `requirement_audit_report` is now compatibility-only in
  `cortex/requirements.py:246-255`.
- `observed`: current assisted consumer logic reads requirement `errors`, not
  `gap_entries`, in `cortex_ops_cli/gemini_hooks.py:218-223`.

**What it would remove**

- outward `requirement_audit_report["gap_entries"]`

**Why it loses**

- it is now mostly outward payload drift, not internal kernel compression;
- it yields less mathematical gain than removing the internal parallel
  requirement-deficit derivation, because the typed internal requirement
  deficit state is already canonical;
- there is still live outward contract proof expecting the field in
  `tests/test_core.py:1521-1529`, so this would spend the next slice on
  compatibility churn instead of strengthening the deficit object itself.

## 5. Selected Slice

Selected winner:

- `Slice C-B-6 — remove parallel required-requirement-id transport from requirement deficit assembly`

Exact primitive expected to disappear:

- internal parallel `required_requirement_ids` transport inside
  requirement-deficit assembly

Required invariants:

- outward response/metadata `required_requirement_ids` compatibility preserved
- outward metadata `required_requirement_ids_source` compatibility preserved
- outward `requirement_audit_report["gap_entries"]` compatibility preserved
- requirement-gap taxonomy unchanged
- hard verdict law unchanged
- bounded action set unchanged
- no runtime/product drift

Abort conditions:

- stop if any live `RequirementAuditEvaluation` path still needs the external
  required-id list to synthesize truthful missing entries;
- stop if implementation would require keeping both typed details and the
  external fallback path in parallel;
- stop if the seam grows into outward stop-response or requirement-contract
  redesign rather than one internal duplicated derivation removal.

## 6. Why This Is The Best Next Move

This is the best next move because the requirement deficit path still mixes two
sources of the same information:

- the canonical typed deficit entries already produced by requirement-audit
  evaluation;
- a second external required-id list passed into objective-gap assembly just in
  case those typed entries are absent.

From the current clean boundary, removing that internal duplicated derivation is
a stronger mathematical gain than deleting another outward wire-shape field.

It therefore best satisfies the current Phase C questions:

- it makes the kernel more elegant as a whole by simplifying how requirement
  deficits are represented internally;
- it moves the code more directly toward explicit `D_t`;
- it keeps Cortex's humane-executive / hard-enforcement product mission central
  by sharpening the truthful unmet-obligation object rather than spending the
  slice on compatibility churn.
