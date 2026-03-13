# H1 Decision: classify heuristic support surfaces

Date: 2026-03-13
Status: landed decision artifact for Phase 7 / `H1`

## Question

On current repo truth, should retry, graveyard, or executive support move into
mathematical kernel ownership, or should they be explicitly classified as
downstream support?

## Decision

The current classifications are:

- retry: runtime/product heuristic
- graveyard: runtime/product heuristic
- executive support: witness/output support

No audited support layer deserves mathematical kernel ownership now.

Phase 7 is therefore `landed`, and Phase 8 becomes the next active campaign
phase.

## Why These Classifications Are Honest

### Retry

Retry is a runtime/product heuristic, not kernel state.

- `cortex/retry.py:10-25` defines hand-set retryability sets, reason limits, and
  objective-file-delta-sensitive reasons.
- `cortex/retry.py:46-143` computes a store-backed retry verdict from tool
  failure payloads, retry budgets, and failure signatures rather than from the
  returned stop boundary.
- `cortex/core.py:293-360` consumes that verdict only in `PostToolUse`, where it
  shapes retry warnings and `proceed` for tool-failure handling rather than
  changing `StopPathOutcome(kernel, witness)`.

This layer is downstream control support around the product runtime, not part of
`H/D/S/M/R/A/C/W`.

### Graveyard

Graveyard is a runtime/product heuristic, not a witness-bearing kernel carrier.

- `cortex/graveyard.py:66-149` performs store-backed similarity search using
  token overlap, weighted scoring, and configured thresholds.
- `cortex/graveyard.py:206-226` turns matches into explainability warnings.
- `cortex/core.py:170-220` and `cortex/core.py:295-303` use graveyard output for
  session-start context blocks and post-tool warnings, not for stop-kernel
  verdict, transition, control, claims, or witness ownership.

The layer is useful product support, but formalizing it now would not delete a
live kernel primitive or sharpen canonical stop ownership.

### Executive Support

Executive support is witness/output support, not kernel ownership.

- `cortex/core.py:137-220` injects identity, learned patterns, and preview
  context at session start.
- `cortex/core.py:395-420` records stop-failure events only after the stop kernel
  has already produced explicit `claims`, `action`, `transition`, and `witness`
  projections.
- `cortex/executive.py:120-159` and `cortex/executive.py:250-297` consolidate,
  decay, and render learned entries for humane support, but they do not define
  boundary verdict, canonical deficits, bounded control, or canonical claims.

Its internal selection logic remains heuristic, but the layer it owns is humane
projection/support around already-computed kernel meaning.

## Why None Deserves Mathematical Ownership Now

The active guide rule is to formalize a support layer only if doing so deletes
live primitives or sharpens canonical ownership. Current repo truth does not
show that for any of the three audited layers:

- retry would still be store-budget/runtime policy logic after formalization;
- graveyard would still be similarity-search product support with hand-set
  weighting and thresholds;
- executive support already reads and renders kernel-owned meaning downstream
  rather than owning that meaning itself.

So the honest move is explicit downstream classification, not new kernel math.
