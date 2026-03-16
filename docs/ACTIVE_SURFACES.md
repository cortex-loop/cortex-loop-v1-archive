# Active Surfaces

This file is the source-of-truth authority map for what is product-critical versus internal support material.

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
- Active net-positive campaign docs in `docs/` (`MASTER_PLAN.md`, `ARCHITECT_AUDITOR_INIT_PROMPT.md`, `WORKER_PROMPT_TEMPLATE.md`)
- Executive compatibility packet in `docs/` (`EXECUTIVE_CONSTITUTION.md`, `EXECUTIVE_STATE_SPEC.md`, `EXECUTIVE_INTERFACES.md`, `EXECUTIVE_PROOF_SKETCHES.md`, `EXECUTIVE_PACKET_FINISHED_AUDIT.md`, `EXECUTIVE_MECHANISM_TRACKER.md`, `ARBITRATION_AND_CONTROL_ALLOCATION.md`, `BIOLOGY_TO_MATH_TO_CODE.md`, `GEOMETRY_AND_EVALUATION_SPEC.md`, `OFFLINE_CONSOLIDATION_AND_BMR.md`)
- Executive compatibility support in `docs/` (`FINAL_INTEGRATED_AUDIT.md`)
- Runtime profile templates under `claude/`, `gemini/`, and `openai/`
- Pack manifests under `packs/`
- Repo workflow tooling (`scripts/repo_workflow.py`, `.githooks/`)
- Tests under `tests/` that validate kernel/runtime behavior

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
Net-positive campaign authority lives in `docs/MASTER_PLAN.md`,
`docs/ARCHITECT_AUDITOR_INIT_PROMPT.md`, and
`docs/WORKER_PROMPT_TEMPLATE.md`.
Executive compatibility authority lives in `docs/EXECUTIVE_CONSTITUTION.md`,
`docs/EXECUTIVE_STATE_SPEC.md`, and `docs/EXECUTIVE_INTERFACES.md`; the rest
of the executive packet in `docs/` is compatibility-support material rather
than launch/runtime authority.
Japanese user-doc mirrors are active public teaching surfaces, but the English
originals remain canonical if translation wording ever drifts.

## 4) Maintainer Research Inputs

- `research/**`

These notes inform future refactors, graft evaluation, and maintainer judgment. They are not product contracts by themselves.

## 4.5) Critique-Support Dossiers

- `docs/dossiers/**`

These are whole-system external-review packets for the concise current state plus the adapter, kernel, and kernel-math state. They are convenience synthesis surfaces, not active authority. Use them to package the current state for critique, not to override active docs or live code.

## 4.6) Critique-Support Analyses

- `docs/CLAUDE_BOUNDEDNESS_POSTMORTEM.md`
- `docs/MODEL_KERNEL_ADAPTER_AUDIT.md`

These are current supporting analyses for boundedness and cross-runtime diagnosis. They are critique-support surfaces, not active launch/runtime authority.

## 4.7) Maintainer Technical Reference Notes

- `docs/KERNEL_MATH_NOTE.md`
- `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md`

These are internal technical reference notes for maintainers. They can inform later kernel work, but they are not current release, launch, or milestone authority.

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
