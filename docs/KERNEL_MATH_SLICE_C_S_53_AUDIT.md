# C-S-53 Audit — preserve canonical challenge deficits when typed report entries are absent

Date: 2026-03-11

`status`

- landed on `codex/kernel-math-method-hardening`
- bounded implementation slice under the active kernel-first pre-critique
  program

`repo / workflow state`

- `observed`: branch `codex/kernel-math-method-hardening`
- `observed`: explicit non-session manual branch
- `observed`: local `main` still differs from `origin/main`
- `observed`: release remains parked and subordinate

`authority surfaces read`

- `AGENTS.md`
- `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`

`clean-boundary read`

- `observed`: after `C-S-52`, the obvious packaging primitive had already moved
  off the returned invariant evidence boundary, and no stronger returned-kernel
  compression primitive beat the strongest theorem-facing candidate.
- `observed`: the strongest remaining live primitive sat in
  `build_objective_gap_signature(...)`, where a report-present challenge surface
  could still erase canonical challenge deficits if typed `gap_entries` were
  absent even though category-level missing/unverified/uncheckable witnesses
  were still present.
- `inferred`: that made theorem/proof pressure stronger than the next packaging
  or semantic-compression seam from the true post-`C-S-52` boundary.

`candidate comparison`

- `A` won: the strongest theorem/proof-facing move was deficit
  soundness/canonicality on the challenge side.
- `B` lost: `stop_stage` and `recommend_revert` remain irreducible claim-core
  fields, and no stronger critic-visible primitive remained inside the returned
  kernel object itself.
- `C` lost: no remaining returned evidence carrier crossed the boundary with a
  stronger dead post-run scaffold than the challenge canonicality defect.

`chosen seam`

- tighten `_challenge_gap_entries(...)` so report-present typed challenge
  `gap_entries` stay authoritative when present;
- when typed challenge entries are absent, derive canonical challenge deficit
  entries from the report's `missing_categories`, `unverified_categories`, and
  `uncheckable_categories`;
- prove that report-present challenge witnesses can no longer erase canonical
  deficits merely by omitting typed entries.

`target files`

- `cortex/stop_signals.py`
- `tests/test_stop_signals.py`
- `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`
- `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`
- `docs/KERNEL_MATH_PAPER_DRAFT.md`
- `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`

`primitive expected to disappear`

- report-present challenge deficit erasure when typed `gap_entries` are absent

`invariants that must not move`

- report-present typed challenge `gap_entries` remain authoritative when present
- the returned stop boundary shape remains `StopPathOutcome(kernel=..., evidence=...)`
- outward payload fields and adapter-facing meaning remain materially unchanged
- challenge deficit continuity remains typed inside the canonical gap signature

`what changed`

- `observed`: `_challenge_gap_entries(...)` now falls back to
  `missing_categories`, `unverified_categories`, and `uncheckable_categories`
  only when report-present typed challenge `gap_entries` are absent in
  `cortex/stop_signals.py:218-238`
- `observed`: focused stop-signal tests now prove both sides of the rule:
  report-present typed challenge entries stay authoritative when present, and
  category-level witnesses now induce canonical entries when typed entries are
  absent in `tests/test_stop_signals.py:567-635`
- `observed`: active docs now record a bounded deficit soundness/canonicality
  proof surface rather than leaving this as a theorem-only aspiration

`commands and proof`

- `python3 -m pytest -q tests/test_stop_signals.py -k "challenge_entries or objective_gap_signature"`
- `python3 -m pytest -q tests/test_stop_signals.py`
- `python3 -m pytest -q tests/test_stop_runtime.py`
- `python3 -m pytest -q tests/test_core.py -k "stop or on_stop or objective_gap or recommend_revert or proceed or feedback_mode or terminate_session or invariant_report"`
- `python3 -m pytest -q tests/test_requirements.py tests/test_gemini_hooks_bridge.py tests/test_openai_app_server_bridge.py tests/test_adapters.py tests/test_adapter_validation_contract.py tests/test_adapter_validation_fixture_hygiene.py tests/test_adapter_validation_fixture_provenance.py`
- `python3 -m pytest -q tests/test_docs_hygiene.py tests/test_kernel_density_targets.py`

`verdict`

- `observed`: this slice does not claim full deficit soundness proof, but it
  closes one real canonicality hole on the challenge side.
- `observed`: a report-present challenge surface can no longer erase canonical
  deficits merely by omitting typed `gap_entries` while still declaring
  missing, unverified, or uncheckable category witnesses.
- `inferred`: that gives the kernel a stronger bounded proof surface an outside
  critic can inspect directly in code and tests, without widening into adapter
  redesign or another boundary repackaging pass.
