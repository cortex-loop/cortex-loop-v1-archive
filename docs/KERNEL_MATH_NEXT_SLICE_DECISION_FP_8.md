# FP-8 Decision: Final-Minimal Stop Boundary

Status: landed decision artifact for the active final-polish program on
`codex/kernel-math-method-hardening`

## Seam

Answer the final-minimal boundary question after the low-risk response-edge
cuts landed in `FP-2`, `FP-5`, and `FP-7`.

Candidates compared:

1. top-level wrapper reduction:
   - shrink `StopPathOutcome(kernel, witness)`
2. surviving kernel-subcarrier compression:
   - compress `kernel.action` / `kernel.claims` / `kernel.transition`
3. metadata-side structured summary survival:
   - treat `challenge_unverified_categories` /
     `challenge_uncheckable_categories` as the real next reduction pressure
4. response-edge-vs-kernel boundary:
   - decide whether the honest answer is now "not yet" because the remaining
     fields are either bridge-required or operator-truth-bearing

## Observed Boundary Comparison

| candidate | live producer | live consumers | theorem-backed adapter or persistence dependency | stronger reduction visible today? | exact blocker or replacement | decision |
| --- | --- | --- | --- | --- | --- | --- |
| top-level wrapper reduction | `StopPathRunner.run(...)` returns `StopPathOutcome(kernel, witness)` in `cortex/stop_runtime.py:168-372` | `response_payload(...)` and `close_session_metadata(...)` split `outcome.kernel` from `outcome.witness` in `cortex/stop_runtime.py:388-645`; `CortexKernel.on_stop(...)` separately consumes kernel claims and optional witness in `cortex/core.py:389-463` | yes, indirectly: core/session-close/output logic still needs the explicit kernel-versus-witness split, even though theorem-backed adapters only read the projected stop surface | no | no exact smaller replacement exists without either merging witness back into kernel-owned transport or collapsing the return into a less explicit tuple-like shape | blocker-scoped for now |
| surviving kernel-subcarrier compression (`kernel.action` / `kernel.claims` / `kernel.transition`) | `StopPathKernelBoundary` is assembled in `cortex/stop_runtime.py:371-376` from explicit `A_t`, `C_t`, and `R_t / M_{t+1}` carriers defined at `cortex/stop_runtime.py:89-131` | `response_payload(...)`, `close_session_metadata(...)`, `canonical_claims(...)`, `canonical_control_action(...)`, and `_project_stop_claim_surface(...)` all consume those carriers separately in `cortex/stop_runtime.py:398-645`, `cortex/stop_runtime.py:647-782` | yes: current response-edge control and claim projections depend on those explicit owners, and compressing them would merge already-settled `A_t/C_t/R_t` ownership | no | no exact smaller replacement exists without reopening the completion-guide carrier settlement and reintroducing mixed transport | blocker-scoped for now |
| metadata-side structured summary survival (`challenge_unverified_categories` / `challenge_uncheckable_categories`) | `close_session_metadata(...)` projects them in `cortex/stop_runtime.py:503-508` | session metadata and focused persistence tests still assert them in `tests/test_stop_runtime.py:4014-4016` and `tests/test_core.py:2967-2980` | yes, for persistence truth on the non-executive session-close path, though not for theorem-backed adapters | not as a top-level boundary reduction | no exact non-executive structured replacement exists today; top-level warnings are prose only, and executive persistence is optional | real downstream blocker, but not a top-level boundary cut |
| response-edge-vs-kernel boundary | remaining public control and report summaries are projected from explicit kernel carriers in `cortex/stop_runtime.py:498-645` and forwarded to theorem-backed adapters through `cortex/hooks/_shared.py:96-103`, `cortex_ops_cli/gemini_hooks.py:187-215`, and `cortex_ops_cli/openai_app_server_bridge.py:43-84` | theorem-backed hook/runtime quotient, executive/session-close persistence, and operator-facing stop explanations | yes | yes: the honest answer is "not yet" | the remaining reducible pressure is downstream of the current top-level boundary: blocker-scoped metadata challenge summaries and still load-bearing public control/report fields like `proceed`, challenge `ok`, and `missing_categories` | winning blocker |

## Decision

`StopPathOutcome(kernel, witness)` is already the smallest honest embodied
top-level boundary for Cortex's current mission.

No stronger exact top-level or kernel-subcarrier reduction is justified on
current repo truth.

The exact blocker is:

- the only remaining obvious reduction pressure lives downstream of the current
  boundary on blocker-scoped metadata challenge summaries and still
  load-bearing response-edge control/report fields, not inside the
  `StopPathOutcome(kernel, witness)` wrapper or the current explicit
  `kernel.action` / `kernel.claims` / `kernel.transition` split

## Why This Is The Honest Final-Minimal Judgment

The wrapper is still doing real work: it is the explicit boundary that keeps
canonical kernel state separate from optional witness transport.

The kernel subcarriers are still doing real work: they are the current explicit
owners for `A_t`, `C_t`, and `R_t / M_{t+1}`. Collapsing them now would not be
compression; it would be re-mixing already-settled ownership.

And the remaining pressure is no longer a boundary-shape problem. It is a
response-edge problem:

- `challenge_unverified_categories` /
  `challenge_uncheckable_categories` still have a live non-executive metadata
  role with no exact same-surface replacement
- `proceed`, challenge `ok`, and `missing_categories` remain load-bearing for
  the theorem-backed hook/runtime or executive persistence quotient

That means the honest answer is not "delete another kernel carrier" but
"current top-level boundary remains smallest honest one for now."

## Next Honest Move

No exact next implementation seam is selected from `FP-8`.

The current boundary remains the smallest honest one for now, and any later
reduction would first need one explicit blocker-clearing decision on the
downstream response-edge / metadata surface rather than another top-level
boundary cut by momentum.
