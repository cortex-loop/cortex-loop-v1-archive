# Kernel Completion Master Guide

Status: landed closed completion authority for the kernel-completion campaign;
later follow-on work is governed separately by landed closed follow-on programs
or a future explicit authority program
Date: 2026-03-13
Scope: finish the Cortex stop kernel so the live code materially embodies the `H/D/S/M/R/A/C/O` math with minimal residual transport  
Non-goals: release work, adapter feature expansion by momentum, neural-executive extensions (`U_t`, `V_t`, identity/social layers), or architecture theater before kernel ontology closure

This guide sets completion-phase seam selection and definition of done.
Use it with the still-active kernel-program surfaces below:

- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_MASTER_PLAN.md`

## Status Board

- Phase 0 — Freeze the authority stack: landed
- Phase 1 — Make `A_t` first-class: landed
- Phase 2 — Make `S_t` and `M_t` first-class: landed
- Phase 3 — Make `C_t` explicit: landed
- Phase 4 — Reduce the evidence boundary to a witness boundary: landed
- Phase 5 — Re-close Gap 1–3 on the stabilized object model: landed
- Phase 6 — Close Gap 4 globally: landed
- Phase 7 — Audit heuristic support: landed
- Phase 8 — Unify code, spec, tests, and paper: landed

---

## 1. Prime Directive

Finish the kernel’s ontology before adding its “mind.”

The governing target is still:

- `(H_t, D_t, S_t) = (eta_c(E_t), alpha_c(E_t), sigma_c(E_t))`
- `K_t = (H_t, D_t, M_t)`
- `B_t = nu(H_t)`
- `(R_t, M_{t+1}) = rho(H_t, D_t, S_t, M_t)`
- `A_t = pi(c, H_t, D_t, M_t, R_t)`
- `C_t = Sigma(H_t, D_t, M_t, R_t, A_t)`
- `O_t = Omega(C_t, E_t)`

Every surviving field must belong to exactly one of:

- `H`
- `D`
- `S`
- `M`
- `R`
- `A`
- `C`
- `E`
- `W/O`

or be deleted. 

---

## 2. What This Guide Changes

This guide accepts one core claim from the prior plan:

- **`A_t` extraction is the first mandatory move.**

But it rejects three shortcuts:

1. treating the kernel as “mostly solved” once `recommend_revert` leaves `claims`;
2. treating “remove the evidence envelope” as the next move when the empty envelope is already gone and the real unresolved issue is witness-only ownership;
3. closing Gap 4 before the stabilized kernel object has re-earned Gap 1–3 on its new object model. 

This guide therefore adds four required completion moves beyond the prior plan:

- first-class `M_t`
- explicit separation of `S_t` from `R_t`
- explicit `C_t`
- theorem rebase before adapter global closure

---

## 3. Current Truth Boundary

The live system already returns an explicit boundary:

- `StopPathOutcome(kernel, witness)`
- `kernel = StopPathKernelBoundary(state, transition, action, claims)`
- `state = (hard_facts, objective_gap_signature, memory)`
- `memory = MemoryState(previous_stop_signature, previous_objective_gap_signature, objective_gap_unchanged_attempts)`
- `transition = (objective_gap_state, next_memory)`
- `action = (recommend_revert, stop_stage)`
- `claims = CanonicalClaims(session_status, contract_gap_kind, challenge_ok, challenge_coverage_missing, invariant_ok, requirements_gate_gap, requirement_audit_missing, stuck_declared, objective_gap_signature)`
- `witness = WitnessBundle(challenge_report, invariant_report, requirement_audit, truth_claims) | None`

This is real progress, and the current guide finish line is now earned. The
returned boundary now owns bounded revert posture and stop stage inside an
explicit `A_t` carrier, Gap 1–4 are closed on the stabilized object model for
the current theorem-backed set, and the implementation dossier, math status
dossier, formal spec, and paper now tell the same bounded boundary story.

The surviving "not final-minimal" pressure is real, but it sits outside this
guide finish line. Final-minimal compression and later elegance critique remain
future work, not open kernel-completion blockers. Later follow-on work was
governed separately in `docs/POST_GUIDE_S_TIER_ELEGANCE_PROGRAM.md` and then
`docs/S_TIER_FINAL_POLISH_PROGRAM.md`; both are now landed and closed.

---

## 4. Target End-State Object Model

The code should converge toward these internal semantic objects:

- `StopEvidence = E_t`
- `HardFacts = H_t`
- `DeficitState = D_t`
- `StopSignature = S_t`
- `MemoryState = M_t`
- `TransitionResult = (R_t, M_{t+1})`
- `ControlAction = A_t`
- `CanonicalClaims = C_t`
- `WitnessBundle = W_t`
- `RenderedOutput = Omega(C_t, W_t)`

The key constraints are:

- `K_t` must be materially representable as `(H_t, D_t, M_t)`;
- `TransitionResult` must contain `R_t` and `M_{t+1}`, not `S_t`;
- outward renderers and adapters must consume `C_t` and witness bundles, not raw internal state. 

---

## 5. Refactor Order

### Phase 0 — Freeze the authority stack

Before code changes, land one short authority note that states:

- the target object model;
- the ownership rule;
- which runtimes must be theorem-closed;
- what counts as “done.”

No new slice should begin without that note. The current master plan requires a true-boundary read, one-seam discipline, and blocker-first honesty. 

**Exit condition**
- one canonical completion charter exists and matches the current master plan.

---

### Phase 1 — Make `A_t` first-class

#### Goal
Separate verdict from bounded control.

#### Required moves
- split `compute_stop_outcome(...)` into:
  - `compute_boundary_verdict(H_t) -> B_t`
  - `compute_control_action(c, H_t, D_t, M_t, R_t) -> A_t`
- introduce a first-class `ControlAction` object;
- move `recommend_revert` out of `StopPathClaims`;
- make `stop_stage` an `A_t` field, not a projection-only ghost of policy logic.

#### Required semantics
`A_t` must own bounded stage and revert posture.  
`C_t` must stop carrying policy-shaped residue directly.

#### Exit condition
No control-bearing value survives in the returned boundary without a first-class `A_t` carrier. 

**Do not do**
- rename `recommend_revert`;
- move it to another dataclass without separating `nu` from `pi`;
- treat `stop_stage` as “good enough” merely because it is already projected.

---

### Phase 2 — Make `S_t` and `M_t` first-class

#### Goal
Stop mixing signature, memory, and transition residue.

#### Required moves
- introduce `StopSignature`;
- introduce `MemoryState`;
- redefine transition as `TransitionResult(R_t, M_{t+1})`;
- remove `stop_attempt_signature` from `StopPathTransition`;
- make persisted memory explicit as prior signature, prior deficits, and unchanged-gap count;
- make `_build_stop_path_transition(...)` become an honest `rho(H,D,S,M)` implementation rather than a mixed carrier builder.

#### Why this phase exists
The formal spec says `S_t` is the current stop signature, `M_t` is bounded memory, and `R_t` is progress residue. The current code still stores `stop_attempt_signature` inside `transition`, so the code does not yet embody `K_t = (H_t, D_t, M_t)` cleanly enough. 

#### Exit condition
The code has explicit types for `S_t`, `M_t`, and `(R_t, M_{t+1})`, and no surviving transport object mixes them.

**Do not do**
- keep `stop_attempt_signature` inside “transition” and call the mismatch naming-only.

---

### Phase 3 — Make `C_t` explicit

#### Goal
Replace the implementation-shaped tiny claim core with an explicit canonical semantic object.

#### Required moves
- introduce `CanonicalClaims`;
- define it from `Sigma(H_t, D_t, M_t, R_t, A_t)`;
- make payload builders, session-close metadata, and bridges consume `C_t`, not raw `H`, `D`, or policy flags.

#### Design rule
`CanonicalClaims` must be small but semantically sufficient. It should carry claim-bearing semantics, not diagnostics. It should be bigger than a lone `session_status`, but smaller than today’s full outward payload surface. 

#### Exit condition
There is one explicit `C_t` object, and all claim-bearing output is derived from it.

**Do not do**
- let `C_t` collapse into a one-field status enum;
- let bridges or payload builders infer claim-bearing meaning from raw state after `C_t` exists.

---

### Phase 4 — Reduce the evidence boundary to a witness boundary

#### Goal
Turn the returned stop witness boundary into an honest witness bundle.

#### Required moves
- audit every surviving field in the witness carrier;
- move any `H`, `D`, `S`, `M`, `R`, `A`, or `C` field inward;
- keep only witness-bearing report/result/detail carriers outward;
- rename to `WitnessBundle` once the name is honest.

#### Important clarification
The empty top-level evidence envelope is already gone. The unresolved work was not “delete evidence because the envelope exists.” The unresolved work was “make every surviving evidence carrier truly witness-only.”

#### Exit condition
Every surviving returned witness field is witness-bearing only.

**Do not do**
- delete the returned evidence/witness boundary prematurely;
- move evidence out-of-band in a way that makes `Omega(C_t, E_t)` less explicit;
- call a pure transport reshuffle “compression.”

---

### Phase 5 — Re-close Gap 1–3 on the stabilized object model

#### Goal
Re-earn theorem confidence on the actual finalizing ontology.

#### Required order
1. hard-fact sufficiency / verdict law
2. deficit soundness / canonicality
3. memory sufficiency / bounded control law
4. projection conservativity

This follows the governing theorem order and keeps Gap 4 downstream of a stable kernel. 

#### Required proof updates
- prove verdict determinacy against explicit `H_t`;
- prove deficit canonicality against the surviving explicit deficit producers;
- prove `rho(H,D,S,M)` determinacy with explicit `M_t`;
- prove `pi(c,H,D,M,R)` determinacy with explicit `A_t`;
- prove projection conservativity over `C_t + WitnessBundle`.

#### Exit condition
Gap 1–3 are closed against the stabilized object model, not only against the older mixed carriers.

**Do not do**
- keep extending local theorem tests against an object model you already know you are replacing.

---

### Phase 6 — Close Gap 4 globally

#### Goal
Make adapter preservation true for every runtime you still want to call “shipped” or “closed.”

#### Required moves
- land a dedicated Claude theorem slice;
- either theorem-back OpenAI native or explicitly keep it outside the closed set;
- define one shared adapter control quotient over the stabilized `A_t/C_t`;
- keep Gemini/OpenAI/Claude host residue explicit and outside kernel truth.

#### Current reality to preserve
- Gemini and OpenAI assisted are locally theorem-backed;
- Claude is now locally theorem-backed;
- OpenAI native remains weak/experimental;
- native OpenAI is outside the current closed theorem-backed set on the current evidence base.

#### Exit condition
Every runtime classified as part of the closed realization set is theorem-backed on the stabilized kernel boundary.

That condition is now earned by explicitly keeping native OpenAI outside the
current closed set on the 2026-03-09 evidence base while preserving its public
`Experimental` status.

**Do not do**
- close adapters against a transient kernel surface;
- let Gemini’s richer lifecycle or OpenAI’s bridge residue redefine kernel ontology.

---

### Phase 7 — Audit heuristic support

#### Goal
Decide what remains downstream heuristic support and what, if anything, deserves mathematical ownership.

#### Surfaces under audit
- retry
- graveyard
- executive support

#### Rule
Formalize one of these only if doing so deletes live primitives or sharpens canonical ownership. Otherwise leave it explicitly downstream. The current docs say heuristic compression still looks premature. 

#### Exit condition
Each support layer is explicitly classified as:
- kernel-owned,
- witness/output support,
- runtime/product heuristic,
- or deleted.

Current repo truth after `H1`:

- retry: runtime/product heuristic
- graveyard: runtime/product heuristic
- executive support: witness/output support
- no audited support layer deserves mathematical ownership now.

---

### Phase 8 — Unify code, spec, tests, and paper

#### Goal
Make the formal story and the code story identical.

#### Required moves
- update the formal spec to name the real stabilized dataclasses and maps;
- update the paper/spec to remove any outdated object-model story;
- ensure tests and docs no longer rely on transitional terminology;
- regenerate the code-to-math mapping table from the stabilized implementation.

#### Exit condition
The implementation dossier, math status dossier, formal spec, and paper all tell the same object-model story without caveats that materially change the boundary.

This exit condition is now earned on `codex/kernel-math-method-hardening`.

---

## 6. Definition of Done

The kernel refactor is done only when all of the following are true:

- `A_t` is first-class;
- `S_t` is separate from `R_t`;
- `M_t` is first-class;
- `K_t = (H_t, D_t, M_t)` is materially representable in code;
- `C_t` is explicit and is the only claim-bearing semantic export;
- the returned witness boundary is witness-only;
- Gap 1–3 are re-earned against the stabilized object model;
- Gap 4 is globally closed for every runtime still inside the supported theorem-backed set;
- retry/graveyard/executive are either formally owned or explicitly downstream;
- spec, code, tests, and paper agree.

This definition of done is now satisfied on the current branch. The branch is
still not final-minimal, but that residual compression/elegance question sits
outside the kernel-completion campaign finish line.

---

## 7. Explicit “Do Not” List

Do not:

- reopen outward requirement/truth compatibility strings as if they were the main debt;
- treat `recommend_revert` as solved merely by renaming or moving it;
- keep `stop_attempt_signature` inside transition and call the ontology finished;
- delete the witness boundary before witness-only ownership is proved;
- jump to adapter closure before re-closing Gap 1–3;
- formalize heuristics before the kernel object is stabilized;
- begin `U_t`, `V_t`, identity/social, or other neural-executive extensions before the kernel ontology is closed;
- declare elegance because the code is tidier.

The governing program explicitly rejects momentum cleanup, reshuffle-only compression, and generic research ambition that deletes no live primitive. 

---

## 8. Practical Slice Order

Recommended landing order:

1. `A1` — split verdict law from control law  
2. `A2` — introduce `ControlAction`  
3. `M1` — introduce `StopSignature`  
4. `M2` — introduce `MemoryState`  
5. `M3` — redefine transition as `TransitionResult(R_t, M_{t+1})`  
6. `C1` — introduce `CanonicalClaims`  
7. `C2` — rewire payload/metadata to consume `C_t`  
8. `W1` — prune non-witness residue from the returned boundary
9. `W2` — rename the returned witness boundary
10. `T1` — re-close hard-fact sufficiency
11. `T2` — re-close deficit soundness
12. `T3` — re-close `rho/pi` sufficiency
13. `T4` — re-close projection conservativity
14. `G4-1` — Claude theorem slice
15. `G4-2` — OpenAI native theorem-back or de-scope decision
16. `H1` — heuristic audit
17. `D1` — document/spec/paper unification

Each slice must obey the one-seam rule. 

---

## 9. Future Work Gate

Only after this guide is complete may Cortex reopen:

- uncertainty `U_t`
- value-of-control `V_t`
- identity / self-standards
- richer humane executive dynamics

Those belong to the next program. They do not belong to this refactor.
