# Kernel Math Slice C-H-5 Audit

Date: 2026-03-10

## 1. Repo / Workflow State

- `observed`: branch is `codex/kernel-math-method-hardening`, not `main`.
- `observed`: this is an intentional non-session manual branch, so the correct
  workflow is `finalize`, not `start-session` / `close-session`
  (`AGENTS.md:73-85`).
- `observed`: this pass started from a clean tree on the manual branch.
- `observed`: local `main` still differs from `origin/main`; publish/reconcile
  remains outside this pass.

## 2. Governing Authority

- `AGENTS.md`
- `docs/A2_RELEASE_AND_KERNEL_MATH_PLAN.md`
- `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md`
- `docs/KERNEL_MATH_HARDENING_LEDGER.md`
- `docs/KERNEL_MATH_SLICE_C_H_2_AUDIT.md`
- `docs/ADAPTER_VALIDATION.md`

## 3. Current Grounded Reality

- `observed`: the live assisted OpenAI terminal-state fallback still referenced
  the retired pre-H2 label `misaligned` in
  `cortex_ops_cli/openai_app_server_bridge.py:577-588`.
- `observed`: the committed supplemental assisted-preview capture still records
  the pre-H2 taxonomy in
  `tests/fixtures/adapter_validation/openai/assisted_preview.json:66-69`.
- `observed`: `docs/ADAPTER_VALIDATION.md:82` described
  `assisted_preview.*` as supplemental live proof without qualifying that the
  capture predates the H2 taxonomy rename.
- `observed`: H2 audit surfaces already claimed the old live label was gone from
  `tests/`, which was too broad given the preserved captured evidence artifact in
  `tests/fixtures/adapter_validation/openai/assisted_preview.json:66-69`.

## 4. First-Principles Framing

- `observed`: the hard stop verdict law stayed in `cortex/stop_policy.py:13-79`.
- `observed`: the bounded action set stayed in `cortex/stop_policy.py:106-118`.
- `inferred`: the honest fix is not to rewrite the captured observed payload; it
  is to remove the stale live compatibility branch and tighten repo truth
  surfaces so the legacy capture is scoped correctly.

## 5. Slice Decision Artifact

- `observed`: chosen seam:
  - `cortex_ops_cli/openai_app_server_bridge.py`
  - `tests/test_openai_app_server_bridge.py`
  - `docs/ADAPTER_VALIDATION.md`
  - `tests/fixtures/adapter_validation/openai/assisted_preview.json`
  - `tests/fixtures/adapter_validation/openai/PROVENANCE.json`
  - `tests/test_adapter_validation_contract.py`
  - slice-local audit / ledger truth-sync docs
- `observed`: exact stale primitive to disappear:
  - the legacy `misaligned` fallback branch in assisted OpenAI terminal-state
    classification
  - the unqualified reading of `assisted_preview.*` as current taxonomy proof
- `observed`: invariants that must not move:
  - bounded halt behavior for `stagnant` and terminal identical-gap outcomes
  - raw captured assisted-preview observed fields stay unchanged
  - no stop-policy, stop-runtime, or release-surface drift
- `observed`: strongest nearby alternative that lost:
  - editing the captured observed payload itself to use post-H2 labels, because
    that would falsify the committed evidence instead of truthfully scoping it.

## 6. Implementation

- `observed`: `_assisted_terminal_state(...)` now treats
  `terminal_identical_gap` as the current fallback halt state in
  `cortex_ops_cli/openai_app_server_bridge.py:577-590`.
- `observed`: focused proof now locks that fallback explicitly in
  `tests/test_openai_app_server_bridge.py:1191-1201`.
- `observed`: `docs/ADAPTER_VALIDATION.md:82` now scopes
  `assisted_preview.*` as assisted-surface proof that predates the H2 taxonomy
  rename.
- `observed`: the committed assisted-preview proof now carries that same scope in
  `tests/fixtures/adapter_validation/openai/assisted_preview.json:98` and
  `tests/fixtures/adapter_validation/openai/PROVENANCE.json:58-100`.
- `observed`: contract proof now locks the truth note in
  `tests/test_adapter_validation_contract.py:112-129`.
- `observed`: the H2 audit / ledger claims were narrowed so they no longer imply
  the legacy captured fixture is current taxonomy proof in
  `docs/KERNEL_MATH_SLICE_C_H_2_AUDIT.md:111-120` and
  `docs/KERNEL_MATH_HARDENING_LEDGER.md:1599-1605`.

## 7. Hardening Review

- `observed`: the stale live `misaligned` fallback branch is gone from the
  assisted OpenAI bridge.
- `observed`: current terminal identical-gap behavior is now covered even when
  assisted summary consumers rely on `objective_gap_state` fallback rather than
  `stop_stage`.
- `observed`: the legacy captured assisted-preview artifact still preserves the
  old `moved` label in
  `tests/fixtures/adapter_validation/openai/assisted_preview.json:66-69`, but
  the repo now labels that evidence honestly as historical taxonomy proof only.
- `inferred`: this is a real truth-surface repair, not cosmetic wording, because
  it removes a stale live branch and prevents the repo from silently
  overclaiming what the preserved capture proves.

## 8. Closure Review

- `observed`: the live fallback and proof surfaces now agree on the current H2
  taxonomy boundary.
- `observed`: no blocker-level defect remains inside this seam after the focused
  proof update.
- `inferred`: the broader active-authority mismatch still present in
  `docs/KERNEL_MATH_NOTE.md` remains a separate seam and should not be mixed into
  this closure.

## 9. Verification Commands

- `python3 -m pytest -q tests/test_openai_app_server_bridge.py tests/test_adapter_validation_contract.py`
- `python3 scripts/repo_workflow.py finalize --message "kernel: sync assisted taxonomy truth surfaces"`

## 10. Final Verdict

- `observed`: Slice C-H-5 is the smallest honest fix for the verified stale H2
  taxonomy seam on active OpenAI assisted runtime / proof surfaces.
- `inferred`: the branch is back at a cleaner slice boundary for further Phase C
  candidate selection, although the larger `docs/KERNEL_MATH_NOTE.md` truth-sync
  issue is still open.
