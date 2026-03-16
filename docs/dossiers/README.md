# Dossiers

This folder is the canonical home for the external-review dossiers for Cortex as a whole.

They are critique-support packets, not active authority. If a dossier disagrees with active authority or live code, the authority docs and code win.

Each canonical dossier is expected to do three things at once:

- summarize the current implementation boundary in plain language
- summarize the main backing tests and live runtime evidence
- provide a current code snapshot or exact file map strong enough for external review without reopening the whole repo tree first

Active authority remains:

- [../ADAPTERS.md](../ADAPTERS.md)
- [../ADAPTER_VALIDATION.md](../ADAPTER_VALIDATION.md)
- [../CORTEX_REALIZATION_MODEL.md](../CORTEX_REALIZATION_MODEL.md)
- [../LAUNCH_PLAN.md](../LAUNCH_PLAN.md)
- [../ALPHA_RELEASE_PLAN.md](../ALPHA_RELEASE_PLAN.md)

Final v1 dossier set:

| Path | Purpose |
| --- | --- |
| [CORTEX_STATE_ANALYSIS.md](CORTEX_STATE_ANALYSIS.md) | Concise whole-system state snapshot with current proof, current defects, and explicit proven-vs-unproven claims. |
| [ADAPTER_IMPLEMENTATION_DOSSIER.md](ADAPTER_IMPLEMENTATION_DOSSIER.md) | Current adapter, runtime, and bridge implementation packet with full source appendix plus live validation summary. |
| [KERNEL_IMPLEMENTATION_DOSSIER.md](KERNEL_IMPLEMENTATION_DOSSIER.md) | Current kernel implementation packet with current stop-model summary, test summary, runtime-evidence summary, and full source appendix. |
| [KERNEL_MATH_STATUS_DOSSIER.md](KERNEL_MATH_STATUS_DOSSIER.md) | Current kernel-math status packet with live math-to-code map, theorem-status summary, and current boundedness critique. |
| [VALIDATION_EVIDENCE_DOSSIER.md](VALIDATION_EVIDENCE_DOSSIER.md) | Canonical validation, fixture, and product-proof evidence packet for the frozen v1 archive point. |

Root-level redirect docs still exist at:

- [../ADAPTER_IMPLEMENTATION_DOSSIER.md](../ADAPTER_IMPLEMENTATION_DOSSIER.md)
- [../KERNEL_IMPLEMENTATION_DOSSIER.md](../KERNEL_IMPLEMENTATION_DOSSIER.md)
- [../KERNEL_MATH_STATUS_DOSSIER.md](../KERNEL_MATH_STATUS_DOSSIER.md)
- [../VALIDATION_EVIDENCE_DOSSIER.md](../VALIDATION_EVIDENCE_DOSSIER.md)

Use this folder when you want one obvious place to hand an external reviewer the current whole-system critique packet set.
