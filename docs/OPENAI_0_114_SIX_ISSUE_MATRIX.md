# OpenAI `codex-cli 0.114.0` Six-Issue Matrix

Status: Support artifact for the 2026-03-14 OpenAI follow-on investigation. This is not active authority.

Purpose: record the exact `0.114.0` issue investigation that refreshed the OpenAI bridge, evidence packet, and public status story after the first protocol-parity pass.

Official surfaces rechecked before the reruns:

- [Codex CLI](https://developers.openai.com/codex/cli)
- [Codex App Server](https://developers.openai.com/codex/app-server)
- [Models](https://developers.openai.com/api/docs/models)
- [OpenAI changelog](https://platform.openai.com/docs/changelog)

Wire-truth companion:

- `codex app-server generate-json-schema` was regenerated on local `codex-cli 0.114.0`.
- The generated schema remained useful for `turn/completed` and related notifications.
- Approval request method names still had to be anchored to the official App Server docs plus live captures rather than the schema alone.

Fresh live investigation window:

- CLI surface: `codex-cli 0.114.0`
- Primary model order: `gpt-5.3-codex`, then `gpt-5.2-codex`, then `gpt-5-codex` only if ambiguity remained
- Native reruns: `probe-model`, `probe-approval-blocking`, `probe_terminality`, `structured_gap`, `truth_gap`, `pass_minimal`
- Assisted reruns: `check_wiring` plus one bounded assisted preview attempt on the same `0.114.0` / `gpt-5.3-codex` window

Committed evidence refreshed from this pass:

- `tests/fixtures/adapter_validation/openai/adapter_caveat.*`
- `tests/fixtures/adapter_validation/openai/probe_terminality.*`
- `tests/fixtures/adapter_validation/openai/structured_gap.*`
- `tests/fixtures/adapter_validation/openai/truth_gap.*`
- `tests/fixtures/adapter_validation/openai/pass_minimal.*`
- `tests/fixtures/adapter_validation/openai/PROVENANCE.json`

Overall judgment:

- OpenAI remains `Experimental`.
- No current validated model closes both the shared `pass_minimal` lane and the shared `truth_gap` lane on `codex-cli 0.114.0`.
- `turn_completed_missing_used_task_complete_fallback` remains observed across fresh native captures, so the retained `codex/event/task_complete` fallback is still honest.
- File-change approval blocking is now freshly proven.
- The older standalone permissions-approval story was wrong for the current host surface; current App Server docs expose command approvals, file-change approvals, and command-scoped `additionalPermissions`, not a separate currently documented permissions request method.
- Native OpenAI remains weak because the host surface is still post-hoc, not because the bridge is obviously missing one more cheap protocol trick.
- Assisted OpenAI remains supplemental only. The last successful committed `assisted_preview.*` capture still stands, but the fresh rerun in this pass did not produce a bounded artifact.

## Issue 1: Native Semantic Split

Current evidence:

- `gpt-5.3-codex` no longer timed out on the native positive lane.
- Fresh repeated `gpt-5.3-codex` `pass_minimal` reruns both fixed the bug, ran the target test, emitted `payload.stop_fields`, and then failed at `session_status = "missing_challenge_coverage"` because `challenge_coverage` was shaped as a list instead of the required category object.
- Fresh repeated `gpt-5.3-codex` `truth_gap` reruns both collapsed into `failed_stop_contract` because structured stop fields were still missing.
- Confirmatory `gpt-5.2-codex` reruns did not restore the older positive-lane story. `pass_minimal` also ended as `missing_challenge_coverage`, and `truth_gap` also ended as `failed_stop_contract`.

Exact experiments:

- `probe-model`, `probe-approval-blocking`, `probe_terminality`, `structured_gap`, `truth_gap`, `pass_minimal` on `gpt-5.3-codex`
- repeated `truth_gap` and `pass_minimal` on `gpt-5.3-codex`
- `probe_terminality`, `structured_gap`, `truth_gap`, `pass_minimal` on `gpt-5.2-codex`

Decision goal:

- Determine whether one validated model now closes both the shared semantic pass lane and the truthful truth-gap lane.

Allowed optimizations:

- only bridge- or harness-shaped fixes
- no prompt or doc reframing that hides a model split or semantic failure

Closeout result:

- Narrowed, not resolved.
- The earlier story of a clean `gpt-5.2-codex` fallback positive lane is no longer true on current evidence.
- The current blocker is broader than a simple model split: there is now no validated model on the current ladder that closes both semantic lanes.
- `gpt-5.3-codex` is still stronger than `gpt-5.2-codex` on terminality, but neither model currently earns a full native semantic closure claim.

## Issue 2: Retained `turn/completed` Fallback

Current evidence:

- Fresh native `probe_terminality`, `structured_gap`, `truth_gap`, and `pass_minimal` captures all still recorded `turn_completed_missing_used_task_complete_fallback`.
- No fresh assisted capture completed in a useful bounded interval, so assisted evidence did not provide a clean no-fallback counterexample.

Exact experiments:

- native `probe_terminality`
- native `structured_gap`
- native `truth_gap`
- native `pass_minimal`
- one fresh assisted preview attempt on the same `0.114.0` / `gpt-5.3-codex` window

Decision goal:

- Remove the retained `codex/event/task_complete` fallback only if the current surface repeatedly proves it is unused across the native and assisted matrix.

Allowed optimizations:

- fallback accounting and documentation tightening
- no fallback removal without repeated clean no-fallback captures

Closeout result:

- Retained blocker.
- Fallback remains necessary on current evidence.
- The docs should stop sounding provisional here: the fallback is not merely historical residue, it is still observed on the live `0.114.0` surface.

## Issue 3: Transport Support Ahead Of Evidence

Current evidence:

- Fresh file-change approval blocking is now observed and proven.
- Fresh command approvals with proposed exec-policy amendments are observed.
- Current App Server docs expose command-scoped `additionalPermissions`.
- No standalone permissions approval request is currently documented or observed on the `0.114.0` surface.

Exact experiments:

- targeted file-change approval probe
- command approval capture inspection from fresh native runs
- official App Server doc recheck

Decision goal:

- Distinguish transport support that is now actually exercised from transport support that still outruns evidence.

Allowed optimizations:

- support real documented request types
- remove speculative request types that do not match the current host surface
- keep richer approval transports conservative by default

Closeout result:

- Resolved in part.
- File-change approvals moved from transport-supported/unobserved to observed/proven.
- The older standalone permissions-request story was removed because it is not the current documented or observed host surface.
- The current remaining transport-ahead-of-evidence story is narrower: richer command approval context is documented and partially observed, but not every approval family is fully exercised on current evidence.

## Issue 4: Partial Approval-Blocking Proof

Current evidence-backed classification on the saved six-issue command/file-change probes:

- mutating workspace command probe: host did not request approval on the current targeted prompt
- network-sensitive command probe: host did not request approval on the current targeted prompt
- destructive-git-like command probe: blocked decline observed
- file-change approval probe: blocked decline observed
- standalone permissions approval: not classified as a live request family because the current `0.114.0` host surface does not document or emit it on current evidence

Exact experiments:

- one saved command approval probe set on `gpt-5.3-codex`
- repeated dedicated file-change approval probes on `gpt-5.3-codex`

Decision goal:

- Replace generic "approval still unclear" language with one exact class per approval family.

Allowed optimizations:

- tighter probe output and witness fields
- more exact documentation of observed vs unobserved approval families
- no synthetic host-surface expansion

Closeout result:

- Narrowed.
- Approval proof is no longer one vague bucket.
- File-change decline blocking is proven.
- The command approval family remains mixed on current targeted probes rather than globally closed.

## Issue 5: Weak Native Product Surface

Current evidence:

- Native mode still has no startup completion preview, no startup evidence expectation, no startup requirement-contract surface, and no in-run bounded correction.
- The bridge now carries better approval witness context and more explicit failure/fallback classification, but native mode remains post-hoc by design.

Exact experiments:

- native product audit against the realization rows:
  - finish-line clarity before failure
  - evidence-contract clarity before failure
  - requirement-contract clarity when known
  - exact repair help after failed stop
  - product legibility

Decision goal:

- Decide whether any honest native-mode optimization exists that does not invent assisted behavior inside native mode.

Allowed optimizations:

- better surfaced approval/request context
- better explicit caller-facing failure/fallback metadata
- clearer truthful structured failure classes

Closeout result:

- Resolved as a blocker explanation, not as a new implementation seam.
- The honest native weakness is still host-shaped and philosophy-shaped, not a missing preview/repair feature Cortex should smuggle into native mode.
- The only earned improvements in this pass were better witness detail and better classification of approval/fallback behavior.

## Issue 6: Assisted Mode Remaining Supplemental

Current evidence:

- The committed `assisted_preview.*` fixture still proves the last successful bounded assisted surface on `codex-cli 0.114.0` / `gpt-5.3-codex`.
- The fresh rerun attempted in this six-issue pass did not finish in a useful bounded interval and produced no new committed artifact.

Exact experiments:

- `check_wiring`
- one fresh assisted preview attempt on the same validated CLI/model window

Decision goal:

- Decide whether assisted mode now earns a separate readiness row or remains supplemental only.

Allowed optimizations:

- doc/status clarification
- no status promotion without a fresh bounded pass plus bounded truthful-failure matrix

Closeout result:

- Retained blocker.
- Assisted remains supplemental only.
- The packet should say that explicitly: the last successful assisted preview still matters, but this six-issue pass did not produce the new bounded evidence that would justify a separate readiness row.

## Final Disposition

- Native OpenAI: better understood, still unclosed.
- Assisted OpenAI: useful and product-real, still supplemental on current evidence.
- Approval surface: more accurate and less speculative than before.
- Fallback story: retained honestly, not by habit.
- Status story: tighter and more conservative than the prior packet.
