# Slice C-B-2 Audit — internal typed objective-gap signature

## 1. Repo / workflow state

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this was an explicit non-session manual branch.
- `observed`: tree was clean before the slice and is clean again after finalize.
- `observed`: local `main` still differs from `origin/main`.

## 2. Governing authority

- `observed`: active authority surfaces for this slice were:
  - `AGENTS.md`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_NOTE.md`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 3. Current grounded reality

- `observed`: the live internal signature builder returned `dict[str, list[str]]`
  in `cortex/stop_signals.py:49-82`.
- `observed`: the live internal normalizer also returned `dict[str, list[str]]`
  in `cortex/stop_signals.py:85-95`.
- `observed`: `StopPathOutcome` stored that string-encoded signature internally
  in `cortex/stop_runtime.py:72`.
- `observed`: repair-target builders reparsed those internal strings in
  `cortex/stop_runtime.py:620-624`,
  `cortex/stop_runtime.py:700-704`, and
  `cortex/stop_runtime.py:788-792`.
- `inferred`: the repo already had a canonical entry codec, so continued use of
  encoded strings as the live internal representation was the main remaining
  local representation weakness.

## 4. First-principles framing

- `observed`: outward metadata and stop responses still legitimately need the
  encoded wire format.
- `inferred`: the smallest honest improvement is to make the internal
  `objective_gap_signature` typed over `ObjectiveGapEntry` and serialize only at
  metadata/response boundaries.
- `observed`: hard verdict law and bounded action set remained out of scope and
  unchanged.

## 5. Slice decision artifact

- `observed`: chosen seam:
  - `cortex/objective_gap_entries.py`
  - `cortex/stop_signals.py`
  - `cortex/stop_runtime.py`
  - targeted objective-gap and stop-runtime tests
- `observed`: exact primitive expected to disappear:
  - internal `dict[str, list[str]]` objective-gap signature transport
  - internal reparsing of objective-gap entry strings inside repair-target
    builders
- `observed`: strongest nearby alternatives that lost:
  - broader object split first, because it widened state/object work before
    removing the still-live stringly internal representation
  - feedback-mode removal first, because it was less canonical than making
    unresolved-obligation transport typed internally
- `observed`: invariants that could not move:
  - outward/persisted `objective_gap_signature` wire format
  - objective-gap relation semantics
  - repair-target taxonomy and wording
  - hard verdict law
  - bounded action set

## 6. Implementation

- `observed`: `cortex/objective_gap_entries.py:20-82` now owns:
  - `OBJECTIVE_GAP_KEYS`
  - `ObjectiveGapSignature`
  - `normalize_objective_gap_signature(...)`
  - `serialize_objective_gap_signature(...)`
- `observed`: `build_objective_gap_signature(...)` now returns
  `ObjectiveGapSignature` in `cortex/stop_signals.py:56-82`.
- `observed`: objective-gap relation and state classification now compare
  normalized typed entries rather than raw strings in
  `cortex/stop_signals.py:85-192`.
- `observed`: producer helpers now emit `ObjectiveGapEntry` objects directly or
  normalize report-provided entries into that form in
  `cortex/stop_signals.py:213-284`.
- `observed`: `StopPathOutcome.objective_gap_signature` is now typed as
  `dict[str, list[ObjectiveGapEntry]]` in `cortex/stop_runtime.py:69-72`.
- `observed`: outward metadata and response now serialize the typed internal
  signature only at compatibility boundaries in
  `cortex/stop_runtime.py:453-456` and
  `cortex/stop_runtime.py:502-505`.
- `observed`: repair-target builders now consume typed entries directly rather
  than reparsing strings in `cortex/stop_runtime.py:548-831`.

## 7. Hardening review

- `observed`: the old internal string signature primitive is really gone from
  the live stop-runtime seam; `StopPathOutcome` no longer stores
  `dict[str, list[str]]`.
- `observed`: the old reparsing path is also really gone from repair-target
  builders; `parse_objective_gap_entry(...)` is no longer imported or used in
  `cortex/stop_runtime.py`.
- `observed`: outward compatibility remains unchanged because metadata and
  response still emit the same encoded wire shape after
  `serialize_objective_gap_signature(...)`.
- `inferred`: this is a real evidence/representation improvement, not
  decorative typing, because the live kernel now transports unresolved
  obligations internally as typed entries and only serializes at the boundary.

## 8. Closure review

- `observed`: the slice achieved its thesis:
  - removed internal string-encoded objective-gap signature transport
  - removed internal reparsing of signature entries in repair-target builders
  - preserved outward string wire format
  - preserved objective-gap relation semantics and repair-target taxonomy
- `observed`: no blocker-level defect remained inside this seam after the proof
  surface passed.
- `observed`: later-phase concerns that did not block closure:
  - broader evidence / deficit algebra
  - broader state / object-model compression
  - heuristic / policy rationalization
- `inferred`: keeping this slice open would require widening it beyond its own
  bounded representation seam.

## 9. Verification commands

- `observed`:
  - `python3 -m pytest -q tests/test_objective_gap_entries.py tests/test_stop_signals.py tests/test_stop_runtime.py`
    - result: `28 passed in 0.06s`
  - `python3 -m pytest -q tests/test_core.py -k 'objective_gap or stop_observability or stop_runtime'`
    - result: `5 passed, 79 deselected in 0.44s`
  - `python3 scripts/repo_workflow.py finalize --message "kernel: type internal objective gap signature"`

## 10. Blockers vs non-blockers

- `observed`: no blocker-level defect remained inside this seam.
- `observed`: later-phase concerns that did not block closure:
  - evidence/deficit algebra redesign
  - broader state/object-model compression
  - heuristic/policy rationalization

## 11. Final verdict

- `observed`: Slice C-B-2 is closed on the manual branch.
- `inferred`: this was the best next small move because it replaced the last
  stringly internal objective-gap transport seam with typed kernel-owned
  entries without widening the public contract.
