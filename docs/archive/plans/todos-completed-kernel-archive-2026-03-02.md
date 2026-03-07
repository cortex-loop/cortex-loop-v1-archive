# TODOs Completed Kernel Archive (2026-03-02)

Status: archived reference
Source commit: 680fd1e
Source file: `todos.md`

This document is historical record only.
Active planning authority remains `todos.md`.

The content below was moved from `todos.md` during NQ-8 spring-clean to reduce active-planning bloat while preserving full completion detail.

## 0) Archived Completed Work (Do Not Re-Open)

These tracks are completed and evidenced:
- [x] Hook lifecycle + kernel loop operational (`SessionStart`, `PreToolUse`, `PostToolUse`, `Stop`).
- [x] Invariant/challenge/graveyard/foundation subsystems wired and tested.
- [x] TOML genome migration complete (`cortex.toml`, stdlib `tomllib`, Python 3.11+).
- [x] CLI bootstrap/check flows implemented (`init`, `check`, `graveyard`, `repomap`).
- [x] Repo-map artifact contract stabilized (`repomap_artifact_v1`) and CLI JSON contract fixed.
- [x] Tiny-kernel hardening track (TR-0..TR-5) complete with evidence in `docs/evidence/tiny-kernel/`.
- [x] P1 alpha acceptance evidence created (anonymized summary in `docs/evidence/WEEKLY_ROLLUP_2026-02-27.md`).
- [x] P2/P3/P4 completion records and evidence are present.

## 1) Core Reliability Program (Active)

Program objective:
- Keep Cortex small while making enforcement more reliable.
- Replace brittle inference paths with explicit contracts.
- Back claims with reproducible evidence.

Design rules:
- No policy hidden in prompt prose; enforcement must be machine-checkable.
- Keep runtime dependency-free in core path unless a strict optional profile is justified.
- Every new rule has a regression test + explicit failure mode.
- Prefer deleting code over adding code when behavior can be preserved.

Current reality baseline (scripted snapshot, 2026-03-02):
- `todos.md` size: 1083 lines.
- Checkbox counts: 579 total / 126 open / 453 complete.
- Hot-file pressure: `cortex/core.py` remains at compression target boundary (`580 LOC` vs `<= 580` target).
- Ownership overlap risk exists between `KM-*` implementation owners and PR-5 critique tracking.
- Completed-track protocol ambiguity has been archived; continuous enforcement remains required via mechanical checks.

### Sprint 1 — Kernel Compression + Contract-First Stop Channel

Target outcome:
- `core.py` returns to orchestration role.
- Stop contract/source resolution and revert policy become standalone modules.

Implementation:
- [x] Add `cortex/stop_contract.py` to centralize stop field resolution and structured-source policy.
- [x] Add `cortex/stop_policy.py` to centralize deterministic status/revert decisions.
- [x] Refactor `CortexKernel.on_stop` to use those modules.
- [x] Keep stop response contract backward-compatible.
- [x] Add dedicated tests:
  - [x] `tests/test_stop_contract.py`
  - [x] `tests/test_stop_policy.py`
- [x] Add native submit path design note (`cortex_submit_task(...)`) to replace trailer dependency long-term (`docs/NATIVE_STOP_SUBMIT_DESIGN.md`).

Acceptance evidence:
- [x] `docs/evidence/genius-sprint1/line-counts-before-after.txt`
- [x] `docs/evidence/genius-sprint1/behavior-compat-notes.md`
- [x] `pytest -q` + `ruff check` logs captured in evidence folder.

Sprint 1 status:
- [x] Completed

### Sprint 2 — Matching, Safety, and Resilience

Target outcome:
- Better repeat-failure detection, safer invariant execution boundaries, and resilient store writes.

Sprint 2 archive reference:
- `docs/archive/plans/SPRINT2_FIRST_TIME_RIGHT_PLAN.md` (historical only)

Sprint 2 gates:
- [x] Gate 0 baseline lock artifacts captured (`docs/evidence/genius-sprint2/00-*`).
- [x] Workstream A complete (graveyard quality + deterministic behavior + evidence).
- [x] Workstream B complete (container preflight checks + evidence).
- [x] Workstream C complete (store dedup + lock stress + evidence).
- [x] Workstream D complete (compression pass + final line budget + summary).
- [x] Sprint 2 closeout complete (`pytest -q` + `ruff` + `todos` links updated).

Implementation:
- [x] Graveyard semantic uplift (normalized tokens + semantic overlap signal).
- [x] Add optional FTS5/BM25 path for semantic retrieval when available, with deterministic fallback.
- [x] Add invariant execution modes (`host`/`container`) with config and tests.
- [x] Add SQLite lock retry/backoff for write paths.
- [x] Add store write helper de-duplication pass (remove repeated lambda write patterns).
- [x] Add `cortex check` container-mode preflight warnings (engine presence, actionable output).
- [x] Add Sprint 2 mandatory compression pass to hit net line budget target.

Acceptance evidence:
- [x] `docs/evidence/genius-sprint2/graveyard-quality-cases.md`
- [x] `docs/evidence/genius-sprint2/container-mode-checks.md`
- [x] `docs/evidence/genius-sprint2/sqlite-lock-stress.md`
- [x] `docs/evidence/genius-sprint2/99-final-lines.txt`
- [x] `docs/evidence/genius-sprint2/summary.md`

### Sprint 3 — Agent-Agnostic Ingestion + Aider Parity Gates

Target outcome:
- Kernel is adapter-driven and parity claims are evidence-backed.

Implementation:
- [x] Add adapter boundary (`cortex/adapters.py`) + Claude adapter.
- [x] Add minimal `AiderAdapter` normalization implementation.
- [x] Add adapter contract tests shared across providers.
- [x] Complete parity gates from `docs/REPOMAP_PARITY_CRITERIA.md` (see Section 2 for canonical checklist + evidence links).

Acceptance evidence:
- [x] `docs/evidence/parity/parity-exit-report.md`
- [x] 5+ normalized baseline-vs-enabled packets (compact packet format).

### Sprint 4 — Share-Grade OSS Discipline

Target outcome:
- Repo is externally auditable and reproducible without handholding.

Implementation:
- [x] Publish hard “works now vs not yet” table in README.
- [x] Add contribution policy requiring evidence-backed changes.
- [x] Add release checklist (tests/lint/contracts/evidence).
- [x] Produce one clean-environment reproduction walkthrough.
- [x] Post-Sprint hardening pass completed:
  - [x] Host invariant pytest fallback + `cortex check` preflight mismatch detection.
  - [x] Reuse SessionStart foundation snapshot in PreToolUse (avoid repeated churn subprocess scans).
  - [x] Stop missing-coverage guidance now matches fallback policy config.
  - [x] Hook entrypoints deduplicated with shared runner while preserving module command surface.

Acceptance evidence:
- [x] `docs/evidence/release-v1/repro-walkthrough.md`
- [x] `docs/evidence/release-v1/release-checklist-green.md` (Sprint 4 checklist run green; public tagging remains gated in PR-8).

## 1A) Kernel Magic Program (Immediate, Active)

Program objective:
- Keep Cortex kernel tiny while increasing quality pressure.
- Reduce execution-context waste in hook I/O and persisted state.
- Enforce determinism under concurrency and prevent claim drift by machine checks.
- Ship only changes that are measurable, test-backed, and line-budgeted.

Scope lock:
- No new external dependencies in this program.
- No broad framework abstractions.
- Keep backward compatibility for hook response contract by default (`compat-first`).

### Critical Path (execution order, active)
- [x] `KM-1` Context budget hardening (hook + store).
- [x] `KM-2` Retry determinism under parallelism.
- [x] `KM-8` Truth automation (status + evidence integrity).
- [x] `KM-9` Kernel compression gate (`core.py` <= 580 LOC target + adapter/parser trimming).

### KM-0 — Program guardrails
- [x] Add hard runtime line budget for this program: net `cortex/` delta must be <= +120 LOC total; any overage requires equal or greater removals.
- [x] Add per-step evidence rule: no task marked complete without packet + tests + lint.
- [x] Add explicit non-goal: no new “full parity” claims beyond current scoped Aider workflow parity.
- [x] Define gate precedence explicitly: `1B` per-batch gates are authoritative when stricter; `KM-0` budget remains cumulative envelope.
- [x] Add `tools/todos_contract_check.py` to enforce:
  - [x] completed sections contain no open implementation checkboxes,
  - [x] duplicate implementation checkbox text is rejected,
  - [x] stale scripted baseline block values are detected.
- [x] Add graft keep/cut rubric for post-parity hardening across all three graft streams (`Aider`, `SWE-agent ACI`, `LangGraph checkpoints`):
  - [x] keep: adapter boundary (`EventAdapter`, `AiderAdapter`, `ClaudeCodeAdapter`) as provider-agnostic ingest seam.
  - [x] keep: deterministic retry classifier + atomic retry consumption contract.
  - [x] keep: deterministic tool blocklist gate in `PreToolUse`.
  - [x] keep: SessionStart `repomap` response key as a stable contract dependency, with deterministic `status=not_executed` kernel policy.
  - [x] keep: synthetic SessionStart `RepoMap` event emission (`status=not_executed`) for event-stream observability continuity.
  - [x] trim: remove unused retry helpers not used by runtime decision path.
  - [x] trim: remove repomap CLI flags that do not alter runtime behavior.
  - [x] trim: reduce optional parser-profile defaults to minimum set required by parity claim.
    - Evidence: `docs/evidence/kernel-magic/km9-compression.md` (profile-default minimization section).
  - [x] verify retry trim decision via import trace command:
    - [x] `rg -n "from \\.retry import|RetryBudget|evaluate_retry|RetryVerdict|classify_failure" cortex tests`
  - [x] retry.py cut decision: remove test-only APIs (`RetryBudget`, `evaluate_retry`) and keep runtime-used classifier/verdict.
  - [x] verify each trim with `pytest -q`, `ruff check cortex tests tools`, `todos_contract_check`, `truth_check`.
  - [x] publish one packet: `docs/evidence/kernel-magic/km0-aider-graft-keep-cut.md` with before/after runtime LOC and kept-vs-cut rationale.
  - [x] `SWE-agent ACI` boundary lock: keep corrective retry classification primitives; reject import of full ACI command/environment stack into kernel runtime.
  - [x] `LangGraph` boundary lock: keep SQLite authority and shadow-learning evidence only; reject graph runtime/orchestrator cutover in kernel path without dedicated parity evidence.

### KM-1 — Context budget hardening (hook + store)
- [x] Add event payload compaction before persistence for large free-text fields (`last_assistant_message`, `stdout`, `stderr`, `output`, `message`) with deterministic truncation + metadata (`original_len`, `truncated`, `sha256`).
- [x] Preserve required enforcement fields in compacted payloads (must not break stop/challenge/requirement logic).
- [x] Keep hook response schema backward-compatible; reduce overhead without removing required keys by default.
- [x] Add optional minimal hook-response mode (default off) that omits `config` for low-context execution paths while preserving compat-first defaults.
- [x] Normalize response path fields to repo-relative values where possible.
- [x] Add payload-size regression tests and witness-context integrity tests.
- [x] Acceptance target: large stop payload no longer stores raw full message body; compact metadata recorded deterministically.
- [x] Evidence packet: `docs/evidence/kernel-magic/km1-context-budget.md`.

### KM-2 — Retry determinism under parallelism
- [x] Replace retry budget read-then-write path with atomic consume semantics in store.
- [x] Make retry consume source-of-truth independent from non-atomic event counting.
- [x] Keep existing retry behavior contract (bounded retry + hard-stop classes).
- [x] Make `RetryConsume` event logging audit-only (non-authoritative) once atomic budget state exists; no budget decisions may depend on event counting.
- [x] Add threaded and multi-process tests proving `max_retries` cannot be exceeded under race.
- [x] Acceptance target: with `max_retries=3`, concurrent failures consume at most 3 retries.
- [x] Evidence packet: `docs/evidence/kernel-magic/km2-retry-atomicity.md`.

### KM-3 — Stop source robustness (strict by construction)
- [x] Persist explicit stop payload source for every stop decision (`native`, `payload.cortex_stop`, `message_fallback`).
- [x] In strict mode, enforce rejection of `message_fallback` path.
- [x] Add fallback-rate reporting to evidence with target `message_fallback = 0` for strict runs.
- [x] Keep advisory mode behavior explicit and documented.
- [x] Acceptance target: strict-mode tests prove fallback rejection and deterministic outcome.
- [x] Evidence packet: `docs/evidence/kernel-magic/km3-stop-source-robustness.md`.

### KM-4 — Secure-by-default execution profile
- [x] Make `cortex init` default profile `untrusted` (container mode).
- [x] Enforce `untrusted + host` as hard error in runtime checks and `cortex check`.
- [x] Keep migration path for existing trusted-host projects with explicit warning.
- [x] Acceptance target: trusted-host pass, untrusted-host block, untrusted-container pass.
- [x] Evidence packet: `docs/evidence/kernel-magic/km4-secure-defaults.md`.

### KM-5 — SQLite support envelope lock
- [x] Publish explicit SQLite envelope with measurable thresholds (sequential/low-parallel supported, beyond-threshold escalation path).
- [x] Add stress tests with p95 write latency, lock retry rate, lock failure rate.
- [x] Add staged escalation policy by evidence only (retry tuning -> optional single-writer -> external adapter).
- [x] Acceptance target: envelope thresholds are documented and reproducible.
- [x] Evidence packet: `docs/evidence/kernel-magic/km5-sqlite-envelope.md`.

### KM-6 — Foundation resilience guarantees
- [x] Enforce graceful degradation for missing git binary and churn timeout (`git_available=false`, advisory warning only).
- [x] Add hard timeout for churn subprocess path (`<= 1500ms`).
- [x] Keep one-churn-scan-per-session behavior and prove it with tests.
- [x] Acceptance target: zero unhandled exceptions across missing-git/timeout fixtures and advisory quality retained.
- [x] Evidence packet: `docs/evidence/kernel-magic/km6-foundation-resilience.md`.

### KM-7 — Graveyard precision thresholds
- [x] Add benchmark fixture set for graveyard matching quality.
- [x] Track false-negative and false-positive rates with locked thresholds (`FN <= 0.20`, `FP <= 0.20`).
- [x] Add regression gate that fails on threshold drift.
- [x] Acceptance target: thresholded quality is measurable and stable (drift > `0.05` versus locked baseline fails).
- [x] Evidence packet: `docs/evidence/kernel-magic/km7-graveyard-quality.md`.

### KM-8 — Truth automation (status + evidence integrity)
- [x] Add mechanical check that numeric claims in evidence docs match generated artifacts (test counts, timings, run IDs).
- [x] Extend status-consistency gate to validate parity/completion claims across truth docs.
- [x] Fail CI on stale numeric/status claims.
- [x] Acceptance target: intentionally stale fixture fails; current docs pass.
- [x] Evidence packet: `docs/evidence/kernel-magic/km8-truth-automation.md`.

### KM-9 — Kernel compression gate
- [x] Add explicit complexity gate for `cortex/core.py` (target <= 580 LOC after program completion).
- [x] Require extraction/deletion when new logic would raise core complexity without net reliability gain.
- [x] Trim Aider adapter alias surface to documented event names required for parity coverage; unknown aliases must fail predictably and emit explicit warnings.
- [x] Move long-tail tree-sitter language suffix support behind an opt-in profile; keep default language set focused on required parity/primary targets.
- [x] Add final before/after line ledger and rationale packet.
- [x] Add delta metrics in final packet: alias-count reduction and default-language-count reduction versus `SC-0` baseline (target `>= 30%` each), with parity fixture pass retention.
- [x] Acceptance target: `core.py <= 580 LOC` and SC-4 runtime delta `<= 0 net` while reliability tests stay green.
- [x] Historical NQ-6 floor snapshot recorded runtime net negative and `core.py <= 540 LOC` (`517` at NQ-6 closeout); active NQ-7 guard is enforced by runtime budget test (`core.py <= 580`).
- [x] Evidence packet: `docs/evidence/kernel-magic/km9-compression.md`.

## 1B) Surgical Convergence Program (Completed, Reference Only)

Purpose:
- Converge high-delta local work onto clean mainline safely.
- Keep kernel minimal while preserving proven reliability gains.
- Close high-risk critique areas through deterministic, test-backed gates.

Hard policy:
- No broad rewrites; selective import only.
- No new runtime dependencies.
- Implementation ownership for risk fixes remains `KM-*`; this section orchestrates sequencing and acceptance only.
- No completion claim without packet + tests + lint + truth check.

Operational safety controls (best-practice):
- Short-lived convergence branches only (`<= 72h`) and frequent rebase onto `origin/main`.
- Contract-impact changes require a small ADR note in the corresponding packet.
- No merge without required checks + review (including CODEOWNERS where applicable).

### Critical Path (mandatory order)
1. `SC-0` Baseline lock and diff manifest.
2. `SC-1` Runtime import (minimal surface).
3. `SC-2` Determinism/security hardening (`KM-3`, `KM-4`, `KM-5`).
4. `SC-3` Stability quality hardening (`KM-6`, `KM-7`).
5. `SC-4` Compression and scope trim (`KM-9`).
6. `SC-5` Truth/public synchronization and release gates.

### LOC Gates (hard)
- Per execution batch runtime delta target: `<= +80 net` (`cortex/` only).
- If runtime delta exceeds `+80`, require equal-or-greater runtime removals in the same batch.
- Batch touching more than 3 runtime files is blocked unless explicitly allowed by task ID.
- Every batch evidence packet must include `git diff --numstat`.

### Risk Gates (hard)
- Every `SC-*` task must map to at least one risk ID and at least one deterministic test.
- No status update until these commands pass in the same run packet:
  - `.venv/bin/pytest -q`
  - `.venv/bin/ruff check cortex tests tools`
  - `python3 tools/truth_check.py --root .`
  - `python3 tools/todos_contract_check.py --root .`

### Risk Register (owner + metric + evidence)

| Risk ID | Risk | Owner | Acceptance metric | Evidence packet | Blocking |
|---|---|---|---|---|---|
| `R-STOP-1` | Stop-source brittleness | `KM-3` | Strict mode rejects `message_fallback` deterministically | `docs/evidence/kernel-magic/km3-stop-source-robustness.md` | Yes |
| `R-SEC-1` | Host execution risk in untrusted repos | `KM-4` | `untrusted+host` blocked; trusted-host and untrusted-container matrix green | `docs/evidence/kernel-magic/km4-secure-defaults.md` | Yes |
| `R-SQL-1` | SQLite concurrency/lock boundary | `KM-5` | Envelope thresholds published; stress tests meet lock/error bounds | `docs/evidence/kernel-magic/km5-sqlite-envelope.md` | Yes |
| `R-FND-1` | Foundation git dependency/latency degradation | `KM-6` | Missing git + timeout paths degrade advisory-only with no exceptions | `docs/evidence/kernel-magic/km6-foundation-resilience.md` | Yes |
| `R-GRV-1` | Graveyard FN/FP drift | `KM-7` | FN/FP thresholds locked and enforced via regression gate | `docs/evidence/kernel-magic/km7-graveyard-quality.md` | Yes |
| `R-ARC-1` | Kernel growth / alias/profile sprawl | `KM-9` | `core.py <= 580 LOC` and explicit alias/profile reductions recorded | `docs/evidence/kernel-magic/km9-compression.md` | Yes |
| `R-DOC-1` | Evidence/status drift | `KM-8` | Numeric and status drift checks pass in CI | `docs/evidence/kernel-magic/km8-truth-automation.md` | No (continuous gate) |

### SC-0 — Baseline Lock (Diff Truth)
- [x] Generate file-level import manifest against `origin/main` with keep/drop rationale.
- [x] Record runtime/test/docs deltas by category.
- [x] Mark must-keep runtime surfaces and drop/defer surfaces.
- [x] Capture scripted baseline snapshot (`lines`, `checkbox counts`, `core.py LOC`) and validate with `tools/todos_contract_check.py`.
- [x] Evidence: `docs/evidence/convergence/sc0-baseline-lock.md`.

### SC-1 — Surgical Runtime Import
- [x] Import only approved runtime deltas onto clean branch from `origin/main`.
- [x] Import only tests that directly prove imported runtime behavior.
- [x] Exclude speculative/non-critical expansions.
- [x] Evidence: `docs/evidence/convergence/sc1-import.md`.

### SC-2 — Determinism + Security Hardening
- [x] Complete `KM-3` stop source provenance + strict fallback rejection.
- [x] Complete `KM-4` secure-by-default init/runtime profile enforcement.
- [x] Complete `KM-5` SQLite envelope + measured escalation policy.
- [x] Evidence: `docs/evidence/convergence/sc2-determinism-security.md`.

### SC-3 — Stability / Resilience Hardening
- [x] Complete `KM-6` foundation graceful degradation + timeout guarantees.
- [x] Complete `KM-7` graveyard quality thresholds + regression gate.
- [x] Evidence: `docs/evidence/convergence/sc3-stability.md`.

### SC-4 — Kernel Compression Gate
- [x] Complete `KM-9` explicit cuts:
  - [x] Adapter alias surface minimization.
  - [x] Long-tail parser profile moved behind opt-in.
  - [x] Core orchestration decomposition and deletions.
- [x] Achieve `cortex/core.py <= 580 LOC`.
- [x] Evidence: `docs/evidence/convergence/sc4-compression.md` + line ledger.

### SC-5 — Truth + Public Sync
- [x] Cross-doc status sync (`todos.md`, `README.md`, `docs/SHARE_STATUS.md`, `docs/RELEASE_CHECKLIST.md`).
- [x] Ensure no contradictory claims remain.
- [x] Add final convergence exit report with PASS/FAIL by `SC-*` gate.
- [x] Evidence: `docs/evidence/convergence/sc5-exit-report.md`.

### Contract-Impact Interfaces (must be tracked under `SC-*`/`KM-*`)
1. Stop metadata/report interface:
- [x] Add `stop_source` enum (`native`, `payload.cortex_stop`, `message_fallback`).
- [x] Enforce strict-mode rejection of `message_fallback`.
2. Init/check runtime policy:
- [x] Enforce profile-aware secure defaults (`untrusted` default + host restrictions).
3. Store retry contract:
- [x] Atomic retry consumption remains authoritative; events are audit-only.
4. Kernel response contract:
- [x] Compat-first default retained; minimal mode explicit and tested.
5. Truth automation tooling:
- [x] Numeric/status claims remain machine-validated.

### Required Test Matrix (SC acceptance)
- [x] Stop-source strict rejection path and advisory fallback path (`tests/test_core.py`).
- [x] Secure profile matrix: trusted-host pass, untrusted-host block, untrusted-container pass (`tests/test_cli.py`, `tests/test_invariants.py`).
- [x] Threaded and multi-process retry hard-cap enforcement (`tests/test_store.py`).
- [x] SQLite envelope stress thresholds (latency + lock failure metrics) (`tests/test_store.py` stress tests).
- [x] Foundation missing git + timeout graceful behavior (`tests/test_foundation.py`).
- [x] Graveyard FN/FP regression thresholds (`tests/test_graveyard.py`).
- [x] Core compression guard test (fails if target exceeds budget/LOC gate) (`tests/test_core_size_gate.py`).
- [x] Truth drift fixture fail/pass (mandatory across all phases) (`tests/test_truth_check.py`, `tools/todos_contract_check.py`).

### Evidence and Reporting Requirements (SC packet set)
- [x] `docs/evidence/convergence/sc0-baseline-lock.md`
- [x] `docs/evidence/convergence/sc1-import.md`
- [x] `docs/evidence/convergence/sc2-determinism-security.md`
- [x] `docs/evidence/convergence/sc3-stability.md`
- [x] `docs/evidence/convergence/sc4-compression.md`
- [x] `docs/evidence/convergence/sc5-exit-report.md`

Packet content minimum (each packet):
- Command list.
- `git diff --numstat`.
- Runtime/test/docs delta summary.
- Risks addressed.
- Unresolved risks.
- Rollback procedure and rollback verification result.

### Sequencing and Gate Logic (decision complete)
1. No implementation task starts before `SC-0` is complete.
2. `SC-1` must finish before new runtime feature work.
3. `SC-2` and `SC-3` may run in parallel only after `SC-1` passes full gates.
4. `SC-4` is mandatory before any ready/public claim.
5. `SC-5` is required before merge to main or release tagging.
6. If any gate fails, status remains `in-progress`; no doc may mark `complete`.

### Assumptions and Defaults
- [x] Work is coordinated from clean `origin/main` baseline with selective import.
- [x] Kernel-first risk burn-down has priority over pack/public polish tracks.
- [x] No new runtime dependencies in this convergence program.
- [x] Existing completed parity claims remain valid unless disproven by new evidence.
- [x] `todos.md` remains single source of truth; other docs are synchronized outputs.

### Success Criteria (program-level)
- [x] `core.py` at or below target LOC.
- [x] All `SC-*` packets present and green.
- [x] All KM risk owners either `complete` or explicitly `deferred` with thresholds.
- [x] Zero contradictory status claims across truth docs.
- [x] Full gate suite green on clean branch:
  - [x] `.venv/bin/pytest -q`
  - [x] `.venv/bin/ruff check cortex tests tools`
  - [x] `python3 tools/truth_check.py --root .`

## 2) Aider Graft Parity Gates (Canonical, Completed)

Source of truth:
- `docs/REPOMAP_PARITY_CRITERIA.md`
- Historical completeness only; no further runtime surface is justified by parity by default.

Parser policy (new, explicit):
- Operational mode may keep deterministic heuristic fallback for bootstrap/non-blocking behavior.
- Parity completion does **not** accept regex/heuristic-only parsing as sufficient.
- "Aider parity complete" requires tree-sitter-backed structural parsing in parity runs.

Gates (historical result):
- [x] Quality gate: 3 production-like repos, top-10 relevance >= 80% each.
- [x] Stability gate: median <=2s, p95 <=5s, non-blocking SessionStart under timeout pressure.
- [x] Regression gate: fixture breadth + ranking regression coverage maintained.
- [x] Testing gate: >=5 comparable baseline-vs-enabled runs with outcome-linked decisions.
- [x] Exit packet: gate-by-gate PASS/FAIL in `parity-exit-report.md`.
- [x] Parser integrity gate (for parity claim):
  - [x] Add a parity profile that requires tree-sitter deps to be present.
  - [x] Fail parity runs when tree-sitter deps are missing (do not silently downgrade to heuristic mode).
  - [x] Add syntax-stress fixtures (nested exports, multiline constructs, unconventional syntax) across TS/Python/mixed repos with repo-level evidence packets.
    - [x] Unit-level parser stress probes added in `tests/test_repomap.py`.
  - [x] Record regex/fallback miss cases vs tree-sitter success cases in evidence packet.
  - [x] Require parser backend + dependency state in parity report metadata.

Completed execution contract (compact, canonical):
- [x] Standardized packet format + scaffolds established (`docs/evidence/parity/step1/TEMPLATE.md`).
- [x] Anonymized evidence discipline enforced (`project_a`..`project_e`, no local absolute paths).
- [x] Comparable runs enforced for all packets (baseline/parity, same scope, 3 runs, median/worst timings).
- [x] Objective relevance scoring locked (`len(top10 ∩ expected_set) / 10`, threshold `>=0.80` per repo).
- [x] Parser integrity proof captured per packet (backend/deps metadata + regex-miss/tree-sitter-success snippet).
- [x] Regression matrix completed across all 5 packets (`docs/evidence/parity/step2/regression-matrix.md`).
- [x] Exit report finalized with gate-by-gate status (`docs/evidence/parity/parity-exit-report.md`).

Evidence retention policy (compact + reproducible):
- [x] In git: packet markdown extracts only (timings, parser stats, top-10, score, provenance checksum line).
- [x] Out of git: raw run bundles retained locally/release artifacts and referenced by `bundle_id` + `sha256` in each packet.

### Next Track — Non-Repo-Map Aider Workflow Parity (Complete)

Purpose:
- Convert "Aider adapter alpha/minimal" into evidence-backed workflow parity without bloating core.
- Execute in narrow slices so Claude sessions do not sprawl.
- Optimization + transfer execution authority: `docs/AIDER_PARITY_MAIN_TRANSFER_PLAN.md` (integration -> main import gates).

Current status snapshot (must stay true until changed by evidence):
- [x] Aider adapter maturity beyond normalized event surface. Evidence: `docs/evidence/aider-workflow/aw1-adapter-contract.md`.
- [x] Non-repo-map Aider workflow parity. Evidence: `docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md`.
- [x] ACI retry loop graft (backlog #2). Evidence: `docs/evidence/aider-workflow/aw2-retry-loop.md`.
- [x] Tool blocklist graft (backlog #3). Evidence: `docs/evidence/aider-workflow/aw3-tool-blocklist.md`.
- [x] SQLite state engine graft (backlog #4, deferred with thresholds). Evidence: `docs/evidence/aider-workflow/aw5-state-engine-decision.md`.
- [x] Tree-sitter language pack expansion (backlog #5). Evidence: `docs/evidence/aider-workflow/aw4-language-pack.md`.

Definition of done for this track:
- [x] Aider adapter behavior is contract-tested beyond simple alias normalization.
- [x] At least 3 workflow parity packets show comparable outcomes (not just repo-map).
- [x] ACI retry + blocklist behavior is deterministic and regression-tested.
- [x] A clear decision packet exists for SQLite state-engine graft (`implement now` or `defer with rationale`).
- [x] Share-status docs updated atomically with evidence links.

Archived historical protocol (non-actionable, execution moved to Section `1B`):
- One step per session (no multi-graft sessions).
- Runtime touch budget target was <=3 runtime files unless explicitly approved.
- Runtime LOC target was <=80 net, with explicit approval above that threshold.
- No status-claim edits were allowed before tests + evidence packets.
- Each step closed with focused tests + full gates + one evidence packet.

Step order (mandatory):
- [x] `AW-0` Contract freeze:
  - [x] Publish `docs/AIDER_WORKFLOW_PARITY_CRITERIA.md` (scope, gates, non-claims).
  - [x] Add packet template: `docs/evidence/aider-workflow/TEMPLATE.md`.
  - [x] No runtime code changes in this step.
- [x] `AW-1` Adapter maturity:
  - [x] Expand `AiderAdapter` event/payload normalization to documented contract.
  - [x] Add tests for alias coverage, malformed payload handling, and deterministic defaults.
  - [x] Evidence packet: `docs/evidence/aider-workflow/aw1-adapter-contract.md`.
- [x] `AW-2` ACI retry loop (minimal kernel-fit):
  - [x] Implement bounded corrective retry semantics for retryable tool-failure classes only.
  - [x] Add hard-stop behavior for non-retryable/policy failures.
  - [x] Add regression tests proving retry budget enforcement.
  - [x] Harden retry budget for hook-per-process execution by deriving consumed attempts from persisted `RetryConsume` events (removes process-local drift).
  - [x] Remove adapter fallback `session_id = "unknown"` injection to prevent cross-task session collapse when providers omit IDs.
  - [x] Evidence packet: `docs/evidence/aider-workflow/aw2-retry-loop.md`.
- [x] `AW-3` Tool blocklist:
  - [x] Add deterministic denylist for interactive/hanging tool invocations.
  - [x] Add config surface + tests for allow/deny behavior.
  - [x] Evidence packet: `docs/evidence/aider-workflow/aw3-tool-blocklist.md`.
- [x] `AW-4` Tree-sitter language pack expansion:
  - [x] Expand parser coverage set for priority languages.
  - [x] Add parser/quality regression tests and one mixed-language packet.
  - [x] Evidence packet: `docs/evidence/aider-workflow/aw4-language-pack.md`.
- [x] `AW-5` SQLite state-engine decision gate:
  - [x] Run stress/replay packet against current store path.
  - [x] Decide: keep current SQLite path with limits vs implement checkpoint/state-engine graft now.
  - [x] If deferred, publish explicit thresholds that trigger future cutover.
  - [x] Evidence packet: `docs/evidence/aider-workflow/aw5-state-engine-decision.md`.
- [x] `AW-6` Exit report:
  - [x] Publish `docs/evidence/aider-workflow/aider-workflow-parity-exit-report.md` with gate-by-gate PASS/FAIL.
  - [x] Update `README.md`, `docs/SHARE_STATUS.md`, and `todos.md` in one commit.

