# Kernel Math Slice Audit: C-H-1

Date: 2026-03-09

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

- `observed`: executive recency weighting is computed in
  `cortex/executive.py:68-76`.
- `observed`: the config surface names the controlling parameter
  `halflife_sessions` in `cortex/genome.py:79-88` and
  `cortex/genome.py:264-270`.
- `observed`: before this slice, the live recency relation at the same seam used
  the rational form `1 / (1 + sessions_since / half)`.
- `observed`: that weight directly shaped pruning in
  `cortex/executive.py:148-157`, learned-pattern injection in
  `cortex/executive.py:248-267`, and CLI memory state labeling through the same
  thresholds exercised in `tests/test_executive_layer2.py:80-160` and
  `tests/test_cli.py:650-695`.
- `inferred`: the main dishonesty was not that executive support existed; it was
  that a parameter exposed as a half-life did not implement true repeated
  halving.

## 4. First-principles framing

- `observed`: this slice is about humane support, not hard-stop control.
- `observed`: the hard truth boundary remains owned by `cortex/stop_policy.py`
  and was not a valid target for this slice (`cortex/stop_policy.py:16-88`,
  `cortex/stop_policy.py:115-127`).
- `inferred`: if the kernel exposes a recency parameter as a half-life, the
  smallest honest implementation is to make the decay relation actually obey
  half-life semantics unless doing so would force wider config/runtime churn.
- `observed`: the slice was not allowed to redesign executive memory, alter the
  action set, or reopen release/runtime work.

## 5. Slice decision artifact

- `observed`: chosen seam = executive recency decay relation in
  `cortex/executive.py:68-76`.
- `observed`: target files were:
  - `cortex/executive.py`
  - `tests/test_executive_layer2.py`
  - `tests/test_core.py`
  - `tests/test_cli.py` only if threshold-band assertions needed recalibration
  - slice-local audit/ledger docs
- `observed`: primitive expected to disappear = the old rational decay relation
  masquerading behind `halflife_sessions`.
- `observed`: invariants that had to remain unchanged:
  - hard verdict law in `cortex/stop_policy.py:16-88`
  - bounded action set in `cortex/stop_policy.py:115-127`
  - truthful stuck behavior
  - runtime/public/release surfaces
  - threshold-driven executive support rather than planner-like policy
- `observed`: strongest nearby alternative that lost:
  - `misaligned` naming/policy repair first, because it widens into
    runtime-surface terminology and later state/object work too early
    (`cortex/stop_signals.py:157-169`, `cortex/stop_runtime.py:330-349`)
  - graveyard or retry heuristic calibration first, because those seams are
    still heuristic but do not show as clear a literal math dishonesty at as
    small a blast radius (`cortex/graveyard.py:121-133`, `cortex/retry.py:15-23`,
    `cortex/retry.py:96-112`)

## 6. Implementation

- `observed`: the recency relation now uses true exponential half-life decay in
  `cortex/executive.py:74-75`.
- `observed`: the old rational-decay primitive is gone from the live seam.
- `observed`: the implementation kept the config surface and threshold surfaces
  intact; only the decay relation changed.
- `observed`: exact files changed in the implementation seam were:
  - `cortex/executive.py`
  - `tests/test_executive_layer2.py`
  - `tests/test_core.py`
- `observed`: exact code seam summary at implementation-review time:
  - `cortex/executive.py`: import `math`; replace rational decay with true
    half-life decay
  - `tests/test_executive_layer2.py`: add exact half-life proof
  - `tests/test_core.py`: update session-start executive-memory expectation to
    reflect mathematically honest pruning under the existing threshold

## 7. Hardening review

- `observed`: the new primitive is real, not decorative:
  - `run_decay(...)` still prunes by `effective_weight(...)` at
    `cortex/executive.py:147-157`
  - `get_learned_executive_function(...)` still injects by the same shared
    weight at `cortex/executive.py:248-267`
  - both now consume the new half-life relation because `effective_weight(...)`
    is the shared live seam
- `observed`: the old primitive did not survive underneath in a second helper or
  threshold wrapper.
- `observed`: the implementation changed one humane-support behavior in the live
  kernel path:
  - an old weak executive-memory entry that previously hovered above the prune
    threshold now decays below that threshold and is pruned during session start
    in `tests/test_core.py:402-431`
- `inferred`: this is a coherent consequence of making the half-life relation
  honest, not a separate policy redesign.

## 8. Closure review

- `observed`: the slice did the exact job it claimed:
  - it replaced the mathematically dishonest recency primitive;
  - it did not widen into executive schema, config renaming, graveyard/retry
    work, state/object-model work, runtime work, or release work.
- `observed`: remaining concerns are later-phase, not slice-local blockers:
  - whether executive support should use this exact threshold pair long-term;
  - whether graveyard/retry heuristics deserve the next rationalization slice;
  - whether broader state/object compression should eventually absorb some
    support-state surfaces.
- `inferred`: stopping here is integrity, not fatigue, because keeping the slice
  open would widen it beyond the chosen seam.

## 9. Publish / reconcile verdict

- `observed`: publish/reconcile is not part of this pass.
- `observed`: the correct workflow endpoint for the manual branch is local
  `finalize`, not PR publication by momentum.

## 10. Commands and proof

- `observed`: targeted seam proof:
  - `python3 -m pytest -q tests/test_executive_layer2.py`
  - result: `8 passed in 0.30s`
- `observed`: CLI state-band proof:
  - `python3 -m pytest -q tests/test_cli.py -k 'memory_list_labels_fading_band_as_not_injected'`
  - result: `1 passed, 66 deselected in 0.15s`
- `observed`: config/genome proof:
  - `python3 -m pytest -q tests/test_genome.py`
  - result: `13 passed in 0.03s`
- `observed`: live kernel session-start proof:
  - `python3 -m pytest -q tests/test_executive_layer2.py tests/test_core.py -k 'layer2 or session_start'`
  - result: `34 passed, 58 deselected in 1.66s`

## 11. Final scope verdict

- `observed`: this slice stayed inside one heuristic/policy seam.
- `observed`: release work remained parked.
- `observed`: no broader Candidate B/C/D/E redesign was pulled in.
- `inferred`: Slice C-H-1 is ready for local finalize and later manual-branch
  publication/reconciliation if desired.
