# Kernel Math Ideal Formalism

Date: 2026-03-11

Status note:

- This note defines the bounded target mathematical object for the active
  kernel-first pre-critique program.
- It is a design target, not an implemented architecture.
- It does not authorize a kernel rewrite, release-surface drift, or realization
  score change.
- If this note disagrees with live code, live code wins.

## 1. Why This Note Exists

`docs/KERNEL_MATH_CAMPAIGN_REBASELINE.md:198-344` concludes that the current
branch is coherent and materially stronger than before, but not yet elegant in
the strong mathematical sense. It also says the next move should be answered in
writing before more implementation begins.

That conclusion leaves one narrower design question:

- what is the smallest honest mathematical object Cortex should converge toward?

This note exists to answer that question without pretending the answer is
already implemented.

It is not:

- a permission slip for broad architecture cleanup;
- a proof that the current kernel already matches the target;
- a replacement for the hardening ledger;
- a benchmark or scoring framework.

## 2. Mission Constraints The Formalism Must Obey

The formalism has to remain inside the product Cortex actually is.

`SOUL.md:45-47` says the stop path is the product and the verdict is
mechanical. `SOUL.md:69-77` and `SOUL.md:95-97` also make two constraints
non-negotiable:

- boundaries are load-bearing;
- added complexity only earns its place if it makes bluffing harder than doing
  the work.

The active assisted runtime contract stays bounded as well:

- one normal attempt;
- at most one corrective attempt driven by kernel-owned gap output;
- then truthful stuck or clean halt if the real gap is unchanged or truthfully
  blocked (`docs/ALPHA_RELEASE_PLAN.md:531-548`).

So any ideal kernel formalism must stay:

- evidence-anchored;
- deterministic at the hard boundary;
- bounded in its control outputs;
- auditable without hidden planner behavior;
- small enough that later slices can remove live primitives rather than add a
  theory layer on top of them.

## 3. Current Grounded Kernel

The strongest live description still is:

- a deterministic bounded controller over structured stop evidence, with
  persistence and some transparent heuristics
  (`docs/KERNEL_MATH_NOTE.md:286-321`).

The current code supports that reading:

- stop-time evidence is assembled from stop contract, challenges,
  requirements, truth claims, and invariants in
  `cortex/stop_runtime.py:109-277`;
- unresolved obligations are normalized into a typed objective-gap signature in
  `cortex/stop_signals.py:58-96`;
- the live gap relation is now `identical`, `reduced`, `expanded`, or
  `substituted` in `cortex/stop_signals.py:99-118`;
- repeated identical nonzero gaps escalate through `observed`, `stagnant`, and
  `terminal_identical_gap` in `cortex/stop_signals.py:121-153`;
- the hard verdict law remains a small deterministic function in
  `cortex/stop_policy.py:13-79`;
- the bounded action set remains `repair`, `reorient`, `halt`, or no further
  control action in `cortex/stop_policy.py:106-118`.

The branch is still not yet elegant because the main remaining gaps are now
semantic-structural rather than naming-level:

- the stop path already returns
  `StopPathOutcome(kernel=..., evidence=...)`, where the top-level `evidence`
  transport is now absent when no witness carrier survives and `kernel`
  carries explicit `state`, `transition`, and `claims` in
  `cortex/stop_runtime.py:61-110` and `cortex/stop_runtime.py:345-355`;
- `kernel.state` now carries explicit hard facts beside
  `objective_gap_signature`, so the live stop state is closer to
  `(H_t, D_t)` even though it is not yet a full explicit `K_t`;
- `H_t` is now explicit in `StopPathHardFacts`, and `nu(H_t)` plus the main
  downstream stop projections now read that carrier instead of reconstructing
  hard facts from `D_t` plus evidence;
- outward requirement/truth compatibility still relies on string-encoded gap
  entries in `cortex/requirements.py:246-256`, even though internal
  truth-claim deficit transport is now typed in
  `cortex/requirements.py:28-33` and `cortex/stop_signals.py:57-89`;
- retry limits, graveyard weights, and loop threshold remain transparent but
  hand-set in `cortex/retry.py:15-21`, `cortex/graveyard.py:121-133`, and
  `cortex/stop_runtime.py:1013-1022`.

## 4. The Ideal Mathematical Object

The smallest honest target is not a scalar score and not a plain finite-state
machine.

It is better described as:

- an extended finite-state controller over explicit completion deficits

The ideal closed semantics is:

- `E_t`: concrete stop-time evidence
- `H_t = eta_c(E_t)`: hard-gate / boundary fact surface
- `D_t = alpha_c(E_t)`: unresolved-deficit state
- `S_t = sigma_c(E_t)`: current stop-attempt signature
- `M_t`: bounded control memory
- `K_t = (H_t, D_t, M_t)`
- `B_t = nu(H_t)`
- `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)`
- `A_t = pi(c, H_t, D_t, M_t, R_t)`
- `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)`
- `Omega(C_t, E_t)`: humane and adapter-facing output projection

This supersedes the older provisional story that tried to treat
`K_t = (B_t, D_t, M_t)` as the canonical kernel object.

### 4.1 Observations `E_t`

`E_t` is the structured stop-time evidence observed at step `t`.

It is not a score. It is the raw evidence bundle needed to evaluate completion:

- stop-contract evidence;
- challenge coverage evidence;
- requirement evidence;
- truth-claim evidence;
- invariant results;
- bounded historical context such as prior attempt signal and persisted failure
  memory.

This matches the current stop runner evidence assembly and persisted-signal
lookup in `cortex/stop_runtime.py:109-277` and
`cortex/stop_runtime.py:258-325`.

### 4.2 Hard-Gate Facts `H_t`

`H_t` is the hard-gate / boundary fact surface extracted from `E_t` under fixed
configuration.

It contains only verdict-relevant gate truth:

- contract gate fact
- challenge gate fact
- requirement gate fact
- invariant gate fact
- stuck declaration fact

It does not contain rendered diagnostics or unresolved-deficit structure.

### 4.3 Boundary Verdict `B_t`

`B_t` is the hard completion-boundary verdict derived from `H_t`.

In live code this is the `base_status` / `stuck` law in
`cortex/stop_policy.py:45-79`.

Its purpose is narrow:

- preserve the hard truth boundary;
- keep truthful stuck terminal;
- prevent softer progress math from overriding contract, requirement,
  challenge-policy, or invariant failures.

So the ideal formalism keeps the hard verdict law separate from supportive
control. This separation is mission-critical, not cosmetic.

### 4.4 Deficit State `D_t`

`D_t` is the explicit unresolved-obligation state at stop time.

The ideal form is a product of finite typed deficit sets:

`D_t = (D_contract, D_challenges, D_requirements, D_truth, D_invariants)`

where each component is a finite set of typed objective-gap entries describing
what remains unresolved on that surface.

Why this is the right state:

- it matches the actual completion surfaces Cortex enforces in `SOUL.md:33-45`;
- it stays vector-like rather than collapsing different obligations into one
  scalar;
- it is consistent with the realization ledger's anti-aggregation rule in
  `docs/CORTEX_REALIZATION_MODEL.md:28-39` and
  `docs/CORTEX_REALIZATION_MODEL.md:93-99`;
- it is already partly present in the live objective-gap signature machinery in
  `cortex/stop_signals.py:58-96`.

The zero state is:

- `D_t = 0` when every component is empty and `nu(H_t) = completed`

That is enough. The kernel does not need a latent utility score.

### 4.5 Stop Signature `S_t`

`S_t` is the current stop-attempt signature extracted from evidence for bounded
memory update.

It is not itself unresolved deficit state and not itself verdict state.

### 4.6 Memory `M_t`

The controller is not memoryless. But the ideal memory layer should be minimal.

The smallest plausible persisted memory bundle is:

- prior deficit state `D_(t-1)`;
- identical-gap persistence count `k_(t-1)`;
- prior local-attempt signal `S_(t-1)` if loop-similarity support remains
  justified.

This is grounded in the live persisted signatures and counters in
`cortex/stop_runtime.py:251-263` and `cortex/stop_runtime.py:305-325`.

Anything beyond that needs a stronger justification than "it might be useful."

### 4.5 Change Relation `rho_t`

`rho_t` is the relation between the prior deficit state and the current one.

For nonzero deficits, the ideal minimal relation family is:

- `initial`
- `identical`
- `reduced`
- `expanded`
- `substituted`

This is already close to the live relation law in
`cortex/stop_signals.py:99-118`, except that the ideal target makes the role of
the deficit state explicit rather than leaving it implicit inside a broader
runtime object.

Why this relation family is enough:

- `identical` captures honest non-progress;
- `reduced` captures real improvement without requiring full completion;
- `expanded` captures newly introduced obligations;
- `substituted` captures change that is not pure reduction;
- anything coarser loses useful structure, and anything much richer risks
  premature formalism inflation before the state is minimal.

### 4.6 Control Action `a_t`

`a_t` is the bounded control output.

The ideal action set stays:

- `none`
- `repair`
- `reorient`
- `halt`

This matches the current live control law in `cortex/stop_policy.py:106-118`
and the runtime's identical-gap escalation path in
`cortex/stop_runtime.py:317-350`.

That finite action set is important. It keeps Cortex as completion-boundary
enforcement rather than planner supervision.

## 5. What The Ideal Kernel State Actually Is

The ideal kernel is not just one enum and not just the action set.

The irreducible state at stop time is best described as:

`X_t = (H_t, D_t, M_t)`

with:

- `H_t` as the hard-gate / boundary fact surface;
- `D_t` as the current explicit deficit state;
- `M_t` as the minimal persisted memory needed for bounded non-memoryless
  control.

This means the clean target is not "turn Cortex into a pure FSM."

It is:

- keep the control outputs finite;
- make the state explicit and smaller;
- derive as much terminal/control meaning as possible from `H_t`, `D_t`, and
  `M_t`, with `B_t = nu(H_t)`, instead of storing many overlapping projections.

That is why the right end state is closer to an extended finite-state
controller than to a plain finite-state machine.

The late-phase plan now makes one additional separation explicit:

- `E_t` as concrete evidence;
- `K_t = (H_t, D_t, M_t)` as canonical kernel state;
- `B_t = nu(H_t)` as derived verdict;
- `Sigma(...)` as canonical semantic claim surface;
- `Omega(C_t, E_t)` as humane and adapter-facing projection from semantic
  claims and evidence.

That execution plan is now recorded directly in
`docs/KERNEL_MATH_FINAL_CORE_PLAN.md`.
The corresponding formal objects, maps, and theorem candidates are now outlined
in `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`.

## 6. Hard Constraints Versus Legitimate Heuristics

The formalism should harden one separation:

- truth constraints are hard;
- support heuristics are secondary.

Hard constraints should continue to own:

- stop-contract failure;
- requirement/truth gate failure;
- invariant failure;
- strict challenge-gate failure when configured;
- truthful stuck as a terminal declaration on non-completion.

That is the actual law in `cortex/stop_policy.py:45-79`.

Heuristics may remain, but only as bounded support around the hard boundary:

- loop similarity in `cortex/stop_runtime.py:259-263`;
- graveyard similarity weighting in `cortex/graveyard.py:121-133`;
- retry budgets in `cortex/retry.py:15-21`.

Those heuristics may inform warnings, retry posture, or candidate later slices.
They should not become a back door that relaxes hard truth.

## 7. What This Formalism Rejects

This target rejects five tempting but wrong simplifications.

### 7.1 A Scalar Completion Score

The kernel should not reduce completion to one number.

The realization ledger already refuses composite scores because different rows
are distinct constructs, not one latent scalar
(`docs/CORTEX_REALIZATION_MODEL.md:28-39`,
`docs/CORTEX_REALIZATION_MODEL.md:93-99`).

The kernel should stay consistent with that epistemic posture by carrying an
explicit deficit vector rather than a reward or score.

### 7.2 A Plain Finite-State Machine

A pure FSM is too weak because the completion state is not only one of a few
labels. It includes typed unresolved obligations and minimal persistence.

What Cortex wants is finite control over explicit state, not a one-hot control
chart with hidden meaning pushed into prose.

### 7.3 A Learned Or Black-Box Truth Policy

Truth gates should stay auditable and deterministic. Learned scoring may be
useful for analysis later, but not as the authority for closure.

### 7.4 A Planner Shell

The ideal kernel does not become a command supervisor, task planner, or
multi-turn autonomous manager. That is explicitly outside the bounded product
shape in `docs/ALPHA_RELEASE_PLAN.md:531-548`.

### 7.5 A Theory Layer That Deletes Nothing

If a proposed abstraction does not make live fields, transports, or branches
disappear, it is not the right formalism for Cortex yet.

## 8. Deletion Pressure If This Model Is Right

This note does not itself remove code primitives. It does define where real
primitive-disappearance pressure should now land.

If this formalism is right, active pre-critique work should pressure-test and
remove from the live kernel:

- overlapping terminal/control summaries that are only compatibility
  projections rather than irreducible state;
- remaining boundary claim paths that still bypass one explicit canonical-claim
  carrier and force the returned boundary to spill meaning across separate
  transport instead of one explicit kernel boundary object;
- humane executive explanation and adapter-facing stop summaries that still
  carry more meaning than the explicit canonical claim carrier plus the
  surviving evidence boundary;
- remaining encoded outward gap-entry compatibility where typed deficit state is
  already canonical internally, especially `cortex/requirements.py:246-256`;
- reparsing or duplicated derivation paths that exist only because explicit
  kernel state is still distributed across local helpers instead of being
  carried honestly.

Operational-envelope evidence sits outside this object unless it changes it.
Subprocess startup, SQLite connection churn, git probing, bridge shelling, and
similar host/runtime costs are not part of `B_t`, `D_t`, or `M_t` by
themselves. Keep them visible as runtime evidence, but do not treat them as
kernel-math regressions unless they directly change verdict state, deficit
state, memory, or the bounded transition law.

This aligns with the two strongest remaining candidate families already named in
the current method and campaign docs:

- evidence / deficit representation
  (`docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md:474-498`);
- state / object-model structure
  (`docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md:500-520`).

The late-phase implication is now sharper:

- the first returned `kernel / evidence` split is already live;
- the first bounded `H_t` embodiment is now also live;
- the first bounded `rho` embodiment is now also live;
- the first bounded canonical-claim embodiment is now also live;
- future work should start from the true post-`C-S-50` boundary rather than
  pretending hard-fact, transition, bounded claim embodiment, or returned
  kernel-boundary compression is still
  pending;
- overlapping `R`/`C` summaries inside the returned claim carrier should no
  longer be treated as an open late-phase primitive once they are removed from
  `kernel.claims`;
- overlapping terminal/control summaries that are only compatibility
  projections should no longer be treated as an open claim-carrier primitive
  once `feedback_mode`, `terminate_session`, `proceed`, and `enforcement_pass`
  are derived from the smaller returned claim core instead of stored inside it;
- requirement/truth `gap_entries` stored as outward compatibility strings should
  no longer be treated as an internal evidence primitive once they are confined
  to response serialization, and canonical requirement deficits should no
  longer be reconstructed from helper/report fallback once explicit typed
  `RequirementAuditEvaluation.gap_entries` own that requirement-side deficit
  surface, and canonical truth deficits should no longer be reconstructed from
  report fallback once explicit typed `TruthClaimsEvaluation.gap_entries` own
  the truth-side deficit surface, and typed requirement/truth `gap_entries`
  should no longer be duplicated inside the nested post-run report mappings once
  outward compatibility is projected directly from the explicit typed evidence
  fields;
- outward claim-bearing stop fields should no longer be treated as independently
  assembled response/metadata semantics once they share one explicit projection
  from returned `kernel.claims` plus `kernel.transition`;
- once that shared projection is fixed by returned `kernel.claims` plus
  `kernel.transition`, changing only the surviving witness/report surfaces
  should no longer change the claim-bearing outward stop fields; only witness
  diagnostics, detail, or formatting should move;
- omission of returned optional `requirement_audit` / `truth_claims` carriers
  should also no longer change those claim-bearing outward stop fields when the
  returned `kernel.claims` and `kernel.transition` already match; only
  report/diagnostic witness compatibility should move;
- once the Gemini `AfterAgent` bridge-local retry context and Gemini-relevant
  stop/control surface are fixed, changing only warnings, repair targets,
  requirement/truth report detail, or stuck narrative detail should no longer
  change whether the bridge emits pass, deny, or `continue = false`; only
  reason/advisory witness wording should move;
- once the OpenAI assisted bridge's first-stop correction subset or final
  assisted terminal subset is fixed, changing only warnings, repair targets,
  objective-gap prose, diagnostic detail, or stuck narrative detail should no
  longer change whether the bridge triggers one bounded correction pass or
  which assisted terminal state it emits; only prompt/warning/detail witness
  wording should move;
- the honest shared control reading is now one smaller adapter control core at
  accepted completion, truthful stuck, terminal halt, and nonterminal
  correction pressure with shared `repair` / `reorient` stage preserved inside
  that nonterminal core;
- Gemini host retry/deny/stop mechanics and OpenAI assisted
  `correction_triggered / turn_attempt_count / assisted_terminal_state` should
  now be treated as runtime-specific residue over that shared core rather than
  as a second kernel-owned control layer;
- OpenAI assisted `bounded_incomplete` remains runtime-specific residue, not a
  new shared core class;
- post-transition canonical-claim derivation should no longer be treated as an
  evidence-sensitive primitive once `run(...)` and `canonical_claims(...)`
  share one explicit verdict helper over returned hard facts plus transition and
  focused tests show altered evidence/deficit bundles leave claims fixed when
  those kernel inputs match;
- post-run returned requirement/truth evidence should no longer be treated as a
  live evaluation-object primitive once only the surviving report/warning
  witness surface remains inside `StopPathEvidence` and the dead
  `RequirementAuditEvaluation` / `TruthClaimsEvaluation` scaffolding no longer
  crosses the returned boundary;
- post-run returned invariant evidence should no longer be treated as a live
  compatibility-object primitive once only the surviving invariant
  result/diagnostic witness surface remains inside `StopPathEvidence` and the
  dead `configured_paths`, `ok`, `had_errors`, and `recommend_revert`
  compatibility scaffold no longer crosses the returned boundary;
- post-run returned challenge evidence should no longer be treated as a live
  canonical-deficit transport primitive once only the surviving
  category/result/diagnostic warning witness surface remains inside
  `StopPathEvidence` and outward `challenge_report.gap_entries` compatibility is
  derived from canonical challenge deficits only at the projection edge;
- post-run returned challenge evidence should no longer transport derived
  summary fields (`missing_categories`, `unverified_categories`,
  `uncheckable_categories`, `ok`) once those can be projected from surviving
  challenge results plus explicit hard facts only at the outward boundary;
- post-run returned requirement/truth evidence should no longer cross the
  boundary as empty shells once no surviving report/warning witness surface
  remains; in that case the carrier should be absent and outward
  `requirement_audit_report` / `truth_claims_report` compatibility should stay
  `None` only at projection time;
- post-run returned evidence should no longer cross the boundary as an empty
  top-level `StopPathEvidence` envelope once no surviving challenge,
  invariant, requirement, or truth witness carrier remains; in that case
  `StopPathOutcome.evidence` should be absent and outward repair/report
  projections should behave exactly as if each internal carrier were `None`;
- report-present challenge category witnesses should no longer be allowed to
  erase canonical challenge deficits merely because typed challenge
  `gap_entries` are absent; the category-level missing/unverified/uncheckable
  witness surface must still induce canonical challenge entries in `alpha_c(E)`;
- report-present typed requirement/truth deficit witnesses should no longer be
  allowed to disappear from `alpha_c(E)` merely because the parallel
  `details`/`gap_entries` helper transport is absent when the typed internal
  report still carries the surviving deficit witness surface;
- contract canonical deficits should be fixed only by typed structured-stop
  facts, and warnings/diagnostic prose should not create or erase them;
- invariant canonical deficits should be fixed only by typed invariant result
  state (`fail -> failed`, `error -> execution_failed`, `missing ->
  missing_path`), and diagnostics prose alone should not induce them;
- the live stop runtime should not need a synthetic `unknown_stop_failure`
  branch once the current non-`completed`, non-`stuck` verdict producers each
  already induce canonical deficits directly from typed kernel-owned
  witnesses;
- the current `failed_requirements` family should already be complete at the
  live boundary: requirement-audit gap, requirement-audit missing when
  required, and truth-claims gap should each induce canonical deficits
  directly rather than depending on post-`alpha_c(E)` repair;
- the strict `missing_challenge_coverage` family should also already be
  complete at the live boundary: missing challenge coverage and the current
  invalid-shape sibling case should each induce canonical challenge deficits
  directly rather than depending on post-`alpha_c(E)` repair;
- bounded `rho / pi` should already be insensitive to prior stop-attempt
  signature once prior gap memory and the current gap state match; any changed
  prior stop signature should affect outward loop diagnostics only, not
  transition residue or bounded control posture, including reduced-gap and
  completed/stuck reset branches of the bounded memory update;
- that same bounded invariance should also already cover the `expanded` and
  `substituted` branches of the embodied memory update rather than stopping at
  reduced/reset only;
- the current embodied `pi` law in `cortex/stop_policy.py` should also already
  be explicit over declared policy inputs `c`, hard facts `H`, and bounded
  stage flags across the current verdict/control family, without depending on
  hidden history;
- returned `stop_stage` should no longer be treated as irreducible claim-carrier
  state once it is derived only from returned `session_status` plus explicit
  transition state at the shared projection boundary;
- if a candidate cannot make the remaining `K_t` / `O_t` story more
  explicit without widening scope, it should lose to a stronger compression or
  proof obligation rather than win by default.

## 9. How To Use This Note

Use this note as a filter for active kernel-first pre-critique work.

A future slice wins only if:

- it preserves the hard boundary law;
- it preserves the bounded action set;
- it makes one live primitive disappear;
- it moves the code toward explicit `H_t`, `D_t`, or `M_t` rather than adding a
  parallel abstraction;
- it makes humane/external explanation more visibly project from canonical
  kernel state rather than adding another hidden state carrier;
- it stays small enough that a reviewer can explain the gain in one pass.

A future slice loses if:

- it adds a score, utility, or benchmark layer;
- it widens Cortex into a planner or supervisor;
- it claims more elegance than the code has earned;
- it treats host-envelope noise as kernel-math truth without showing a change
  in `H_t`, `D_t`, `M_t`, or the bounded transition law;
- it leaves all the current live primitives in place and only adds terminology.

That is the bounded target state for the current pre-critique kernel program.
