# KERNEL_MATH_MASTER_PLAN

Status: active master authority for the kernel-first pre-critique program  
Scope: mathematical ownership, theorem program, structural compression, and packaging discipline for the Cortex stop kernel  
Non-goal: release execution, publish/reconcile, generic cleanup, or architecture theater

---

## 1. Governing Goal

Push the live kernel as far toward the ideal kernel state as honesty allows before outside critique.

This means:

- prefer mathematically owned structure over merely tidy code
- prefer explicit theorem surfaces over architectural prose
- prefer truthful blockers over fake elegance
- preserve outward meaning unless a bounded, justified change is explicitly chosen
- do not force progress by momentum once a bucket no longer has one dominant bounded move

The kernel should become:

- mathematically explicit
- field-owned
- easier to modify by changing formal objects, laws, or proof surfaces
- less dependent on implicit historical knowledge or chat memory

---

## 2. Core Formal Object

Unless the live repo directly falsifies it, the working factorization is:

\[
(H_t, D_t, S_t) = (\eta_c(E_t), \alpha_c(E_t), \sigma_c(E_t))
\]

\[
K_t = (H_t, D_t, M_t)
\]

\[
B_t = \nu(H_t)
\]

\[
(R_t, M_{t+1}) = \rho(H_t, D_t, S_t, M_t)
\]

\[
A_t = \pi(c, H_t, D_t, M_t, R_t)
\]

\[
C_t = \Sigma(H_t, D_t, M_t, R_t, A_t)
\]

\[
O_t = \Omega(C_t, E_t)
\]

### Object meanings

- `E_t` = concrete stop-time evidence
- `H_t` = hard-gate / boundary fact surface
- `D_t` = canonical unresolved-deficit state
- `S_t` = current stop-attempt signature
- `M_t` = bounded memory
- `K_t` = canonical kernel state
- `B_t` = hard verdict
- `R_t` = progress / transition residue
- `A_t` = bounded control
- `C_t` = canonical semantic claims
- `O_t` = outward rendering / witnesses only

### Ownership rule

Every surviving field should be classifiable into exactly one of:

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

No field should persist in the live boundary without a clear owner.

---

## 3. Laws

### 3.1 Verdict law

\[
B_t = \nu(H_t)
\]

The verdict must be fixed by hard-gate facts, not witness prose or downstream packaging.

### 3.2 Memory / transition law

\[
(R_t, M_{t+1}) = \rho(H_t, D_t, S_t, M_t)
\]

The transition law must be bounded and explainable in terms of the owned coordinates, not hidden history.

### 3.3 Control law

\[
A_t = \pi(c, H_t, D_t, M_t, R_t)
\]

The control law may depend on explicit policy/config inputs `c`, but that dependence must be explicit and owned.

### 3.4 Canonical claim law

\[
C_t = \Sigma(H_t, D_t, M_t, R_t, A_t)
\]

`C_t` is the claim-bearing semantic surface.  
It is not witness prose, adapter phrasing, or compatibility decoration.

### 3.5 Output law

\[
O_t = \Omega(C_t, E_t)
\]

Outward behavior may vary in witnesses, formatting, and explanation.  
It may not add a second hidden truth layer.

---

## 4. Theorem / Proof Program

The four theorem/proof gaps are:

1. **Broader deficit soundness / canonicality**
2. **Memory sufficiency / `rho` sufficiency for bounded control**
3. **Projection conservativity**
4. **Adapter-preservation proof pressure**

These are worked in order unless the live repo directly shows another order is more honest.

### 4.1 Gap 1 — Deficit soundness / canonicality

Target family:

- every real tracked unsatisfied obligation induces a canonical deficit entry
- every canonical deficit entry corresponds to a real tracked unsatisfied obligation

Current bounded progress should be recorded against:
- namespace-local extraction truth
- cross-namespace completeness
- fallback / authority-order correctness
- runtime completeness of currently embodied failure families

### 4.2 Gap 2 — Memory sufficiency / `rho` sufficiency

Target family:

\[
(H,D,S,M) = (H',D',S',M') \Rightarrow \rho(H,D,S,M) = \rho(H',D',S',M')
\]

and bounded `pi` dependence over intended coordinates.

Current bounded progress should be recorded against:
- branch-level transition determinacy
- next-memory sufficiency
- bounded control determinacy
- the `recommend_revert` policy-state ownership blocker

### 4.3 Gap 3 — Projection conservativity

Target family:

\[
C = C' \Rightarrow \text{claims}(\Omega(C,E)) = \text{claims}(\Omega(C',E'))
\]

Differences in `E` may alter witnesses or phrasing, not claim-bearing meaning.

Current bounded progress should be recorded against:
- shared outward claim projection
- witness-surface conservativity
- optional-evidence conservativity
- blocker if a more explicit claim-bearing subset is required

### 4.4 Gap 4 — Adapter preservation

Target family:

For every shipped adapter `a`, the claim-bearing meaning of `a(\Omega(C,E))` preserves `C`.

This is not generic bridge testing; it is proof pressure that adapters do not invent or erase kernel-owned meaning.

Current bounded progress should be recorded against:

- bounded single-adapter control quotients where bridge-authored control is
  explicit;
- shared adapter control core plus explicit runtime-specific residue if the
  common kernel stop/control posture is already explicit enough to support that
  split without a new adapter abstraction;
- blocker only if that shared core cannot yet be defined honestly.

---

## 5. Structural Compression Program

Structural compression is subordinate to the theorem program unless it clearly beats theorem work from the live boundary.

Current pressure points are:

- the returned kernel boundary is still not the final minimal `K_t`
- the evidence/output boundary is still broader than an ultimate minimal witness/output boundary
- some compression seams may be blocked by policy-state ownership issues rather than by local redundancy
- current major-area decision note: `C-S-83 — define policy boundary for claim-core control`
- current object-model blocker note: `C-S-82 — scope recommend_revert as policy-owned claim-core transport`
- current policy-boundary decision note: `C-S-83 — define policy boundary for claim-core control`
- current public-boundary decision note: `C-S-80 — scope outward deficit compatibility as residue`

### Compression rule

A compression slice only wins if it does one of these:

- removes one real live primitive from the returned kernel object
- materially sharpens the ownership of `K`
- eliminates overlap between kernel-owned state and derived compatibility summaries
- does so without weakening truth ownership or smuggling external policy dependence into projection-time reconstruction

If a seam is blocked for principled reasons, land the blocker and stop pretending the field is locally removable.

---

## 6. Evidence / Output Packaging Program

Packaging work is subordinate to theorem work unless it clearly beats the current theorem seam.

Packaging wins only when it removes one live primitive from the returned boundary, such as:

- derived summary fields crossing the internal evidence boundary
- empty witness shells crossing the internal evidence boundary
- internal transport of fields that should exist only at outward projection time

Packaging does **not** win if it merely renames or reshuffles carrier objects without sharpening the `K/E/C/O` partition.

---

## 7. Decision Rules

### 7.1 Clean-boundary rule

Every new judgment begins from the **true current repo boundary**, not from a stale handoff.

Always verify:
- branch
- clean/dirty tree
- HEAD
- whether the expected handoff commit has already been superseded

### 7.2 Dirty-tree rule

If the tree is dirty:
- first determine whether the dirty diff is one expected bounded seam
- if yes, finish or reject that exact seam
- do not reopen broader selection first
- if no, stop and report the mismatch

### 7.3 One-seam rule

Each implementation slice should target one exact seam only.

### 7.4 Blocker rule

If the next honest move requires:
- a missing typed witness surface
- a policy-state ownership decision
- or another cross-category representation change

then land the blocker artifact instead of bluffing local progress.

### 7.5 Stop rule

A bucket is “strong enough” when:
- its dominant bounded local seams are consumed
- what remains is broader-family debt or cross-category blocker debt
- and no remaining bounded move clearly beats moving to the next bucket

“Strong enough” does **not** mean “universally solved.”

---

## 8. Required Audit Style

Every audit or slice should distinguish:

- `observed`
- `inferred`
- `uncertain`

Every important claim about code or active docs should cite exact file + line references.

The preferred outcome order is:

1. bounded implementation-backed theorem tightening
2. bounded implementation-backed structural reduction
3. blocker artifact
4. stop-and-judge audit

Avoid:
- narrative-only passes
- generic research ambition
- category rotation by momentum
- “clean enough” judgments unsupported by live code and tests

---

## 9. Current Program Tracking

Update this section as the program advances.

### Gap 1
Status: strong enough at the bounded/local level  
Latest bounded result: post-`C-S-60` boundary judgment after `C-S-60 — prove strict challenge-gate deficit completeness`

### Gap 2
Status: strong enough at the bounded/local level  
Latest bounded result: `C-S-67 — prove explicit bounded control law`

### Gap 3
Status: strong enough locally, not universally solved  
Latest bounded result: `C-S-69 — prove bounded optional-evidence conservativity`

### Gap 4
Status: active now  
Latest bounded result: `C-S-71 — prove bounded OpenAI assisted adapter preservation`
Current decision note: `C-S-73 — define shared adapter control core`

---

## 10. Master Auditor Contract

The master auditor chat must:

- verify the true repo boundary first
- verify whether active docs still match the live code boundary
- identify the strongest honest next move
- produce either:
  - one exact worker prompt
  - one blocker/truth-sync step
  - or one stop-and-judge recommendation

It must not:
- implement runtime code by default
- publish or reconcile
- continue a bucket by inertia
- declare a theorem solved merely because code is cleaner

The worker chat is for landing slices.
The master auditor is for boundary truth, sequencing, and exact next-step prompts.
