# Kernel Math Next Slice Decision C-S-83

Date: 2026-03-12

Status note:

- This note records the clean-boundary major-area comparison from the true
  post-`C-S-82` boundary.
- It is a docs-first policy-boundary decision artifact, not permission to
  replay the post-`C-S-74` micro-slice family, compress `kernel.claims` by
  narration alone, or widen into a new wrapper hierarchy.
- It does not authorize a public payload change, heuristic/profile compression
  by inheritance from this prompt, or adapter work.

## 1. Purpose

This note judges whether the strongest honest next move from the clean
post-`C-S-82` boundary is:

- state / object-model structure;
- heuristic / policy rationalization;
- evidence / deficit representation via stronger public-boundary move;
- or stop-and-judge because the repo still underdetermines the winner.

If state / object-model wins, it then judges whether the strongest exact move
inside that area is:

- explicit `A_t` / policy-boundary representation decision;
- stronger top-level transport reduction;
- or stop-and-judge inside state/object-model.

## 2. Grounded Current Reality

- `observed`: the live runtime still returns one bounded split between
  `kernel.state`, `kernel.transition`, `kernel.claims`, and optional surviving
  `evidence` in `cortex/stop_runtime.py:60-112`.
- `observed`: the current returned kernel state remains explicit but not final
  minimal in `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:160-205` and
  `docs/KERNEL_MATH_PAPER_DRAFT.md:364-380`.
- `observed`: `C-S-80` already scoped outward requirement/truth string
  `gap_entries` as public-edge compatibility residue under current constraints,
  so evidence / deficit representation no longer has a stronger exact
  implementation seam by default from this boundary in
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_80.md:105-147`.
- `observed`: `C-S-82` already scoped `recommend_revert` as policy-owned
  surviving claim-core transport and explicitly said the next honest
  object-model move should occur only if one real top-level transport can be
  removed or the policy/control boundary around `A_t` is made more explicit in
  `docs/KERNEL_MATH_NEXT_SLICE_DECISION_C_S_82.md:112-154`.
- `observed`: `compute_stop_outcome(...)` still computes both
  `recommend_revert` and `stop_stage` from policy inputs plus hard facts in
  `cortex/stop_policy.py:31-88`, but the returned runtime boundary keeps only
  `session_status` and `recommend_revert` in `kernel.claims`, then projects
  `stop_stage`, `feedback_mode`, `terminate_session`, `recommend_revert`,
  `proceed`, and `enforcement_pass` through one shared helper in
  `cortex/stop_runtime.py:314-322` and `cortex/stop_runtime.py:654-682`.
- `observed`: focused runtime tests already prove that `recommend_revert`,
  `stop_stage`, `feedback_mode`, `terminate_session`, and `proceed` are read as
  projection outputs rather than as hidden stored transport in
  `tests/test_stop_runtime.py:1296-1329`,
  `tests/test_stop_runtime.py:1574-1580`, and
  `tests/test_stop_runtime.py:1644-1647`.
- `observed`: the active formal surfaces already define
  `A_t = pi(c, H_t, D_t, M_t, R_t)` and
  `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)` in
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:24-25`,
  `docs/KERNEL_MATH_FINAL_CORE_PLAN.md:216-220`, and
  `docs/KERNEL_MATH_MASTER_PLAN.md:51-55`.

## 3. Compared Major Areas

### Candidate A — state / object-model structure

Why it wins:

- the strongest evidence / deficit seam was already consumed by `C-S-80`, so
  that family no longer has a stronger live move by default;
- the returned stop boundary is still not the final explicit kernel object, and
  the remaining ambiguity is now concentrated in how policy-shaped control
  meaning is represented at the returned claim core;
- clarifying that boundary is stronger than replaying the blocked local
  micro-slices or stopping without using the new `A_t`-level evidence now
  available.

### Candidate B — heuristic / policy rationalization

Why it loses:

- heuristic seams remain real in `cortex/retry.py:46-143`,
  `cortex/graveyard.py:121-149`, `cortex/executive.py:149-159`, and
  `cortex/stop_signals.py:114-146`;
- but the active note still treats policy/profile compression as premature in
  `docs/KERNEL_MATH_NOTE.md:884-906`;
- no bounded heuristic seam now removes a clearer primitive or ownership
  ambiguity than the returned claim-core policy boundary.

### Candidate C — evidence / deficit representation via stronger public-boundary move

Why it loses:

- `C-S-80` already resolved the remaining evidence-side public-boundary
  ambiguity by scoping outward requirement/truth string `gap_entries` as
  compatibility residue under current constraints;
- no stronger new evidence-side decision now beats clarifying the returned
  control boundary around `A_t`.

### Candidate D — stop-and-judge

Why it loses:

- the repo does not underdetermine the next move from this boundary;
- one narrower policy-boundary decision is now earned without pretending a new
  runtime compression slice has been proved.

## 4. Exact Comparison Inside State / Object-Model

The exact internal comparison is:

- explicit `A_t` / policy-boundary representation decision;
- stronger top-level transport reduction;
- stop-and-judge inside state/object-model.

### Exact winner — explicit `A_t` / policy-boundary representation decision

Why it wins:

- `observed`: `C-S-82` already established that `recommend_revert` is
  policy-owned surviving claim-core transport, but it did not yet make the
  current returned boundary explicit enough about how that field relates to the
  formal `A_t = pi(c, H, D, M, R)` surface;
- `observed`: the live runtime now supports the tighter reading:
  `kernel.claims.recommend_revert` is the surviving policy-shaped control bit
  that crosses the current returned claim core, while `stop_stage` is not
  returned claim-core transport and remains projected from
  `session_status + objective_gap_state`, with `feedback_mode`,
  `terminate_session`, `proceed`, and `enforcement_pass` even further outward
  compatibility projections in `cortex/stop_runtime.py:654-682`;
- `observed`: this is stronger than replaying "policy-sensitive" because it
  clarifies the current boundary relation between `A_t`, returned `kernel.claims`,
  returned `kernel.transition`, and outward control summaries.

Why the other exact candidates lose:

- stronger top-level transport reduction loses because no whole returned
  transport now disappears honestly; `kernel.state`, `kernel.transition`, and
  `kernel.claims` still carry live bounded canonical meaning in
  `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:188-201`;
- stop-and-judge inside state/object-model loses because the branch now supports
  a narrower boundary decision that materially clarifies claim-core control
  ownership without forcing a new runtime slice.

## 5. Exact Decision Boundary

This decision does mean:

- the current returned boundary should be read as carrying no first-class
  returned `A_t` object;
- under the current `C_t = Sigma(H, D, M, R, A)` approximation,
  `kernel.claims.recommend_revert` is the surviving policy-shaped control bit
  from the live control boundary;
- `stop_stage` remains a derived control projection over returned
  `kernel.claims.session_status` plus returned `kernel.transition`, not a
  returned claim-core field;
- `feedback_mode`, `terminate_session`, `proceed`, and `enforcement_pass`
  remain outward compatibility projections over the same smaller returned claim
  core plus transition, not additional returned claim-core transport;
- any future attempt to compress `kernel.claims.recommend_revert` now requires a
  stronger move than the branch has earned today:
  - explicit representation of the relevant `A_t` / policy boundary;
    or
  - an explicit scope-out decision that demotes `recommend_revert` from
    returned claim core into compatibility residue with a justified boundary
    change.

This decision does not mean:

- the current returned boundary is final or ideal;
- `recommend_revert` must remain in `kernel.claims` forever;
- `stop_stage` and the other outward compatibility summaries are now part of
  returned claim core;
- a new object hierarchy or returned `A_t` wrapper is justified today.

## 6. Consequence

From this boundary:

- state / object-model structure still wins the clean-boundary comparison;
- the exact next object-model move is a policy-boundary decision for claim-core
  control, not a replay of the generic `recommend_revert` blocker and not a new
  transport-reduction slice;
- the next exact object-model move should occur only if either:
  - one real top-level returned transport can be removed; or
  - the branch earns a stronger explicit representation of the policy/control
    boundary around `A_t` than this decision note itself now supplies.
