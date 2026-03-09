# Kernel Math Slice Audit: C-H-4

Date: 2026-03-10

## 1. Repo / workflow state

- `observed`: the slice ran on the explicit manual branch
  `codex/kernel-math-method-hardening`, not on canonical `main`.
- `observed`: the branch started from a clean tree and stayed inside one bounded
  heuristic/policy seam.
- `observed`: local `main` was behind `origin/main` at slice start, so staying
  on the explicit manual branch was the correct workflow choice under
  `AGENTS.md`.

## 2. Authority surfaces read / missing

- `observed`: read:
  - `AGENTS.md`
  - `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
  - `docs/KERNEL_MATH_NOTE.md`
  - `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`
  - `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `observed`: no required authority file for this slice was missing.
- `observed`: no material doc-vs-code contradiction was found for the chosen
  seam.

## 3. Current grounded reality

- `observed`: before this slice, the graveyard match object still exposed the
  field `semantic_score` in `cortex/graveyard.py:40-63`.
- `observed`: the live graveyard scorer populated that field from
  `_token_jaccard(...)` in `cortex/graveyard.py:121-145`.
- `observed`: explainability warnings still printed `semantic=...` in
  `cortex/graveyard.py:206-226`.
- `inferred`: the heuristic is normalized token Jaccard after lexical
  normalization, not semantic similarity in a stronger sense.

## 4. First-principles framing

- `observed`: this slice is about honest graveyard similarity naming inside the
  humane support layer, not graveyard weight redesign.
- `observed`: the hard truth boundary remains owned by `cortex/stop_policy.py`
  and was not a valid target for this slice (`cortex/stop_policy.py:16-88`,
  `cortex/stop_policy.py:115-127`).
- `inferred`: if the live graveyard signal is token Jaccard, the kernel should
  say exactly that and not imply stronger semantic understanding than the code
  actually computes.
- `observed`: the slice was not allowed to alter graveyard weights, thresholds,
  corpus selection, store schema, or stop-boundary control law.

## 5. Slice decision artifact

- `observed`: chosen seam = graveyard token-overlap naming and warning
  consumption in:
  - `cortex/graveyard.py`
  - `tests/test_graveyard.py`
- `observed`: target files were:
  - `cortex/graveyard.py`
  - `tests/test_graveyard.py`
  - slice-local audit/ledger docs
- `observed`: primitive expected to disappear = the live field name
  `semantic_score` and the warning label `semantic=...`.
- `observed`: invariants that had to remain unchanged:
  - graveyard score formula coefficients
  - graveyard threshold behavior
  - FTS candidate narrowing behavior
  - graveyard explainability structure beyond the renamed metric label
  - stop-boundary verdict/control law
- `observed`: strongest nearby alternatives that lost:
  - graveyard weighting first, because it is a real later seam but broader than
    the current literal overclaiming primitive
  - retry-budget rationalization first, because it is still open but not inside
    graveyard
  - state/object-model work first, because it is cleaner-looking but not the
    best next small honesty gain

## 6. Implementation

- `observed`: the graveyard match object now exposes
  `token_jaccard_score` in `cortex/graveyard.py:40-63`.
- `observed`: the live graveyard scorer now computes and carries
  `token_jaccard_score` from `_token_jaccard(...)` in
  `cortex/graveyard.py:121-145`.
- `observed`: explainability warnings now emit `token_jaccard=...` in
  `cortex/graveyard.py:206-226`.
- `observed`: targeted graveyard tests now prove the renamed field and warning
  surface in `tests/test_graveyard.py:72-84`, `tests/test_graveyard.py:138-157`,
  and `tests/test_graveyard.py:160-189`.
- `observed`: exact files changed in the implementation seam were:
  - `cortex/graveyard.py`
  - `tests/test_graveyard.py`
  - `docs/KERNEL_MATH_HARDENING_LEDGER.md`

## 7. Hardening review

- `observed`: the new primitive is the real live seam:
  - `GraveyardMatch.to_dict()` now exports `token_jaccard_score` in
    `cortex/graveyard.py:52-63`
  - `find_similar(...)` now computes and stores `token_jaccard_score` in
    `cortex/graveyard.py:121-145`
  - `explainability_warnings(...)` now consumes `token_jaccard_score` and emits
    `token_jaccard=...` in `cortex/graveyard.py:206-226`
- `observed`: the old live field `semantic_score` no longer appears in
  `cortex/` or `tests/`.
- `inferred`: this is not decorative renaming on top of the same live
  primitive; the field name, dict contract, and warning surface all now say
  what the heuristic actually computes.
- `observed`: targeted proof surface passed:
  - `python3 -m pytest -q tests/test_graveyard.py`
    - result: `17 passed in 0.23s`
  - `python3 -m pytest -q tests/test_core.py -k 'graveyard_explainability_warning'`
    - result: `2 passed, 82 deselected in 0.22s`

## 8. Closure review

- `observed`: the slice did the exact job it claimed:
  - it removed the overclaiming live field name `semantic_score`;
  - it replaced it with the exact observation-faithful field
    `token_jaccard_score`;
  - it kept graveyard weighting, thresholds, and ranking behavior unchanged.
- `observed`: remaining concerns are later-phase, not slice-local blockers:
  - graveyard weighting
  - retry-budget rationalization
  - broader state/object-model compression
- `inferred`: stopping here is integrity, not fatigue, because keeping the slice
  open would widen it beyond the chosen graveyard naming seam.

## 9. Publish / reconcile verdict

- `observed`: publish/reconcile is not part of this pass.
- `observed`: the correct workflow endpoint for the manual branch is local
  `finalize`, not PR publication by momentum.

## 10. Commands and proof

- `observed`: targeted graveyard proof:
  - `python3 -m pytest -q tests/test_graveyard.py`
  - result: `17 passed in 0.23s`
- `observed`: downstream warning proof:
  - `python3 -m pytest -q tests/test_core.py -k 'graveyard_explainability_warning'`
  - result: `2 passed, 82 deselected in 0.22s`

## 11. Final scope verdict

- `observed`: this slice stayed inside one heuristic/policy seam.
- `observed`: release work remained parked.
- `observed`: no graveyard weight redesign, retry redesign, or state/object work
  was pulled in.
- `inferred`: Slice C-H-4 is ready for local finalize and later manual-branch
  publication/reconciliation if desired.
