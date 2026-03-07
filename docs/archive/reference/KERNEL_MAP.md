# Cortex Kernel Map

This file is the canonical runtime module map for the Cortex kernel.

Authority:
- Active planning authority remains `todos.md`.
- Risk and keep/cut rationale is maintained in `docs/KERNEL_RISK_LEDGER.md`.
- This map records current runtime reality and must stay in sync with those sources.

Policy classification:
- `hard_gate`: can directly block/stop completion when requirements fail.
- `advisory`: influences scoring/warnings/selection but does not directly hard-stop alone.
- `compat_only`: contract or wrapper surface kept for compatibility and deterministic integration.

## Module Inventory

| Module | Policy class | Role | Key inputs | Key outputs | Tests | Mission-fit note |
|---|---|---|---|---|---|---|
| `cortex/core.py` | `hard_gate` | Kernel orchestration across hook lifecycle and stop decisions. | Hook payloads, store state, config, adapter-normalized responses. | Deterministic stop outcomes, persisted events, response envelopes. | `tests/test_core.py`, `tests/test_integration.py` | Main pressure path that prevents bluffing from passing as completion. |
| `cortex/core_helpers.py` | `compat_only` | Shared kernel helper logic for response/session composition. | Session context, event metadata. | Canonical metadata fragments used by core flow. | `tests/test_core.py` | Prevents duplicated orchestration logic from reintroducing drift. |
| `cortex/adapters.py` | `compat_only` | Provider response normalization seam. | Provider-specific payloads. | Unified tool/stop/event shape consumed by kernel. | `tests/test_adapters.py` | Keeps enforcement logic provider-agnostic and deterministic. |
| `cortex/blocklist.py` | `hard_gate` | Deterministic forbidden-tool policy checks. | Tool command/name candidate. | Allow/deny verdict + reason. | `tests/test_blocklist.py` | Prevents unsafe execution paths from becoming default. |
| `cortex/retry.py` | `advisory` | Bounded retry classifier for recoverable failures. | Failure status/reason. | `RetryVerdict` classification. | `tests/test_retry.py` | Keeps corrective retries narrow without diluting hard failures. |
| `cortex/stop_contract.py` | `hard_gate` | Canonical stop field normalization and source semantics. | Raw stop payload(s). | Structured stop contract fields for policy evaluation. | `tests/test_stop_contract.py` | Removes ambiguity in final stop decision inputs. |
| `cortex/stop_payload.py` | `compat_only` | Stop payload parsing/fallback logic isolated from core. | Raw stop payload variants. | Normalized payload dict for contract layer. | `tests/test_stop_payload.py` | Compatibility layer that avoids parser brittleness in core. |
| `cortex/stop_policy.py` | `hard_gate` | Pure decision policy for pass/warn/fail/revert outcomes. | Normalized stop contract + policy flags. | Deterministic policy verdict. | `tests/test_stop_policy.py` | Ensures the same evidence yields the same stop outcome. |
| `cortex/requirements.py` | `hard_gate` | Requirement-audit enforcement and witness checks. | Agent output, requirement list, stop context. | Requirement pass/fail findings. | `tests/test_core.py` | Direct anti-bluff gate for completion claims. |
| `cortex/challenges.py` | `hard_gate` | Required challenge coverage enforcement. | Challenge taxonomy + completion payload. | Missing/covered challenge findings. | `tests/test_challenges.py` | Forces proof beyond persuasive prose. |
| `cortex/invariants.py` | `hard_gate` | External invariant execution boundary and trust policy. | Invariant command set + runtime config. | Invariant results + terminal failure decisions. | `tests/test_invariants.py` | External verification pressure to catch hidden defects. |
| `cortex/graveyard.py` | `advisory` | Failed-attempt memory and similarity lookup. | Tool/error history. | Relevant prior-failure matches + guidance metadata. | `tests/test_graveyard.py` | Reduces repeat-failure churn and reprompt loops. |
| `cortex/foundation.py` | `advisory` | Foundation risk signal and churn warning surface. | Repo and file-change context. | Structured foundation warnings. | `tests/test_foundation.py` | Encourages safer edit sequencing without adding hard-stop noise. |
| `cortex/repomap.py` | `advisory` | Repo discovery artifact generation with profile-scoped parsing. | Workspace files + parser profile config. | `repomap_artifact_v1` and ranking metadata. | `tests/test_repomap.py` | Supports explicit discovery while keeping kernel execution lean. |
| `cortex/genome.py` | `compat_only` | Config schema/default loader and validation. | `cortex.toml` and defaults. | Typed runtime config sections. | `tests/test_genome.py` | Stabilizes configuration contracts across kernel surfaces. |
| `cortex/store.py` | `hard_gate` | Authoritative SQLite persistence and event append/update. | Event records, retry state, challenge/invariant outcomes. | Durable state and queryable run history. | `tests/test_store.py` | Durable truth source for deterministic enforcement decisions. |
| `cortex/utils.py` | `compat_only` | Small shared coercion/utility helpers. | Primitive values. | Normalized scalar/list/flag values. | Indirect coverage across core/cli tests. | Keeps utility behavior centralized and tiny. |
| `cortex/cli.py` | `compat_only` | Operator entrypoint (`init`, `check`, `repomap`, `fleet`, hooks). | CLI args + workspace/config state. | Exit codes, JSON/text reports, hook invocation payloads. | `tests/test_cli.py` | Makes policy checks easy to run consistently in real workflows. |
| `cortex/__init__.py` | `compat_only` | Package metadata/version surface. | Import/runtime package context. | Exported version/module identity. | Indirect coverage. | Minimal package contract. |
| `cortex/hooks/_shared.py` | `compat_only` | Shared hook runner + argument parsing for hook wrappers. | Hook args/env. | Normalized hook request and runner invocation. | `tests/test_hooks.py` | Eliminates wrapper duplication and keeps hook path deterministic. |
| `cortex/hooks/session_start.py` | `compat_only` | SessionStart hook wrapper. | Hook CLI args. | SessionStart kernel response. | `tests/test_hooks.py`, `tests/test_cli.py` | Thin integration seam required by host hook contract. |
| `cortex/hooks/pre_tool_use.py` | `compat_only` | PreToolUse hook wrapper. | Hook CLI args. | PreToolUse kernel response. | `tests/test_hooks.py`, `tests/test_cli.py` | Thin integration seam required by host hook contract. |
| `cortex/hooks/post_tool_use.py` | `compat_only` | PostToolUse hook wrapper. | Hook CLI args. | PostToolUse kernel response. | `tests/test_hooks.py`, `tests/test_cli.py` | Thin integration seam required by host hook contract. |
| `cortex/hooks/stop.py` | `compat_only` | Stop hook wrapper. | Hook CLI args. | Stop kernel response. | `tests/test_hooks.py`, `tests/test_cli.py` | Thin integration seam required by host hook contract. |
| `cortex/hooks/__init__.py` | `compat_only` | Hooks package marker. | Import context. | Hooks package initialization. | Indirect coverage. | Negligible surface retained for package stability. |
| `cortex/templates/__init__.py` | `compat_only` | Built-in challenge taxonomy constants. | Import context. | Canonical challenge labels. | `tests/test_challenges.py` | Keeps taxonomy stable without runtime bloat. |

## Scope Guard

- New runtime modules require a linked risk-ledger entry and mission-fit statement before landing.
- Any module split/refactor must be net-negative or no-safe-cut justified with evidence.
- Pack ecosystem runtime remains out of kernel scope until promoted by active queue gates.
