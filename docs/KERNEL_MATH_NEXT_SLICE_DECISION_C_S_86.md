# Kernel Math Next Slice Decision C-S-86

Date: 2026-03-13

Status note:

- This note defines the exact Phase 4 witness boundary from the true
  post-Phase-3 branch state.
- It is a blocker artifact for witness-only evidence ownership, not permission
  to start the Phase 4 runtime refactor in the same slice.
- It does not rename `StopPathEvidence` in code and does not reopen the landed
  `kernel.claims`, `kernel.action`, `kernel.signature`, or
  `kernel.state.memory` / `kernel.transition.next_memory` boundaries.

## 1. Purpose

This note fixes the exact witness boundary that Phase 4 runtime work must use.

It answers:

- which exact returned evidence fields are truly witness-bearing;
- whether typed requirement/truth `gap_entries` remain witness continuity;
- whether challenge config/context fields are witness-bearing or residue;
- whether invariant diagnostics survive only as no-results fallback;
- whether `StopPathEvidence` should be renamed immediately or only after one
  narrower deletion;
- which current primitives disappear first in `W1`;
- whether Phase 4 should now be treated as `active` or remain `open`.

## 2. Grounded Current Reality

- `observed`: the active guide defines the unresolved Phase 4 work as exact
  witness-only ownership rather than deleting an empty top-level envelope, and
  the live runtime still returns
  `StopPathOutcome(kernel, evidence)` with `evidence` typed as
  `StopPathEvidence(challenge_report, invariant_report, requirement_audit, truth_claims)`
  (`docs/KERNEL_COMPLETION_MASTER_GUIDE.md:20-27`,
  `docs/KERNEL_COMPLETION_MASTER_GUIDE.md:221-243`,
  `cortex/stop_runtime.py:79-133`).
- `observed`: after landed Phase 3, claim-bearing public fields already project
  from `kernel.claims`, so the surviving returned `evidence` boundary is no
  longer carrying `C_t`; its remaining job is witness/report continuity for
  warnings, repair targets, and outward report serialization
  (`cortex/stop_runtime.py:438-640`, `cortex/core.py:389-422`).
- `observed`: the returned evidence carriers still include clear non-witness
  residue: challenge evidence stores `active_categories`, `custom_paths`, and
  `config_warnings`, and requirement evidence stores a separate `warnings`
  vector even though those fields only feed outward warning/report projection
  rather than witness identity
  (`cortex/stop_runtime.py:103-122`, `cortex/stop_runtime.py:348-373`,
  `cortex/stop_runtime.py:930-1268`, `cortex/stop_runtime.py:1408-1458`).
- `observed`: the active formal outline already says outward
  `challenge_report.gap_entries` is compatibility from canonical deficits in
  `D_t`, while outward `requirement_audit_report.gap_entries` and
  `truth_claims_report.gap_entries` are compatibility serialized from explicit
  typed requirement/truth evidence entries; it does not yet fix whether
  challenge config context or requirement warning strings belong on the
  returned evidence boundary
  (`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md:205-213`).
- `observed`: invariant evidence already partially follows the intended witness
  rule, because the returned carrier keeps `diagnostics` only when no invariant
  `results` survive, and otherwise the outward diagnostics are derived from the
  stored results at projection time (`cortex/stop_runtime.py:372-373`,
  `cortex/stop_runtime.py:1059-1115`).

## 3. Exact Witness Boundary Decision

### 3.1 `challenge_report`

Witness-bearing fields that may survive:

- `results`
- `diagnostics`

Non-witness residue that should move inward or become projection-only
compatibility:

- `active_categories`
- `custom_paths`
- `config_warnings`

Why:

- `results` carry the per-category coverage outcome plus verification witness
  state;
- `diagnostics` carry challenge-report explanation tied to those witnessed
  results when a challenge witness actually survives;
- `active_categories` and `custom_paths` are runtime configuration context, not
  witness facts;
- `config_warnings` are outward warning prose over config and verification
  state, so they should be regenerated at projection time rather than ride the
  returned evidence boundary.

Ownership consequence:

- outward `missing_categories`, `unverified_categories`, and
  `uncheckable_categories` remain compatibility projections from surviving
  `results`;
- outward `challenge_report.gap_entries` remains compatibility projection from
  `kernel.claims.objective_gap_signature["challenges"]`, not returned witness
  transport.

### 3.2 `invariant_report`

Witness-bearing fields that may survive:

- `results`
- `diagnostics`, but only as a no-results witness fallback

Normalization decision:

- `invariant_report.diagnostics` should survive only in that fallback role; it
  should not be renamed or widened in `W1`.

Why:

- the live runtime already drops stored invariant diagnostics whenever result
  rows exist and derives outward diagnostics from those results instead;
- the fallback diagnostics surface is only needed to preserve witness
  continuity when no invariant result rows survive.

### 3.3 `requirement_audit`

Witness-bearing fields that may survive:

- `report`
- `gap_entries`

Non-witness residue that should move inward or become projection-only
compatibility:

- `warnings`

`gap_entries` decision:

- typed `requirement_audit.gap_entries` remains witness continuity on the
  returned boundary;
- outward `requirement_audit_report["gap_entries"]` remains compatibility
  projection serialized from those typed entries at the response edge.

Why:

- the typed entries are the explicit requirement-witness continuity surface
  already separated from canonical claim transport;
- the extra `warnings` vector is narrative projection over report state, not
  irreducible witness structure.

### 3.4 `truth_claims`

Witness-bearing fields that may survive:

- `report`
- `gap_entries`

`gap_entries` decision:

- typed `truth_claims.gap_entries` remains witness continuity on the returned
  boundary;
- outward `truth_claims_report["gap_entries"]` remains compatibility
  projection serialized from those typed entries at the response edge.

Why:

- the report carries the surviving truth-claim witness summary;
- the typed entries preserve explicit truth-gap witness continuity without
  moving that detail back into canonical claims or raw state.

### 3.5 Top-Level Evidence Carrier and Rename Timing

Rename decision:

- do not rename `StopPathEvidence` to `WitnessBundle` in `W1`
- rename only after one narrower deletion makes every surviving returned field
  honestly witness-bearing

Why:

- the current name is still somewhat dishonest because the carrier still mixes
  witness surface with config/warning residue;
- renaming before deleting that residue would be representation theater rather
  than a truthful kernel improvement;
- the smallest honest first move is field deletion, not vocabulary change.

### 3.6 Exact First Implementation Slice (`W1`)

`W1` should be the first witness-pruning slice:

- delete `StopPathChallengeEvidence.active_categories`
- delete `StopPathChallengeEvidence.custom_paths`
- delete `StopPathChallengeEvidence.config_warnings`
- delete `StopPathRequirementAuditEvidence.warnings`
- rewire warnings, repair-target projection, and outward report compatibility
  helpers to derive any still-needed public context from live challenge config,
  surviving witness results/reports, and existing explicit kernel carriers
  instead of from returned evidence residue

What does not disappear in `W1`:

- the `StopPathEvidence` type name
- `StopPathChallengeEvidence.results`
- `StopPathChallengeEvidence.diagnostics`
- `StopPathInvariantEvidence.results`
- `StopPathInvariantEvidence.diagnostics` as no-results fallback
- `StopPathRequirementAuditEvidence.report`
- `StopPathRequirementAuditEvidence.gap_entries`
- `StopPathTruthClaimsEvidence.report`
- `StopPathTruthClaimsEvidence.gap_entries`
- outward `requirement_audit_report["gap_entries"]` and
  `truth_claims_report["gap_entries"]` compatibility wires

## 4. Consequence

Phase 4 should now be marked `active`, not `open`.

Why:

- the remaining blocker was exact witness-only field ownership, and this note
  resolves it from live repo truth;
- the first disappearing primitives are now explicit for `W1`;
- no stronger blocker still beats this witness-boundary decision from the
  post-Phase-3 branch state.

This does not mean:

- Phase 4 runtime work is already landed;
- `StopPathEvidence` should be renamed immediately;
- typed requirement/truth `gap_entries` should be collapsed into raw state or
  deleted from witness continuity by momentum;
- theorem re-close, adapter closure, or release work is now opened.
