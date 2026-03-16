# Launch Plan

This file is the active `0.1` alpha launch plan for Cortex.

It is not a generic release checklist. It is the active launch and launch-status
authority for the current repo-controlled `0.1` alpha push. This file exists to
answer one question:

What must become true for a stranger to encounter Cortex honestly without being
asked to believe anything the repo cannot support?

## System Thesis

Cortex is a runtime-agnostic enforcement layer for AI coding agents.

Its narrow question is:

When an agent says it is done, should the system believe it?

The stop path is the product. Cortex is not a planner, workflow shell, quality
theater layer, or generic memory system. It exists to normalize the completion
claim, inspect the evidence, run checks outside the model's generation path,
carry forward prior failure information, and produce a deterministic verdict.

That thesis is the center of the launch plan. If a launch change improves
surface neatness but weakens that understanding, the change is wrong. If a
launch change makes the product easier to meet truthfully without broadening the
system, the change is right.

## Current Truth

As of 2026-03-16, the launch question is no longer whether the kernel works.
The kernel works. The active adapter proof surfaces are:

- [ADAPTERS.md](ADAPTERS.md) for user-facing runtime posture
- [ADAPTER_VALIDATION.md](ADAPTER_VALIDATION.md) for the shared release
  contract and readiness ledger
- [tests/fixtures/adapter_validation/claude/PROVENANCE.json](../tests/fixtures/adapter_validation/claude/PROVENANCE.json)
- [tests/fixtures/adapter_validation/gemini/PROVENANCE.json](../tests/fixtures/adapter_validation/gemini/PROVENANCE.json)
- [tests/fixtures/adapter_validation/openai/PROVENANCE.json](../tests/fixtures/adapter_validation/openai/PROVENANCE.json)

Current runtime truth:

| Runtime | Status | Launch-facing meaning |
| --- | --- | --- |
| Claude Code | `Shipped` | Strongest current runtime. The truthful boundary is live-proven through the shared harness. Remaining caveat is minor and not boundary-critical. |
| Gemini CLI | `Shipped with watchlist` | The truthful boundary is live-proven, but one operational runtime quirk still matters: blocked malformed-stop sessions can leave Gemini CLI resident until operator termination after Cortex has already closed the session truthfully. |
| OpenAI Codex App Server | `Experimental` | Native OpenAI remains the honest experimental baseline: several critical paths are proven, but positive strict close is still not dependable enough for broader support. Assisted OpenAI now has one current row-capturable shared-harness pair, but it remains supplemental-only rather than a launch-proof replacement for native OpenAI truth. |

Adapter planning is closed for this phase. Runtime work remains active only as:

- status maintenance when new live evidence changes the truth
- watchlist maintenance when upstream runtime behavior changes
- proof-backed wording updates to the active runtime docs

The repo has now completed Phase 9 at a truthful-withheld endpoint: the current
cross-runtime packet is landed, and the product claim remains
`withheld_not_yet_earned`. The launch problem is therefore no longer adapter
speculation alone. It is external legibility plus the product-proof boundary:
the repo still lacks repo-backed proof that Cortex beats the raw model on
artifact quality, and current launch copy must say that directly without
flattening the mixed Claude/Gemini/OpenAI evidence.

This checked-out repo state is the final archival v1 reference point for that
truthful-withheld endpoint. The final v1 package target is `cortex-loop 0.1.0a2`.

## Launch Question

Launch is not:

- how much more surface area can be added
- how many docs can be polished
- how many runtimes can be mentioned

Launch is:

Can a new user, a skeptical senior engineer, and the next agent reading this
repo arrive at the same understanding of Cortex without being misled by softer
language, hidden caveats, or unnecessary complexity?

## Operating Laws

These laws govern launch work. They are stricter than ordinary product-planning
rules because Cortex is itself a system for admissible claims.

### 1. Thesis Before Surface Area

Every launch-facing artifact must begin from what Cortex is and the narrow
question it answers. If a page starts with features, surfaces, or chores before
it locates the stop path, it will drift.

### 2. Truth Before Convenience

The easier sentence is not automatically the right sentence. If a shorter,
cleaner, or more marketable claim overstates readiness, it must not ship.

Bad:
- "multiple runtimes supported"

Good:
- Claude is shipped
- Gemini is shipped with watchlist
- OpenAI is experimental

### 3. No Frameworking

Launch work may clarify, compress, or re-teach the system, but it may not turn
Cortex into a broader platform. This matters especially for packs, install
surfaces, and trust language.

### 4. One Argument, Two Reading Depths

The repo and website are not allowed to teach different products. They are the
same argument at two reading depths:

- short product truth for first contact
- deeper evidence and doctrine for suspicious readers

If they diverge, the repo wins and the site must be corrected.

### 5. Every Public Claim Needs A Proof Path

Every launch-facing claim must have:

- a user-facing sentence
- an active authority surface
- an evidence path or verification lane behind it

No launch language may float free of proof.

### 6. Truth First, Then Runtime Cost

If a launch improvement conflicts with truthful enforcement, truth wins first.
Performance, packaging neatness, and copy simplicity are secondary. Runtime
cost should be recovered surgically, not by weakening the boundary.

### 7. Archive And Study Are Not Launch Authority

Archived plans, archived status docs, and `eval/study/` may provide context or
verification, but they do not define launch reality. Launch decisions must be
made from active product docs, active tests, and live evidence.

## Public Promises

The launch should make only a few promises. Each promise must be sharp enough to
refuse bluffing and small enough to be curated seriously.

### Promise 1. Runtime Status Language Is Honest

Cortex will say what works today without flattening important differences.

That means:

- Claude is presented as the strongest current runtime, with minor caveats only
- Gemini is presented as real and usable, but with one named watchlist item
- OpenAI is presented as real work in progress, not as nearly-ready parity

Anti-example:
- "works across leading agent runtimes"

That sentence is cleaner than the truth and therefore worse than the truth.

Target surfaces:

- `README.md`
- `START_HERE.md`
- `docs/LAUNCH_SITE_COPY.md`
- `docs/ADAPTERS.md`
- `claude/CLAUDE.md`
- `gemini/GEMINI.md`
- `openai/OPENAI.md`
- launch-site runtime status copy

Proof path:

- `docs/ADAPTER_VALIDATION.md`
- adapter validation fixtures and provenance files

Launch condition:

The shortest runtime explanation and the deepest evidence explanation must tell
the same story.

### Promise 2. Install And Update Are Obvious

Cortex will make the first-run path feel like an intentional CLI install rather
than Python-environment guesswork.

Current repo state:

- [README.md](../README.md) and [START_HERE.md](../START_HERE.md) teach the
  live `pipx`-first public install path
- [INSTALL.md](INSTALL.md) records live package truth, update/uninstall
  commands, and live install proof
- [ALPHA_TESTER_ONBOARDING.md](ALPHA_TESTER_ONBOARDING.md) and
  [LAUNCH_SITE_COPY.md](LAUNCH_SITE_COPY.md) keep evaluator and launch-site
  teaching on the same install story

Launch posture:

- `pipx` is the default public install path
- `uv tool` is the supported advanced alternative
- raw `pip install` remains available as an advanced/manual path, not the
  headline path
- update and uninstall commands must be shown next to install commands

Anti-example:
- "simple Python install"

That phrase hides the actual operator burden and teaches the wrong thing.

Target surfaces:

- `README.md`
- `START_HERE.md`
- `docs/ALPHA_TESTER_ONBOARDING.md`
- `docs/LAUNCH_SITE_COPY.md`
- launch-site quickstart

Proof path:

- local-artifact proof for `pipx` and `uv tool`
- live-index verification before the first-contact docs flip
- documented update path proven on the same promoted surface

Launch condition:

A new user should be able to go from install to `cortex check` on one short
reading path without inventing environment strategy on their own, and the
promoted public install path must be proven rather than merely described.

### Promise 3. The Trust Boundary Is Plain

Cortex will not ask people to trust adjectives. It will state the boundary.

Current repo state:

- [TRUST_BOUNDARY.md](TRUST_BOUNDARY.md) states local execution, storage,
  locality, and non-upload boundaries in plain language
- [SECURE_DEFAULTS.md](SECURE_DEFAULTS.md) translates trust profiles into the
  host versus container baseline
- [PACK_POLICY.md](PACK_POLICY.md) defines the `0.1` pack policy, official
  review meaning, and pack-author checklist
- [LAUNCH_SITE_COPY.md](LAUNCH_SITE_COPY.md) keeps launch-site trust and
  extension copy pinned to the same repo truth

That means launch-facing trust language must say:

- what code Cortex executes
- when invariants run on the host versus in a container
- what hook/session artifacts stay local
- what official pack review means
- what local or unofficial packs ask the user to trust for themselves

This promise includes packs. For `0.1`, packs are not an ecosystem story. They
are a constrained extension story for the stop path.

Pack posture for `0.1`:

- preserve the manifest-first model in [packs/README.md](../packs/README.md)
- official packs should be curated, few, reviewed, and conservatively versioned
- local/private packs are legitimate for power users
- broad public registry or marketplace language is out of scope
- no plugin or arbitrary lifecycle-code story

Anti-examples:

- "secure by design"
- "community pack ecosystem"
- "install a pack and it can do anything"

Those phrases either hide the trust boundary or destroy it.

Target surfaces:

- `SECURITY.md`
- `docs/SECURE_DEFAULTS.md`
- `packs/README.md`
- pack-author onboarding or policy docs
- launch-site trust and extension copy

Proof path:

- active secure-default docs
- active pack-manifest docs
- repo behavior around trust profiles and pack manifests

Launch condition:

A suspicious engineer should be able to answer, in one sitting:

- what runs
- what stays local
- what reviewed means
- what risk moves to the user when they load local packs

## What This Plan Refuses

This plan is incomplete if it only says what to do. Cortex needs the negative
constraints too.

Do not:

- soften runtime caveats to make the table look cleaner
- relitigate adapter viability as the main `0.1` story
- turn packs into a plugin framework
- launch a public pack registry
- make Homebrew the default install path without accepting the maintenance load
- let website copy outrun repo evidence
- use archived status docs or `eval/study/` as launch authority
- do cosmetic calmness work that does not increase trust, comprehension, or
  install clarity

## Concrete Next Moves

The promises above are the spine. The next work should stay narrow and sit under
them.

1. Rewrite the public quickstart around `pipx` first and `uv tool` second, then
   prove that promoted path cleanly.
2. Publish one plain-language trust posture that unifies runtime execution,
   local storage, trust profiles, and pack review boundaries.
3. Publish one explicit `0.1` pack policy: official reviewed packs plus
   local/private packs, no registry story.
4. Synchronize repo and website runtime-status copy from the active adapter
   ledger.
5. Publish alpha-tester onboarding that gets from install to first truthful
   `cortex check` without requiring deep repo archaeology.

If a proposed task does not fit under one of those moves, it is probably not
launch-critical.

## Five-Phase Action Checklist

This checklist expands the plan into execution order without changing the
doctrine above it. The phases are sequential because each later phase depends on
earlier meaning surfaces being settled first.

Each phase should be treated as:

- a meaning-preservation pass first
- an editing pass second
- a verification pass before any status claim is promoted

Do not advance phases by counting completed tasks alone. Advance only when the
completion conditions for the phase are true.

### Phase 1. Lock The Public Truth

Purpose:
- Establish one canonical launch truth for Cortex before changing any public
  install, trust, or site language.

Why first:
- If the status story and product thesis are not locked, every later surface
  will drift differently.

Action checklist:

- Re-read and reconcile the user-facing product truth in `README.md`,
  `START_HERE.md`, `ARCHITECTURE.md`, `MISSION.md`, `docs/ADAPTERS.md`, and the
  runtime profile docs.
- Reduce runtime wording to one canonical toast set:
  - Claude: strongest current runtime, live-proven, minor caveats only
  - Gemini: shipped and real, with one named watchlist item
  - OpenAI: experimentally useful, but positive strict close still unstable
- Ensure every short runtime sentence has the same deeper proof path:
  `docs/ADAPTER_VALIDATION.md` plus fixture provenance.
- Remove or rewrite any launch-facing phrase that blurs the asymmetry between
  shipped, shipped-with-watchlist, and experimental.
- Confirm that no launch-facing surface implies adapters are the product or that
  runtime breadth is the central story.
- Confirm that archived runtime research remains archival and is not cited as
  active authority in launch copy.

Primary surfaces:

- `README.md`
- `START_HERE.md`
- `docs/ADAPTERS.md`
- `docs/ADAPTER_VALIDATION.md`
- `claude/CLAUDE.md`
- `gemini/GEMINI.md`
- `openai/OPENAI.md`

Verification checklist:

- Runtime status wording is byte-for-byte compatible in meaning across the root
  docs and runtime docs.
- No short-form product surface says more than the adapter ledger can prove.
- `docs/ADAPTERS.md` and `docs/ADAPTER_VALIDATION.md` remain synchronized after
  edits.

Completion condition:

- The easiest explanation of runtime support is also the truthful one.

Abort trigger:

- If this phase starts inventing new runtime categories, new adapter programs,
  or broader support claims, stop and cut scope.

### Phase 2. Make Install And Update The Path Of Least Resistance

Purpose:
- Replace Python-environment ambiguity with a truthful staged install path now
  and one default public install path once live publication is proven.

Why second:
- Once the truth surfaces are stable, install can be simplified without
  accidentally promoting the wrong product story.

Action checklist:

- Keep `README.md` and `START_HERE.md` on the live `pipx`-first public install
  wording now that PyPI publication exists.
- Make `docs/INSTALL.md` the install authority for:
  - current package-availability truth
  - staged `pipx`-first public posture
  - supported `uv tool` alternative
  - update and uninstall commands
- Keep raw `pip install` available only as an advanced/manual path where needed.
- Prove local-artifact install surfaces in isolated tool directories before any
  public flip.
- Finalize the GitHub repo home before PyPI publisher configuration.
- Keep the canonical repo home fixed at `cortex-loop/cortex-loop` and treat
  ongoing maintainer workflow as a `REPO_WORKFLOW.md` concern rather than a
  launch-planning concern.
- Require the public publish lane to use GitHub OIDC Trusted Publishing with
  least-privilege workflow permissions rather than a long-lived API token path.
- Done on 2026-03-07: first-contact docs flipped after live-index proof
  existed for both `pipx` and `uv tool`.
- Keep Homebrew deferred in launch-facing docs unless a separate decision is
  made to own that packaging surface seriously.
- Make the first-run path linear:
  install -> `cortex init` -> `cortex runtime install --profile <runtime>` ->
  `cortex check`
- Ensure the default runtime in quickstarts matches the current strongest
  runtime story without implying exclusivity.

Primary surfaces:

- `README.md`
- `START_HERE.md`
- `docs/INSTALL.md`
- `docs/ALPHA_TESTER_ONBOARDING.md`
- `docs/LAUNCH_SITE_COPY.md`
- `REPO_WORKFLOW.md`
- launch-site quickstart

Verification checklist:

- Local-artifact `pipx` and `uv tool` proof exists in a dedicated verification
  lane before the public flip.
- Promoted install path works against the live index in a clean environment
  before the first-contact docs flip.
- `cortex --version` and `cortex-loop --version` remain part of the promoted
  sanity check.
- Update command is shown on the same surface as install command.
- Uninstall command is shown on the same surface as install command.

Completion condition:

- A new user can reach a truthful first `cortex check` in one short reading path
  without having to design their own Python environment strategy, and the
  promoted public path is backed by live publication proof rather than staging
  language alone.

Abort trigger:

- If this phase starts multiplying install surfaces or treating Homebrew as
  launch-critical without proof, stop and cut scope.

### Phase 3. Publish The Trust Boundary

Purpose:
- Turn trust language from reassurance into explicit boundaries around local
  execution, storage, runtime risk, and pack review.

Why third:
- Once users can install Cortex easily, the next question becomes whether they
  feel safe evaluating it.

Action checklist:

- Publish one plain-language trust posture page or doc section that answers:
  - what Cortex executes
  - what Cortex stores
  - what stays local
  - what is never uploaded by Cortex itself
  - when host execution is acceptable
  - when container execution is required
- Keep `SECURITY.md` focused on security policy and vulnerability reporting, but
  add or link the launch-facing trust boundary from an active product doc.
- Expand the pack story into an explicit `0.1` policy:
  - official packs are curated and manually reviewed
  - local/private packs are supported for power users
  - no public registry or marketplace story
  - no arbitrary lifecycle-code/plugin story
- Add a concrete pack-author path:
  - reference manifest
  - reference invariant example
  - reference temporal protocol example
  - validation checklist
  - security checklist
- Make trust language boundary-specific:
  replace adjectives like "secure" with statements about execution, locality,
  and review.

Primary surfaces:

- `SECURITY.md`
- `docs/SECURE_DEFAULTS.md`
- `packs/README.md`
- pack-author policy/onboarding doc
- launch-site trust and extension copy

Verification checklist:

- A suspicious engineer can answer in one sitting:
  - what runs
  - what stays local
  - what official review means
  - what risk moves to the user for local/private packs
- No active pack surface implies arbitrary extension power.
- Trust profile guidance remains aligned with actual repo behavior.

Completion condition:

- Cortex no longer asks for trust by adjective; it earns trust by explicit
  boundary language.

Abort trigger:

- If this phase starts creating a pack ecosystem framework instead of a bounded
  `0.1` policy, stop and cut scope.

### Phase 4. Unify Onboarding And Site Teaching

Purpose:
- Ensure the repo, onboarding package, and launch site all teach the same
  Cortex at different reading depths.

Why fourth:
- Once status, install, and trust are settled, onboarding and public teaching
  can be simplified without contradiction.

Action checklist:

- Build one alpha-tester onboarding path that starts from the promoted install
  path and ends at a truthful first `cortex check`.
- Include one simple “what next?” branch:
  - choose runtime
  - initialize project
  - optionally add one relevant pack
  - run one check
- Ensure launch-site structure mirrors repo truth instead of inventing a second
  product:
  - what Cortex is
  - how it works
  - runtime support today
  - packs/extensions
  - installation
  - why trust it
- Synchronize website runtime toasts and trust language from the repo’s active
  authority surfaces.
- If a second language surface exists, keep factual runtime/status language
  aligned even if tone is localized.
- Open one public `v0.1` hardening intake issue/process for community reports
  and reproducible fixes.

Primary surfaces:

- onboarding package/profile
- launch-site copy
- `README.md`
- `docs/README.md` if the active reading path changes materially
- public hardening intake process

Verification checklist:

- A new user, skeptical engineer, and fresh agent can all follow the reading
  path and infer the same product.
- Site/runtime/trust copy does not outrun repo truth.
- Onboarding does not require deep archive or study references.

Completion condition:

- Cortex teaches one product at two reading depths instead of several adjacent
  products.

Abort trigger:

- If this phase starts optimizing for branding, style, or surface quantity over
  doctrinal alignment, stop and cut scope.

### Phase 5. Launch Gate And Hold The Boundary

Purpose:
- Convert the completed launch surfaces into a proof-backed go/no-go gate and a
  disciplined post-launch intake posture.

Why fifth:
- Launch should happen only after the earlier phases have made the product
  legible; otherwise the final gate becomes theater.

Action checklist:

- Run the promoted install/update sanity checks on the final public install
  surface.
- Reconfirm runtime-status alignment across:
  - `README.md`
  - `docs/ADAPTERS.md`
  - `docs/ADAPTER_VALIDATION.md`
  - runtime profile docs
  - launch-site runtime section
- Reconfirm trust-boundary alignment across:
  - `SECURITY.md`
  - `docs/SECURE_DEFAULTS.md`
  - pack policy/onboarding surfaces
  - launch-site trust section
- Reconfirm onboarding end-to-end from install to truthful first check.
- Reconfirm final GitHub repo home, hardened GitHub settings, and trusted
  publishing configuration before any public install flip.
- Ensure the public hardening intake path is live before broader announcement.
- Keep the launch gate narrow:
  do not add new surfaces, runtimes, or pack promises in the final pass.
- Record any remaining caveats in plain language rather than burying them in
  evidence docs.

Primary surfaces:

- final repo landing docs
- launch-site launch branch
- public hardening intake issue/process
- active runtime and trust docs

Verification checklist:

- Repo and site present the same runtime truth.
- Public install and update path is explicit, low-confusion, and proven.
- Final GitHub release controls and trusted-publishing lane are live and match
  the repo workflow contract.
- Trust boundary is concrete about execution, locality, and pack review.
- Pack story remains constrained to reviewed official packs plus local/private
  manifests.
- First-check onboarding path is truthful and short.

Completion condition:

- The easiest summary of Cortex is also the truthful one, and the launch leaves
  a disciplined intake path instead of a vague invitation.

Abort trigger:

- If the final pass becomes a search for cosmetic smoothness rather than a
  boundary check against the earlier promises, stop and launch later.

## Proof Obligations

Before a launch-facing claim is promoted:

1. The claim must exist in an active authority surface, not only in a summary.
2. The proof path must be named in the same planning discussion.
3. If the claim changes runtime posture, `docs/ADAPTERS.md` and
   `docs/ADAPTER_VALIDATION.md` must remain synchronized.
4. If the claim changes install posture, the promoted path must be proven
   directly rather than inherited from assumption.
5. If the claim changes trust or pack posture, the boundary language must become
   more explicit, not more vague.

## Abort Conditions

Stop and cut scope if launch work starts doing any of the following:

- creating a second product story instead of clarifying the first
- adding abstractions broader than the launch problem
- replacing exact caveats with high-level reassurance
- multiplying package/install surfaces without proof that the added surface is
  worth owning
- expanding packs faster than review and trust policy can support
- treating a tidier plan as a better plan without stronger truth conditions

## Exit Signal

Cortex is launchable for `0.1` alpha when all of the following are true at the
same time:

- the repo and website present the same runtime truth
- the public install and update path is explicit, low-confusion, and proven
- the trust boundary is concrete about execution, locality, and pack review
- the pack story remains constrained to reviewed official packs plus local or
  private manifests
- a new user can reach a truthful first `cortex check` quickly
- the easiest summary of Cortex is also the truthful one

Until then, launch work should stay small, proof-backed, and thesis-preserving.
