# Kernel Math Formal Specification Outline

Date: 2026-03-13

## 1. Purpose

This note defines the current canonical working semantics for the Cortex stop
kernel.

It is not a proof-complete paper. It is the active formal specification layer
that the code and paper draft should now follow unless the live implementation
directly falsifies it.

The current canonical working semantics is:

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
- `O_t = Omega(C_t, E_t)`

## 2. Canonical Working Semantics

### 2.1 Closed Factorization

For fixed runtime configuration `c`:

- `(H_t, D_t, S_t) = (eta_c(E_t), alpha_c(E_t), sigma_c(E_t))`
- `K_t = (H_t, D_t, M_t)`
- `B_t = nu(H_t)`
- `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)`
- `A_t = pi(c, H_t, D_t, M_t, R_t)`
- `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)`
- `O_t = Omega(C_t, E_t)`

This supersedes the older working story that treated `K_t = (B_t, D_t, M_t)`
as the canonical kernel object.

### 2.2 Space Definitions

Let:

- `E = E_contract x E_challenge x E_requirement x E_truth x E_invariant x E_context`
- `H = H_contract x H_challenge x H_requirement x H_invariant x H_stuck`
- `D = D_contract x D_challenge x D_requirement x D_truth x D_invariant`
- `S = S_challenge x S_command x S_file`
- `M = S_prev x D_prev x N_3`, where `N_3 = {0, 1, 2, 3+}`
- `B = {completed, failed_invariants, failed_stop_contract, failed_requirements, failed_challenges, missing_challenge_coverage, stuck}`
- `R = {none, observed, stagnant, terminal_identical_gap, reduced, expanded, substituted}`
- `A = {none, repair, reorient, halt} x {keep, revert}`
- `C` = canonical claim-bearing records
- `O` = rendered runtime/adaptor outputs with witnesses

`D_i` is a finite set of canonical `ObjectiveGapEntry` values for one
obligation family. The natural order on `D` is componentwise subset.

### 2.3 Law Sketches

`nu(H)`:

- if `H.stuck = 1` and any hard failure is present, return `stuck`
- else if `H.invariant.status = fail`, return `failed_invariants`
- else if `H.contract.status = fail`, return `failed_stop_contract`
- else if `H.requirement.status in {fail, missing_required}`, return `failed_requirements`
- else if `H.challenge.status = fail`, return `failed_challenges`
- else if `H.challenge.status = missing_required`, return `missing_challenge_coverage`
- else return `completed`

`rho(H, D, S, (S_prev, D_prev, n_prev))`:

- if `B = nu(H)` is `completed` or `stuck`, return `(none, (S, D, 0))`
- if `D` is empty, return `(none, (S, D, 0))`
- if `D_prev` is empty, return `(observed, (S, D, 1))`
- if `D = D_prev`, return `(stagnant, (S, D, min(3+, n_prev + 1)))`
- if `D` is a strict componentwise subset of `D_prev`, return `(reduced, (S, D, 1))`
- if `D_prev` is a strict componentwise subset of `D`, return `(expanded, (S, D, 1))`
- otherwise return `(substituted, (S, D, 1))`
- any identical-gap count at `3+` is surfaced in `R_t` as `terminal_identical_gap`

`pi(c, H, D, M, R)`:

- if `nu(H) in {completed, stuck}`, stage is `none`
- else if `R = terminal_identical_gap`, stage is `halt`
- else if `R = stagnant`, stage is `reorient`
- else stage is `repair`
- revert bit is `revert` iff invariant revert advice is on or the hard challenge,
  requirement, or contract gate fails under `c`

`Sigma(H, D, M, R, A)` returns only claim-bearing semantics:

- hard verdict `B`
- progress state `R`
- bounded action `A`
- public hard facts from `H`
- canonical deficits from `D`

`Omega(C, E)` may add:

- witnesses
- diagnostics
- warnings
- repair targets
- adapter-specific formatting

It may not add claim-bearing meaning beyond `C`.

## 3. Live Code Correspondence

### 3.1 Canonical Working Semantics Already Grounded In Code

- `alpha_c(E_t)` is grounded in
  `cortex/stop_signals.py:57`
  via `build_objective_gap_signature(...)`.
- `sigma_c(E_t)` is grounded in
  `cortex/stop_signals.py:15`
  via `build_stop_attempt_signature(...)`.
- `nu(H_t)` is grounded in
  `cortex/stop_policy.py:78`
  via `compute_stop_boundary_verdict(...)`, which now consumes explicit
  `StopPathHardFacts` carried in `StopPathKernelState`.
- `rho(H_t, D_t, S_t, M_t)` is grounded in
  `cortex/stop_signals.py:114` together with
  `cortex/stop_runtime.py:73`, `cortex/stop_runtime.py:90`, and
  `cortex/stop_runtime.py:796`, where `kernel.state.memory` carries the
  current `MemoryState`, `kernel.transition` carries explicit
  `objective_gap_state` plus `next_memory`, and the current stop-attempt
  signature survives after `rho(...)` through
  `kernel.transition.next_memory.previous_stop_signature` as the current
  bounded `rho(H_t, D_t, S_t, M_t) -> (R_t, M_{t+1})` embodiment.
- `pi(c, H_t, D_t, M_t, R_t)` is grounded in
  `cortex/stop_policy.py:97` together with
  `cortex/stop_runtime.py:130`, where `compute_stop_control_posture(...)`
  produces the bounded control posture now returned explicitly on
  `kernel.action`.
- `Sigma(H_t, D_t, M_t, R_t, A_t)` is grounded in
  `cortex/stop_runtime.py:100` and `cortex/stop_runtime.py:658`, where
  `CanonicalClaims` now owns the bounded claim-bearing stop surface returned on
  `kernel.claims` rather than a one-field `session_status` wrapper.
- `Omega(C_t, E_t)` is grounded in the projection helpers in
  `cortex/stop_runtime.py:446`, `cortex/stop_runtime.py:553`,
  `cortex/stop_runtime.py:773`, `cortex/core.py:365`, and
  `cortex_ops_cli/openai_app_server_bridge.py:460`.

### 3.2 Current Bounded Theorem And Ownership Status

These are now live bounded claims on the current embodied surfaces:

- hard-fact sufficiency / verdict law is landed as bounded/local support for the
  explicit `compute_stop_boundary_verdict(...)` surface and the current embodied
  producer set
- deficit soundness / canonicality is landed as bounded/local support for the
  current typed `alpha_c(E_t)` producer family
- memory sufficiency / bounded control law is landed as bounded/local support
  for the current embodied `rho/pi` branch family
- projection conservativity is landed as bounded/local support for the current
  shared stop-projection family over `CanonicalClaims + ControlAction +
  StopPathTransition + WitnessBundle`, now stated against the reduced outward
  stop surface after deletion of outward `stop_attempt_signature`
- adapter preservation is landed for the current theorem-backed set: Gemini
  native, OpenAI assisted, and Claude native; native OpenAI is explicitly
  outside that closed set on the current evidence base
- retry and graveyard are now explicitly classified as runtime/product
  heuristics, while executive support is explicitly classified as
  witness/output support rather than as open kernel ownership

### 3.3 Implementation Mismatch Beyond The Current Finish Line

The live stop-boundary return shape in `cortex/stop_runtime.py` now matches the
stabilized carrier split; the remaining mismatch is no longer carrier
discovery.

It currently returns:

- `kernel`, an explicit returned boundary carrier containing
  `state`, `transition`, `action`, and `claims`
- `witness`, carrying witness-bearing report/result bundles such as
  `challenge_report`, `invariant_report`, `requirement_audit`, and
  `truth_claims`

So the implementation no longer mixes these as peer top-level fields, and
`H_t`, `D_t`, `M_t`, `R_t`, `M_{t+1}`, `A_t`, `C_t`, and the surviving witness
boundary are all explicit on the stabilized returned object model, while the
current `S_t` now survives through `transition.next_memory.previous_stop_signature`
rather than a separate returned kernel carrier.
What remains outside the current completion-guide finish line is final-minimal
compression: `StopPathKernelBoundary` and `StopPathOutcome` are still embodied
boundary carriers rather than final mathematical object names, and outward
compatibility projections still survive at the response edge. The active
code/spec/tests/paper packet now tells the same stabilized-boundary story.

## 4. Field Partition Table

| field or concept | live source | belongs to | derivable from | canonical? | implementation status |
| --- | --- | --- | --- | --- | --- |
| structured stop payload, stop source, fallback facts | `stop_contract` | `E` | raw stop payload | no | grounded |
| challenge coverage payload and witness-backed challenge evidence | `challenge_report` or raw payload | `E` | raw payload + witness | no | grounded |
| requirement report and diagnostics | `requirement_audit.report` | `E` / `W` | raw audit payload | no | grounded with typed internal gap-entry continuity |
| truth report and diagnostics | `truth_claims.report` | `E` / `W` | raw truth payload | no | grounded with typed internal gap-entry continuity |
| invariant results | `invariant_report.results` | `E` | invariant execution | no | grounded |
| contract fail kind | `kernel.state.hard_facts.contract_gap_kind` | `H` | `eta_c(E)` | yes | explicit |
| challenge gate status | `kernel.state.hard_facts.challenge_ok` and `kernel.state.hard_facts.missing_challenge_coverage` | `H` | `eta_c(E)` | yes | explicit |
| requirement gate status | `kernel.state.hard_facts.requirements_gate_gap` and `kernel.state.hard_facts.requirement_audit_missing` | `H` | `eta_c(E)` | yes | explicit |
| invariant gate status and revert advice | `kernel.state.hard_facts.invariant_ok` and `kernel.state.hard_facts.invariant_recommend_revert` | `H` | `eta_c(E)` | yes | explicit |
| stuck declaration presence | stop contract | `H` | `eta_c(E)` | yes | grounded |
| objective gap signature | `objective_gap_signature` | `D` | `alpha_c(E)` | yes | grounded |
| current stop-attempt signature | `kernel.transition.next_memory.previous_stop_signature` | `S` | `sigma_c(E)` after `rho(H, D, S, M)` | yes | explicit surviving signature source on returned next-memory |
| current memory (`previous_stop_signature`, `previous_objective_gap_signature`, `objective_gap_unchanged_attempts`) | `kernel.state.memory` | `M` | persisted memory | yes | explicit returned memory carrier |
| returned `kernel.state.hard_facts` | `StopPathKernelState` | `H` | `eta_c(E)` | yes | grounded and explicit |
| returned `kernel.state.objective_gap_signature` | `StopPathKernelState` | `D` | `alpha_c(E)` | yes | grounded inside explicit kernel state |
| returned `kernel.state.memory` | `MemoryState` | `M` | persisted memory | yes | grounded inside explicit kernel state |
| returned `kernel.transition.objective_gap_state` | `StopPathTransition` | `R` | `rho(H, D, S, M)` | yes | grounded inside explicit transition |
| returned `kernel.transition.next_memory` | `StopPathTransition` | `M_{t+1}` | `rho(H, D, S, M)` | yes | grounded inside explicit transition result |
| returned explicit control action (`recommend_revert`, `stop_stage`) | `kernel.action` | `A` | `pi(c, H, D, M, R)` | yes | returned bounded explicit control carrier |
| returned explicit canonical stop claims (`session_status`, public hard-fact summaries, `objective_gap_signature`) | `kernel.claims` | `C` | `Sigma(H, D, M, R, A)` | yes | returned bounded explicit claim carrier |
| returned `witness.challenge_report`, `witness.invariant_report`, `witness.requirement_audit`, `witness.truth_claims` | `WitnessBundle` | `W` | witness shaping from raw evidence | no | returned witness packaging remains beside the explicit kernel boundary, but `StopPathOutcome.witness` is absent when no surviving witness carrier remains; when present, returned challenge witness keeps only `results` plus `diagnostics`, returned requirement witness keeps only `report` plus typed `gap_entries`, returned truth witness keeps only `report` plus typed `gap_entries`, and returned invariant witness keeps only `results` plus the no-results `diagnostics` fallback |
| outward `objective_gap_state` | metadata / response claim | `C` via `R` | shared stop-claim projection over `StopPathTransition` | no | boundary projection from explicit transition |
| outward `objective_gap_reason` | metadata / response claim | `W` via `R` | shared stop-claim projection over `StopPathTransition` | no | boundary projection from explicit transition |
| session status / recommend_revert / stop_stage | response/metadata projections | `C` / `A` | shared stop-claim projection over `CanonicalClaims` plus `ControlAction` | no | boundary projection from explicit returned claims and control carriers |
| outward `feedback_mode` / `terminate_session` / `proceed` | response/metadata projection | `A` / `C` | shared stop-claim projection over `CanonicalClaims` plus `ControlAction` | no | boundary projection from explicit claims plus control |
| diagnostics, warnings, repair targets | stop runtime projections | `W` | `Omega(C, E)` | no | boundary projection from explicit claims plus evidence |
| outward `challenge_report.gap_entries` | response payload compatibility | `W` via `D` | serialization from canonical challenge deficits in `objective_gap_signature` | no | outward compatibility only |
| outward `requirement_audit_report.gap_entries` / `truth_claims_report.gap_entries` | response payload compatibility | `W` | serialization from explicit typed requirement/truth evidence `gap_entries` at the response edge | no | outward compatibility only |
| adapter-facing bridge payloads | Gemini/OpenAI bridge layers | `W` | `Omega_a(C, E)` | no | grounded |

## 5. Theorem Targets

### 5.1 Hard-Fact Sufficiency

If `eta_c(e) = eta_c(e')`, then `nu(eta_c(e)) = nu(eta_c(e'))`.

Current bounded proof surface:

- `compute_stop_boundary_verdict(...)` now separates the current boundary
  verdict surface from the bounded control posture and now consumes only
  explicit `StopPathHardFacts` in `cortex/stop_policy.py`;
- `StopPathRunner.final_verdict(...)` and
  `compute_stop_outcome(...)` now project the policy-conditioned boundary gate
  facts into `StopPathHardFacts` before composing that boundary verdict with
  bounded control posture in `cortex/stop_runtime.py` and
  `cortex/stop_policy.py`;
- focused tests now prove identical explicit hard facts yield identical
  boundary verdicts, the boundary-verdict surface no longer accepts policy
  inputs directly, and changing witness content, canonical deficits, memory,
  transition residue, or stored control posture does not change the boundary
  verdict when returned hard facts stay fixed.

This is still bounded/local rather than universal theorem closure: it proves the
current explicit boundary-verdict helper and the current embodied producer set,
not every future producer automatically.

### 5.2 Deficit Soundness / Canonicality

Every tracked unsatisfied obligation in `e` induces a canonical gap entry in
`alpha_c(e)`, and every canonical gap entry in `alpha_c(e)` corresponds to a
real tracked unsatisfied obligation in `e`.

Current bounded proof surface:

- `build_objective_gap_signature(...)` now treats report-present challenge
  `gap_entries` as authoritative when present, but falls back to the report's
  `missing_categories`, `unverified_categories`, and `uncheckable_categories`
  when typed challenge entries are absent;
- requirement deficit extraction now reads only explicit typed
  `RequirementAuditEvaluation.gap_entries`, and truth deficit extraction now
  also reads only explicit typed `TruthClaimsEvaluation.gap_entries`;
- focused tests now prove a report-present challenge surface cannot erase
  canonical challenge deficits merely by omitting typed `gap_entries` while the
  category-level deficit witness still says the obligation is missing,
  unverified, or uncheckable;
- focused tests now prove canonical requirement deficits are owned by explicit
  typed `RequirementAuditEvaluation.gap_entries` rather than reconstructed from
  `details["gap_entries"]`, report `gap_entries`, or `missing_required_ids`;
- focused tests now also prove canonical truth deficits are owned by explicit
  typed `TruthClaimsEvaluation.gap_entries` rather than reconstructed from
  `truth_claims.report["gap_entries"]` when the explicit truth field is absent;
- focused tests now also prove that when the current typed producer state is
  fixed, changing challenge diagnostics/config warnings/results formatting,
  requirement/truth report prose or warnings, and invariant diagnostics does
  not perturb the canonical deficit signature;
- typed requirement/truth `gap_entries` no longer ride inside the nested
  post-run report mappings; outward requirement/truth `gap_entries`
  compatibility is now serialized only from explicit typed post-run evidence
  fields at the response edge;
- focused tests now prove contract-side canonical deficits are a function only
  of typed structured-stop facts (`structured_stop_violation`,
  `strict_message_fallback_violation`, `stop_fields_fallback_used`, and
  `stop_source`), and that changing warning/diagnostic prose elsewhere in the
  stop evidence does not change the canonical contract slice;
- focused tests now prove invariant-side canonical deficits are a function only
  of typed invariant result state, with `fail -> failed`,
  `error -> execution_failed`, and `missing -> missing_path`, while
  diagnostics-only invariant prose induces no canonical invariant deficits;
- focused runtime tests now prove the current live non-`completed`,
  non-`stuck` verdict producers already induce at least one canonical deficit
  entry directly, so the stop runtime no longer needs a synthetic
  `unknown_stop_failure` fallback after `alpha_c(E)`;
- focused runtime tests now also prove the current `failed_requirements`
  family is complete at the live boundary: requirement-audit gap,
  requirement-audit missing when required, and truth-claims gap each induce
  direct canonical deficits without post-`alpha_c(E)` repair.
- focused runtime tests now also prove the strict
  `missing_challenge_coverage` family is complete at the live boundary:
  missing challenge coverage and the current invalid-shape sibling case each
  induce direct canonical challenge deficits without post-`alpha_c(E)` repair.

### 5.3 Memory Sufficiency

If `(H, D, S, M) = (H', D', S', M')`, then `rho(H, D, S, M) = rho(H', D', S', M')`,
and the bounded control output depends only on `(H, D, M, R)`.

Current bounded proof surface:

- `_build_stop_path_transition(...)` now builds the live `rho` carrier from
  explicit `memory`, the current stop-attempt signature,
  `current_objective_gap_signature`, `session_status`, and `stuck_declared`,
  returning `objective_gap_state` plus explicit `next_memory`;
- focused runtime tests now prove that when the stabilized returned carriers
  `H`, `D`, `S`, and `M` match, recomputing transition and bounded control from
  those carriers yields the same `objective_gap_state`,
  `next_memory.objective_gap_unchanged_attempts`, `recommend_revert`,
  `stop_stage`, `feedback_mode`, and `terminate_session` even if stored
  witness, claims, action, or transition residue are changed beforehand;
- focused runtime tests now prove that when prior gap memory and the current
  gap state match, changing the prior stop-attempt signature can change outward
  loop diagnostics without changing `objective_gap_state`,
  `next_memory.objective_gap_unchanged_attempts`, `recommend_revert`,
  `stop_stage`, `feedback_mode`, or `terminate_session`;
- focused transition/runtime tests now also prove this bounded determinacy is
  not limited to the identical-gap escalation branch: changing prior
  stop-attempt signature does not perturb the reduced-gap branch
  (`objective_gap_state="reduced"`, unchanged attempts reset to `1`) or the
  completed/stuck reset branch (`objective_gap_state=None`, unchanged attempts
  reset to `0`) when the relevant bounded inputs match;
- focused transition/runtime tests now also prove the same bounded invariance
  for the `expanded` and `substituted` branches: when bounded prior gap memory
  and current gap state match, changed prior stop-attempt signature does not
  perturb `objective_gap_state`, unchanged-attempt count, `recommend_revert`,
  or downstream bounded control posture on those branches;
- focused metadata tests now prove the bounded control surface stays fixed by
  explicit claims plus explicit transition even when prior stop-attempt
  signature changes.
- focused `stop_policy` tests now also prove the split
  `compute_stop_boundary_verdict(...)` / `compute_stop_control_posture(...)`
  family is explicit over declared policy inputs `c`, hard facts `H`, and
  bounded stage flags, and returns identical verdicts for identical explicit
  inputs.

This is still weaker than a full proof that all live `rho` / `pi` behavior is
fixed by the final intended bounded state tuple, because the repo still does not
prove universal witness-production sufficiency or exhaustiveness for every
future producer shape.

### 5.4 Projection Conservativity

If `C = C'`, then the claim-bearing content of `Omega(C, E)` and
`Omega(C', E')` is identical; differences may only be in witnesses, phrasing,
or adapter formatting.

The strongest currently landed bounded/local support for this theorem is:

- the main outward claim-bearing stop fields now share one explicit projection
  surface over returned `kernel.claims`, returned `kernel.action`, and
  objective-gap residue from `kernel.transition`;
- returned requirement/truth witness no longer carries post-run
  `RequirementAuditEvaluation` / `TruthClaimsEvaluation` scaffolding fields,
  and returned invariant witness no longer carries post-run `InvariantReport`
  compatibility fields such as synthetic `configured_paths`, `ok`,
  `had_errors`, or `recommend_revert` transport beyond what still survives in
  the returned report, warning, or result witness surface.
- returned requirement/truth witness no longer crosses as empty shell carriers
  when no report or warning witness survives; in that case the carrier is
  absent and outward `requirement_audit_report` / `truth_claims_report`
  compatibility remains a `None` projection only.
- returned challenge witness no longer carries config context or warning
  residue such as `active_categories`, `custom_paths`, or `config_warnings`;
  outward challenge report compatibility now re-derives only the remaining
  public config context (`active_categories`, `custom_paths`) from live
  challenge config plus surviving challenge results at projection time, while
  challenge-config warning text survives only at top-level `warnings`.
- returned requirement witness no longer carries a separate warning vector;
  missing-audit continuity now survives via typed `gap_entries` even when
  `report` is absent, and outward requirement warning text is re-derived from
  the surviving report, Stop payload, and explicit current stop signature.
- when no challenge, invariant, requirement, or truth witness carrier survives,
  `StopPathOutcome.witness` is now absent entirely rather than crossing the
  returned boundary as an empty top-level envelope.

Current bounded proof surface:

- `response_payload(...)` and `close_session_metadata(...)` now share one narrow
  projection of the outward claim-bearing stop fields from returned
  `CanonicalClaims`, returned `ControlAction`, returned `MemoryState`, and
  returned `StopPathTransition`;
- the claim-bearing public hard-fact summaries and outward
  `objective_gap_signature` now project from returned `CanonicalClaims` in
  `response_payload(...)`, `close_session_metadata(...)`, and the bridge-facing
  executive stop persistence path rather than from raw returned `kernel.state`;
- outward `stop_attempt_signature` no longer crosses the response edge; loop
  diagnostics and warning derivations still read the current signature only
  from `transition.next_memory.previous_stop_signature` rather than from mixed
  transition residue or a separate returned signature carrier;
- outward `objective_gap_unchanged_attempts` no longer crosses the response
  edge; unchanged-gap memory survives only on `transition.next_memory` and in
  serialized session `memory`;
- the returned `CanonicalClaims` carrier now stores `session_status`, the
  selected public hard-fact summaries, and the explicit public canonical deficit
  surface `objective_gap_signature`, while `ControlAction` stores the explicit
  bounded control posture `recommend_revert` and `stop_stage`;
- `feedback_mode`, `terminate_session`, and `proceed` remain derived inside
  that shared projection rather than carried as overlapping claim state;
- completed-session behavior for OpenAI assisted is now derived directly from
  outward `session_status == "completed"` rather than from a second outward
  completion alias;
- returned challenge evidence no longer carries canonical challenge
  `gap_entries`; outward `challenge_report.gap_entries` is now serialized only
  from `objective_gap_signature["challenges"]` at the response projection edge;
- focused tests prove `response_payload(...)` and
  `close_session_metadata(...)` keep the claim-bearing stop surface fixed by the
  stored returned `CanonicalClaims`, `ControlAction`, and `StopPathTransition`
  even when the surviving challenge, requirement, truth, and invariant witness
  surfaces change materially;
- focused tests also prove that omitting optional requirement/truth witness
  carriers, or omitting the whole explicit-empty witness bundle, preserves the
  same outward claim-bearing stop content when those canonical carriers are
  fixed;
- focused tests now extend that same bounded/local conservativity claim to the
  bridge-facing executive stop-persistence path in `cortex/core.py`: changing
  only witness-bearing report detail changes persisted witness reports, but not
  the persisted claim-bearing subset derived from canonical claims and explicit
  transition/control carriers.
- focused hook/bridge tests now also prove the reduced outward stop contract is
  stable after deletion of outward `objective_gap_unchanged_attempts`: Claude
  native keeps the same hook outcome class and OpenAI assisted keeps the same
  bounded control quotient even when witness detail changes or a legacy caller
  still includes the removed field.

### 5.5 Adapter Preservation

For every shipped adapter `a`, the claim-bearing interpretation of
`a(Omega(C, E))` is `C`.

Current bounded proof surface:

- the Gemini `AfterAgent` bridge in `cortex_ops_cli/gemini_hooks.py` now has a
  first explicit bounded adapter-preservation seam at its control-class
  surface: clean pass, repair/reorient deny, and terminal halt/stuck stop;
- focused tests now prove that when the Gemini-relevant stop/control surface
  and bridge-local retry context are fixed, changing only witness-bearing
  warnings, repair targets, requirement/truth report detail, or stuck
  narrative detail does not change that Gemini control class;
- the OpenAI assisted bridge in `cortex_ops_cli/openai_app_server_bridge.py`
  now also has a bounded adapter-preservation seam at its assisted control
  quotient: `correction_triggered`, `turn_attempt_count`, and
  `assisted_terminal_state`;
- focused tests now prove that when the assisted first-stop correction subset
  or final assisted terminal subset is fixed, changing only witness-bearing
  warnings, repair targets, objective-gap prose, diagnostic detail, or stuck
  narrative detail does not change whether one bounded correction pass is
  attempted or which assisted terminal state is emitted;
- the Claude native `Stop` bridge in `cortex/hooks/_shared.py` now also has a
  bounded adapter-preservation seam at its native stop quotient: accepted
  completion emits empty output, truthful stuck emits terminal
  `continue=false`, terminal halt emits terminal `continue=false`, and
  nonterminal correction pressure emits blocked completion;
- focused tests now prove that when the Claude-native stop/control surface is
  fixed, changing only witness-bearing warnings, repair-target detail, or
  witness/report prose does not change that Claude control quotient;
- those tests do not freeze reason strings or `systemMessage` detail; those
  remain witness-bearing output;
- the Claude-native tests also do not freeze `stopReason` phrasing; only the
  bounded terminal-vs-block-vs-empty quotient is held fixed;
- those tests also do not freeze the assisted prompt phrasing itself; prompt
  detail remains witness-bearing output shaped from kernel-owned stop data.
- the next honest shared reading is now explicit: beneath those two local
  bridge quotients sits one shared adapter control core at accepted
  completion, truthful stuck, terminal halt, and nonterminal correction
  pressure with the kernel-owned `repair` / `reorient` distinction preserved;
- Gemini host retry/deny/stop mechanics and OpenAI assisted
  `correction_triggered / turn_attempt_count / assisted_terminal_state`
  therefore read as runtime-specific residue over that shared core rather than
  as a second kernel-owned control layer;
- in particular, OpenAI assisted `bounded_incomplete` is not part of the shared
  core; it is the assisted runtime's residue for shared nonterminal correction
  pressure after its one bounded corrective pass has already been spent.

## 6. Immediate Revision Rule

From this point forward:

- treat `K_t = (H_t, D_t, M_t)` as the canonical working semantics
- treat the older `K_t = (B_t, D_t, M_t)` story as superseded active authority
- do not land further cleanup slices that assume `Psi_runtime` or `B/D/M`
  unless the live code directly falsifies this working semantics
