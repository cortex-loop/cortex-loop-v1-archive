# Kernel Math Next Slice Decision C-S-82

Date: 2026-03-12

Status note:

- This note records the exact state/object-model comparison from the true
  post-`C-S-81` boundary.
- It is a docs-first blocker/decision artifact, not permission to reopen the
  post-`C-S-74` micro-slice family or to compress `kernel.claims` by narration
  alone.
- It does not authorize a public payload change, a new object-wrapper
  hierarchy, or a wider theorem/program shift.

## 1. Purpose

This note judges whether the strongest honest next move inside the already
selected `state / object-model structure` area is:

- a stronger top-level transport reduction;
- a real `recommend_revert` ownership move;
- or stop-and-judge because neither exact move is earned yet.

## 2. Grounded Current Reality

- `observed`: the live runtime still returns one bounded split between
  `kernel.state`, `kernel.transition`, `kernel.claims`, and optional surviving
  `evidence` in `cortex/stop_runtime.py:60-112`.
- `observed`: the active formal field partition already treats returned
  `kernel.state.hard_facts`, `kernel.state.objective_gap_signature`,
  `kernel.transition.stop_attempt_signature`,
  `kernel.transition.objective_gap_state`,
  `kernel.transition.objective_gap_unchanged_attempts`, and returned
  `kernel.claims` as explicit bounded carriers rather than accidental residue in
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:188-201`.
- `observed`: the strongest previously tested local object-model seams remain
  blocked at their old exact granularity: no whole surviving challenge carrier
  removal, no whole surviving invariant carrier removal, and no local
  compression of `recommend_revert` into returned `kernel.state +
  kernel.transition` in
  `docs/KERNEL_MATH_SLICE_C_S_74_AUDIT.md:65-78`.
- `observed`: `recommend_revert` still depends on external stop-policy inputs
  (`mode`, challenge gate policy, requirement-audit policy) plus hard facts in
  `cortex/stop_policy.py:31-88`.
- `observed`: the same terminal status can still legitimately produce different
  `recommend_revert` outputs under different policy contexts, which is already
  evidenced in `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_17.md:135-142`,
  `tests/test_stop_policy.py:90-101`, and
  `tests/test_stop_runtime.py:1296-1325`.
- `observed`: the active formal surfaces already define
  `A_t = pi(c, H_t, D_t, M_t, R_t)` and
  `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)` in
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:24-25`,
  `docs/KERNEL_MATH_FINAL_CORE_PLAN.md:216-220`, and
  `docs/KERNEL_MATH_MASTER_PLAN.md:51-55`.

## 3. Compared Candidates

### Candidate A — stronger top-level transport reduction

Why it loses:

- no whole returned transport now cleanly disappears without weakening the
  current bounded kernel/evidence discipline;
- returned `kernel.state.hard_facts` and
  `kernel.state.objective_gap_signature` are still the explicit `H` and `D`
  carriers, and returned `kernel.transition.stop_attempt_signature`,
  `objective_gap_state`, and `objective_gap_unchanged_attempts` are still the
  explicit `S` / `R` / memory-residue carriers in
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:188-193`;
- returned `stop_attempt_signature` still shapes outward loop detection and
  stop metadata in `cortex/stop_runtime.py:492-586` and
  `tests/test_core.py:1067-1118`;
- the surviving top-level transports therefore still carry live canonical or
  externally consumed meaning rather than dead transport.

### Candidate B — real `recommend_revert` ownership move

Why it wins:

- the remaining exact object-model ambiguity is no longer "which nearby field
  can be trimmed," but whether `recommend_revert` is still attractive local
  compression debt or must remain surviving claim-core transport until policy
  state is represented more explicitly;
- the live code and formal surfaces now support the tighter reading:
  `recommend_revert` belongs to returned `kernel.claims` as part of the current
  `C_t = Sigma(H, D, M, R, A)` approximation, and is not derivable from
  returned `kernel.state + kernel.transition` alone;
- clarifying that ownership is stronger than replaying a generic blocker or
  pretending another top-level transport reduction is already earned.

### Candidate C — stop-and-judge inside state/object-model

Why it loses:

- the repo does not underdetermine the next exact move from this boundary;
- one tighter ownership blocker is now earned and resolves a real remaining
  ambiguity about the current returned claim core.

## 4. Decision

The winning exact move from the clean post-`C-S-81` boundary is:

- real `recommend_revert` ownership move

The exact result is:

- land a tighter blocker/decision artifact, not a runtime compression slice

More precisely:

- `recommend_revert` should now be read as policy-owned surviving claim-core
  transport inside returned `kernel.claims`, not as a local compression seam
  that can be reduced against returned `kernel.state + kernel.transition`
  alone;
- future compression of that seam requires one stronger move than the branch
  has earned today:
  - explicit representation of the relevant policy/control boundary for `A_t`;
    or
  - an explicit decision to scope `recommend_revert` out of returned claim core
    into compatibility residue with a justified boundary change.

## 5. Exact Decision Boundary

This decision does mean:

- the current returned `kernel.claims.recommend_revert` field remains
  first-order claim-core transport under the live `C_t = Sigma(H, D, M, R, A)`
  reading;
- local compression attempts that treat `recommend_revert` as derivable from
  returned `kernel.state + kernel.transition` are no longer honest from this
  branch state;
- the remaining `recommend_revert` debt is now specifically a missing ownership
  decision about how `A_t` or policy context should appear at the returned
  boundary, not merely "one more control field to trim."

This decision does not mean:

- `recommend_revert` is ideal or final;
- the field must stay in `kernel.claims` forever;
- the broader returned stop object is now final-minimal;
- a new object hierarchy is justified.

## 6. Consequence

From this boundary:

- no stronger top-level transport reduction is earned yet;
- `recommend_revert` becomes the explicitly identified surviving policy-owned
  claim-core blocker inside state/object-model structure;
- the next honest object-model move should occur only if either:
  - one real top-level transport can be removed; or
  - the policy/control ownership boundary around `A_t` is made more explicit
    than it is now.
