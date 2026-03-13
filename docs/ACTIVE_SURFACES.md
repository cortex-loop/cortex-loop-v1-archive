# Active Surfaces

This file is the source-of-truth authority map for what is product-critical versus internal support material.

## 0) Read Route And Authority Ladder

Use this order when auditing or planning work so active authority, closed
programs, and critique packets do not get mixed together.

Read route:

1. `AGENTS.md`
2. `docs/ACTIVE_SURFACES.md`
3. active product/runtime authority for the task:
   - launch/runtime status: `docs/LAUNCH_PLAN.md`, `docs/ALPHA_RELEASE_PLAN.md`,
     `docs/INSTALL.md`, `docs/ADAPTERS.md`, `docs/ADAPTER_VALIDATION.md`,
     `docs/CORTEX_REALIZATION_MODEL.md`
   - kernel-math technical authority:
     `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`,
     `docs/KERNEL_MATH_MASTER_PLAN.md`,
     `docs/KERNEL_MATH_HARDENING_LEDGER.md`,
     `docs/KERNEL_MATH_FINAL_CORE_PLAN.md`,
     `docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`,
     `docs/KERNEL_MATH_PAPER_DRAFT.md`,
     `docs/KERNEL_MATH_IDEAL_KERNEL_FORMALISM.md`,
     `docs/KERNEL_MATH_NOTE.md`
4. landed closed program authority/provenance:
   - `docs/KERNEL_COMPLETION_MASTER_GUIDE.md`
   - `docs/POST_GUIDE_S_TIER_ELEGANCE_PROGRAM.md`
   - `docs/S_TIER_FINAL_POLISH_PROGRAM.md`
5. critique/support packets:
   - `docs/KERNEL_MATH_STATUS_DOSSIER.md`
   - `docs/KERNEL_IMPLEMENTATION_DOSSIER.md`
   - `docs/ADAPTER_IMPLEMENTATION_DOSSIER.md`
6. historical/archive surfaces only if needed for provenance:
   - `docs/archive/**`
   - `_governance_archive/**`

Authority ladder:

- Active authority:
  current product/runtime docs, current kernel-math technical authority, and
  repo workflow authority
- Landed/closed program authority:
  the completion guide and both later follow-on programs; keep them legible,
  but do not treat them as still-active seams
- Critique/support packets:
  dossiers that summarize or critique the live packet without overruling
  authority
- Historical/archive surfaces:
  provenance only

## 1) Product-Critical Surfaces

These are the primary maintain/ship surfaces for Cortex as a runtime-agnostic enforcement layer for AI coding agents. Their job is to keep completion-boundary truth enforcement load-bearing, teach the same product story, and avoid drifting product authority into support lanes:

- `cortex/` (kernel and enforcement modules)
- `cortex_ops_cli/` (CLI/runtime installation/check entrypoints)
- `cortex_repomap/` (repomap engine implementation)
- Root product docs (`README.md`, `START_HERE.md`, `ARCHITECTURE.md`, `MISSION.md`, `SOUL.md`, `SOUL_ADDENDUM.md`)
- Root project-operations docs (`SECURITY.md`, `SUPPORT.md`, `CHANGELOG.md`)
- Localized user-doc mirrors under `docs/ja/**`
- Root maintainer workflow docs (`CONTRIBUTING.md`, `REPO_WORKFLOW.md`, `AGENTS.md`)
- Active docs in `docs/` (`README.md`, `ACTIVE_SURFACES.md`, `LAUNCH_PLAN.md`, `ALPHA_RELEASE_PLAN.md`, `INSTALL.md`, `ALPHA_TESTER_ONBOARDING.md`, `LAUNCH_SITE_COPY.md`, `HARDENING_INTAKE.md`, `TRUST_BOUNDARY.md`, `PACK_POLICY.md`, `ADAPTERS.md`, `ADAPTER_VALIDATION.md`, `AGENT_EVENT_SCHEMA.md`, `SECURE_DEFAULTS.md`)
- Runtime profile templates under `claude/`, `gemini/`, and `openai/`
- Pack manifests under `packs/`
- Repo workflow tooling (`scripts/repo_workflow.py`, `.githooks/`)
- Tests under `tests/` that validate kernel/runtime behavior

Kernel-program note:

- no currently active follow-on kernel-elegance program remains on current repo
  truth
- the completion guide and both later follow-on programs are retained as landed
  closed authority/provenance, not as still-active implementation tracks

## 2) Repo Self-Hosting Config

- Root `cortex.toml` is this repository's self-hosted development config.
- `examples/cortex.toml` is the downstream sample genome.

## 3) Internal Validation Surfaces

These are internal or historical validation surfaces. They help measure and diagnose Cortex, but they are not downstream product interfaces and they are not product-design authority unless a task explicitly calls for study verification or study recovery:

- `eval/**`

Keep this lane out of kernel and adapter design decisions unless the task is explicitly about study verification. Historical outputs from this lane are not product-facing claims.

Release-readiness evidence for shipped runtime surfaces lives in `docs/ADAPTER_VALIDATION.md`. That file owns the shared release contract and readiness ledger only; user-facing runtime posture still belongs in `docs/ADAPTERS.md`.

Active launch doctrine and launch-status truth live in `docs/LAUNCH_PLAN.md`.
Two-phase alpha strategy and phase boundaries live in `docs/ALPHA_RELEASE_PLAN.md`.
Install authority and publication-gate truth live in `docs/INSTALL.md`.
Alpha-tester onboarding authority lives in `docs/ALPHA_TESTER_ONBOARDING.md`.
Launch-site public-teaching authority lives in `docs/LAUNCH_SITE_COPY.md`.
Public hardening intake authority lives in `docs/HARDENING_INTAKE.md`.
Trust-boundary authority lives in `docs/TRUST_BOUNDARY.md`.
Pack policy authority lives in `docs/PACK_POLICY.md`.
Runtime posture and runtime proof live in `docs/ADAPTERS.md` and
`docs/ADAPTER_VALIDATION.md`.
Japanese user-doc mirrors are active public teaching surfaces, but the English
originals remain canonical if translation wording ever drifts.

## 4) Maintainer Research Inputs

- `research/**`

These notes inform future refactors, graft evaluation, and maintainer judgment. They are not product contracts by themselves.

## 5) Historical Archives

These are retained for context/provenance and are non-authoritative for current implementation decisions:

- `docs/archive/**`
- `_governance_archive/**`

Active authority remains the product-critical code/tests/docs listed above,
with launch/status control centered in `docs/LAUNCH_PLAN.md`,
`docs/ALPHA_RELEASE_PLAN.md`,
`docs/INSTALL.md`, `docs/ALPHA_TESTER_ONBOARDING.md`,
`docs/LAUNCH_SITE_COPY.md`,
`docs/HARDENING_INTAKE.md`,
`docs/ADAPTERS.md`, and `docs/ADAPTER_VALIDATION.md`.
