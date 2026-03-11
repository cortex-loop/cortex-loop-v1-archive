# A2 Release And Kernel Math Plan

This file is the active working plan for the `0.01a2` release cycle.

It is not a generic roadmap, not a brainstorm, and not a substitute for runtime
or kernel evidence. It exists to answer one question:

How does Cortex reach a truthful `0.01a2` release without drifting, while also
hardening the kernel math to a genuinely solid alpha foundation before outside
review and external mathematical critique?

This cycle has two linked goals:

1. ship `0.01a2` truthfully, but only after the kernel is solid enough for
   outside eyes
2. harden the kernel math until the main mathematical and structural weaknesses
   are fixed, bounded, or explicitly rejected with evidence so an applied math
   PhD can critique the real system rather than a vague story about it

Version note:

- This plan keeps the release-cycle label `0.01a2` used in current planning.
- The current package surfaces still read `0.1.0a1`.
- Before any tag or PyPI publish, the literal package version, changelog
  section, and release tag must be reconciled explicitly. Do not hand-wave that
  mismatch.

Status note (2026-03-11 kernel-goal reset):

- release remains parked and subordinate;
- this file remains active as the release-linked `a2` plan and parked release
  integration authority;
- it is no longer the governing kernel-program authority;
- use `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md` for the active kernel-first
  pre-critique objective;
- `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md` and
  `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` remain historically true under
  the old Phase C threshold.

## Part 1: Cycle Thesis

Cortex is one humane executive-layer product.

The kernel is the canonical product contract. Runtime realizations may be
uneven, but they must not turn into different Cortex philosophies.

This matters for both halves of the cycle:

- release work must keep public truth aligned with actual runtime and package
  behavior
- kernel-math work must sharpen the theory of the existing kernel instead of
  inflating it into prestige machinery

Current grounded truth:

- Claude is the strongest native runtime and is already release-worthy as a
  shipped path.
- Gemini is shipped, but still carries one named operator watchlist.
- OpenAI native is still experimental. Terminality is separately proven; the
  remaining blocker is semantic strict close.
- OpenAI assisted is explicit, bounded, and product-real, but it is not a
  separate philosophy and it is not a substitute for the native validation
  ledger.
- The kernel already provides humane support seams such as session-start
  completion preview and evidence expectation.
- The kernel math is currently best understood as deterministic bounded rule
  logic over structured stop evidence, failure memory, and canonicalized gap
  signatures. Some of that is strong. Some of it is still hand-tuned and
  under-specified.
- Candidate A has already completed one real first-slice hardening move on the
  objective-gap relation seam. That is a genuine gain, but it is not by itself
  evidence that Phase C is complete.
- The kernel also shows a real compression opportunity: some current
  distinctions may be mathematically real, while some may be accumulated local
  patches for separate failure symptoms. Phase C should pressure-test that
  difference before treating every current seam as sacred.
- The two main structural overengineering pressures are still current-cycle
  concerns, not merely post-cycle elegance work:
  - accumulated symptom-specific mechanisms, flags, and local handlers that may
    reflect a smaller missing abstraction
  - state, evidence, and outcome surfaces that may be broader, more duplicated,
    or more distributed than the kernel really needs
- The main remaining public-release risk is not missing another runtime slice.
  It is truth drift between repo docs, installed runtime surfaces, package
  artifacts, and website-facing claims.

## Planning Requirements / Operating Law

These laws govern every phase in this file.

### 1. One Product Philosophy

Cortex is one humane executive-layer product.

Native and assisted are different realizations of one canonical contract, not
different philosophies.

### 2. Truth First

Public, runtime, release, and website truth must stay aligned with actual
implementation and evidence.

No overclaim is acceptable just because it would make the release story cleaner.

### 3. Kernel Is Canonical

The kernel defines the canonical humane contract.

Bridges and adapters may expose more of that contract, but they may not invent a
different Cortex meaning.

### 4. More Intervention Does Not Equal More Realization

More prompts, more shaping, more runtime control, or more machinery do not
automatically count as progress.

If a change adds intervention without improving truthful completion, it is not a
win.

### 5. Humane Support, Not Supervision

The goal is to make truthful completion easier.

Cortex must not drift into command-jail behavior, checklist ritual, planner
drift, or ritualized stop-shape obedience detached from the work.

### 6. Runtime Leanness Is Law

Host compensation must stay minimal, explicit, and bounded.

If a runtime-specific layer starts inventing strategy instead of rendering
kernel-owned meaning, it is drift.

### 7. Proof, Not Vibes

Important release, runtime, score, status, or blocker claims must be
evidence-anchored.

If a claim cannot be cited to code, tests, or committed runtime evidence, it is
not ready to land as truth.

### 8. Prefer Broader Abstraction Over Edge-Case Accretion

Do not preserve every current distinction automatically.

Before adding, protecting, or polishing a mechanism, ask whether it reflects an
irreducible difference in the kernel contract or just another surface
manifestation of a broader unmet abstraction.

More flags, more fields, more local handlers, and more symptom-specific policy
branches are not signs of maturity by themselves.

When truth can be preserved or improved, prefer smaller canonical kernel objects
and broader evidence or deficit abstractions over more local machinery.

### 9. One Seam At A Time

No broad rewrites, no stealth frameworking, and no opportunistic cleanup waves
disguised as precision work.

Each phase should touch only the seams needed for that phase to become true.

### 10. Release Discipline

`0.01a2` should be a truthful alpha for outside eyes, not a rushed publish and
not a perfection trap.

Clean release posture is necessary but not sufficient. Publish remains parked
until the kernel has reached a solid-foundation threshold: the main
mathematical and structural weaknesses are fixed, bounded, or explicitly
rejected with evidence.

### 11. Math Hardening Must Remain Useful

Kernel-math work should make the kernel cleaner, more explicit, and more
formally honest.

It should not turn Cortex into fake-academic machinery or a score-optimizing
system.

### 12. Do Not Optimize Around Unchanged Weak Host Surfaces

If a host surface is unchanged and a blocker is already cleanly classified, do
not keep rerunning or reshaping around it by inertia.

Especially for native OpenAI, unchanged blocker truth should stay classified
until new host behavior or new kernel evidence exists.

### 13. Keep The Scorecard Honest

The realization model is an ordinal, evidence-anchored rubric.

It is not a pseudo-quantitative benchmark, not a composite runtime score, and
not a substitute for kernel truth.

## Phase Order And Advancement Rules

The phases are ordered, but not every phase blocks release equally.

- Phase A must complete before Phase B can honestly declare release posture.
- Phase B is the release gate. No tag or publish work should start before it is
  positively cleared.
- Phase C is part of the same cycle and, for this `a2`, it is not merely
  preparatory. Release remains parked until Phase C reaches a solid-foundation
  threshold: the main mathematical and structural weaknesses are fixed, bounded,
  or explicitly rejected with evidence.
- Phase D exists to keep the cycle from absorbing next-release work.

Advancement rule:

- do not advance because the repo feels calmer
- advance only when the target artifacts exist, the cited evidence exists, and
  the phase definition of done is satisfied

## Part 2: Phase A - Canonical Truth And Release Posture

### Phase A Thesis

Phase A makes the public and installed truth surfaces tell the same story.

It is the phase that removes remaining truth mismatches, freezes the release
narrative honestly, and ensures the package does not teach something different
from the source repo.

### Entry Check

Before Phase A starts, confirm:

- runtime status and blocker claims are anchored in `docs/ADAPTERS.md`,
  `docs/ADAPTER_VALIDATION.md`, and `docs/CORTEX_REALIZATION_MODEL.md`
- the current runtime docs and install/runtime-profile surfaces are inspected,
  not assumed
- any claim about OpenAI native distinguishes terminality from semantic strict
  close

### What Success Means

Phase A is successful when:

- canonical truth surfaces agree on runtime status, blocker shape, and release
  posture
- installed runtime teaching surfaces match current repo truth
- native and assisted OpenAI remain clearly separated without becoming separate
  philosophies
- public-facing docs are honest about runtime unevenness without sounding
  confused or contradictory
- website-safe release language can be derived directly from repo truth without
  editorial repair

### Exact Target Surfaces

Check these surfaces first and touch only what is necessary:

- `README.md`
- `START_HERE.md`
- `docs/ADAPTERS.md`
- `docs/ADAPTER_VALIDATION.md`
- `docs/CORTEX_REALIZATION_MODEL.md`
- `openai/OPENAI.md`
- `gemini/GEMINI.md`
- `claude/CLAUDE.md`
- `cortex_ops_cli/_runtime_profiles.py`
- `cortex_ops_cli/_runtime_profile_templates.py`
- `pyproject.toml` only if package-data or install truth requires it

### Exact Deliverables

Phase A must produce:

- one coherent runtime truth across repo docs, runtime docs, and installed
  runtime-profile outputs
- a fixed answer to whether the package writes current runtime teaching docs or
  stale fallback text
- one frozen public runtime narrative that is safe to reuse for release copy and
  website copy

Expected repo outcome:

- either the wheel/install path carries the source runtime docs
- or the embedded runtime templates are updated to the same truth

### What Not To Touch

Do not use Phase A to:

- start new runtime shaping
- rerun unchanged native OpenAI work just to feel active
- redesign realization scoring
- add new bridge behavior
- broaden the runtime matrix
- rewrite `README.md` or onboarding docs for style alone

### Verification Plan

Phase A verification must include:

- direct comparison of repo truth surfaces against installed runtime-profile
  output
- package-path verification for the runtime docs that matter to first public
  understanding
- targeted tests for install/runtime surfaces if those seams change
- explicit citation for any runtime-status or blocker wording that changes

Recommended proof path:

- build a local wheel
- install into an isolated tool or virtualenv path
- run `cortex runtime install --profile claude`
- run `cortex runtime install --profile gemini`
- run `cortex runtime install --profile openai`
- inspect the installed runtime docs actually written by the package

### Abort Conditions

Stop and reclassify the work if:

- fixing a truth mismatch would require changing runtime behavior rather than
  syncing truth surfaces
- a runtime status claim cannot be supported by code or committed evidence
- the installed package cannot be made truthful without a broader packaging or
  release-surface change than this phase can safely absorb

### Definition Of Done

Phase A is done when:

- a new user reading the repo and a new user installing the package see the same
  runtime truth
- no canonical truth surface materially disagrees about runtime status or
  blocker shape
- the release narrative is frozen honestly enough that later edits would mostly
  be churn

## Part 3: Phase B - Release-Readiness Gate For `0.01a2`

### Phase B Thesis

Phase B determines whether Cortex is actually ready for a truthful PyPI and
website release.

This is a gate, not a polishing bucket. Its job is to make the minimum
publish/no-publish decision with citations.

### Entry Check

Before Phase B starts, confirm:

- Phase A truth surfaces are aligned
- the package/install path does not silently teach stale runtime truth
- the current package version, changelog, and release workflow surfaces have
  been inspected directly

### What Success Means

Phase B is successful when:

- runtime choice is legible enough for a real alpha user
- native vs assisted posture is explicit and honest
- first-run expectations are clear enough that `cortex check` failure modes are
  understandable
- package, tag, and changelog posture are coherent for the intended release
- website copy can stay inside the repo truth without editorial invention
- the final release decision is a strict `ready` or a named tiny blocker, not a
  vague feeling

### Exact Target Surfaces

Check these surfaces first and touch only what is necessary:

- `README.md`
- `START_HERE.md`
- `docs/INSTALL.md`
- `pyproject.toml`
- `cortex/__init__.py`
- `CHANGELOG.md`
- `.github/workflows/publish.yml`
- `scripts/extract_release_notes.py`
- install/runtime-profile surfaces if they affect first public understanding

### Exact Deliverables

Phase B must produce:

- one explicit release-gate decision with cited blockers or cited clearance
- reconciled version, changelog, and tag posture for the intended alpha release
- one minimal website claim set and one minimal website caveat set derived from
  repo truth

No extra durable document is required if existing release surfaces stay aligned.
The required artifact is a cited release-gate decision in the release handoff,
release PR, or equivalent maintainer record.

### What Not To Touch

Do not use Phase B to:

- add product behavior
- open a new runtime slice
- inflate website claims because the package story is weak
- redo onboarding just because it could read nicer
- broaden validation scope beyond what is needed to clear the release gate

### Verification Plan

Phase B verification must include:

- `python3 -m build --sdist --wheel`
- `python3 -m twine check dist/*`
- local install proof for the promoted public install path
- `cortex init`
- at least the default runtime install path used in public onboarding
- targeted proof that runtime choice/status language remains honest on installed
  surfaces
- confirmation that the changelog contains the exact release section expected by
  the publish workflow

Website-readiness verification must answer:

- what claims are safe
- what claims would overreach
- what caveats must remain visible

### Abort Conditions

Stop and classify the release as not ready if:

- package install still ships stale or contradictory truth
- version, tag, and changelog posture are still mismatched
- the website would need stronger claims than the repo evidence can support
- release readiness depends on new runtime behavior rather than truthful release
  posture

### Definition Of Done

Phase B is done when:

- the repo can make a truthful publish/no-publish decision without caveat fog
- package surfaces, release surfaces, and website posture all say the same thing
- any remaining blocker is either truly release-blocking or explicitly deferred

## Part 4: Phase C - Kernel-Math Hardening For External Review

Status note (2026-03-11):

- the explicit Phase C closure audit landed in
  `docs/KERNEL_MATH_SLICE_C-F-74_AUDIT.md`;
- the post-closure governance sync landed in
  `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md`;
- the Phase C method, gates, and deliverables below remain provenance for how
  the old threshold was satisfied;
- current governing kernel-program authority now lives in
  `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`;
- do not treat the later-cycle or release-plan language below as the active
  kernel direction.

### Phase C Thesis

Phase C makes the kernel math explicit, coherent, criticizable, and solid
enough for outside alpha eyes without pretending the kernel is more formal than
it is.

This is not a giant kernel rewrite. It is a theory-hardening, comparative
reduction, and selective small-slice implementation phase that should leave the
kernel on a solid foundation before outside critique and alpha use.

### Entry Check

Before Phase C starts, confirm:

- Phase A truth is stable enough that kernel-math language will not be written
  against stale runtime claims
- the core kernel files have been reread directly
- current formal concerns are stated as observations to check, not assumptions to
  enshrine

### Early Phase C Abstraction Lens

Before refining the current kernel mathematically, examine whether some of its
heaviest surfaces are really patch accumulation that should be re-expressed
through broader abstractions.

This is a pressure-test step, not an implementation commitment.

The question is not "how do we preserve every current distinction more neatly?"
The question is "which distinctions are mathematically real, and which are local
symptom handlers for a smaller missing abstraction?"

Phase C should explicitly pressure-test at least these abstraction hypotheses:

- a canonical deficit algebra instead of many booleans, scattered gap flags, and
  local gap-entry conventions
- a unified evidence algebra across challenge, requirement, truth, and related
  stop surfaces
- smaller canonical kernel objects such as `StopAssessment`, `ControlDecision`,
  `RepairBrief`, and persisted stop-state instead of one oversized omnibus
  outcome path
- a richer change relation than pure identity or non-identity, for example
  `identical`, `reduced`, `expanded`, or `substituted`, if the kernel evidence
  can support that distinction honestly
- policy and profile compression instead of proliferating per-symptom flags

Those are not adopted architecture. They are the main compression candidates
Phase C should examine before polishing the existing object graph.

### Historical Phase C Status After Candidate A

Candidate A is now complete as the first implementation slice:

- the old binary objective-gap changed/not-changed seam has been replaced by a
  richer relation over the current canonical signatures
- that slice proved the Phase C method can produce a real honesty gain without
  widening the controller

At that earlier boundary, Candidate A was not by itself evidence that Phase C
was done.

At that earlier boundary, Phase C remained open until the remaining main
mathematical and structural weaknesses were either:

- fixed by additional small justified slices,
- bounded tightly enough that outside reviewers and alpha users will not
  mistake them for hidden rigor,
- or explicitly rejected as poor candidates with evidence and a clear reason.

### Clean-Boundary Re-Evaluation Rule

The initial implementation slices named in this plan are proof that the Phase C
method can produce real gains. They are not standing permission to keep
implementing by momentum once the branch returns to a clean slice boundary.

At each clean Phase C slice boundary:

- reopen candidate comparison from the remaining major areas before another
  implementation slice starts
- ask whether the proposed move makes the kernel more elegant as a whole rather
  than merely neater locally
- ask whether the move advances Cortex toward the intended mathematical object,
  especially explicit hard-gate facts `H_t`, deficit state `D_t`, current
  stop-signature `S_t` where needed for bounded dynamics, and minimal memory
  `M_t`, rather than simply exhausting the next available candidate
- ask whether the move keeps Cortex's product mission central: one humane
  executive-layer product with a hard completion-boundary enforcement kernel
- ask whether humane outward explanation and adapter-facing stop explanation are
  becoming projections from canonical kernel state and evidence rather than a
  second transported state layer
- if those answers are not clearly yes, stop at strategy, plan, or decision
  work rather than implementation
- if a broader but still bounded structural candidate now wins honestly, choose
  that over another micro-slice

### Kernel Truth vs Host-Envelope Truth

Phase C must distinguish the kernel's mathematical object from the repo's
operational envelope.

- kernel truth is whether explicit hard-gate facts `H_t`, deficit state `D_t`,
  current stop-signature `S_t`, minimal memory `M_t`, and the bounded
  transition/control law are correct and more explicit in current code
- host-envelope truth is subprocess startup, SQLite connection churn, git
  probing, bridge process cost, and similar environment-sensitive runtime
  overhead
- keep host-envelope evidence visible and classify it honestly, but do not
  treat host-envelope spikes alone as proof that kernel math regressed unless
  they directly change `B_t`, `D_t`, `M_t`, or the bounded control law
- if a blocker is host-envelope-only, fix or route it as workflow or
  runtime-envelope work instead of distorting Phase C kernel candidate
  selection

### Final-Core Pivot

Late Phase C now has an explicit final-core target in
`docs/KERNEL_MATH_FINAL_CORE_PLAN.md`.

That target is now paired with a formal specification layer in
`docs/KERNEL_MATH_FORMAL_SPEC_OUTLINE.md`, which makes the paper-ready kernel
objects and maps explicit:

- concrete evidence `E_t`
- hard-gate facts `H_t = eta_c(E_t)`
- canonical deficit state `D_t = alpha_c(E_t)`
- current stop-signature `S_t = sigma_c(E_t)`
- canonical kernel state `K_t = (H_t, D_t, M_t)`
- hard verdict `B_t = nu(H_t)`
- gap dynamics / memory update `rho(H_t, D_t, S_t, M_t)`
- bounded control `pi(c, H_t, D_t, M_t, R_t)`
- canonical semantic claims `Sigma(...)`
- humane and adapter-facing output projection `Omega(C_t, E_t)`

That note raises the bar for what should still beat closure:

- prefer top-level kernel-object shape reduction over residue-only cleanup;
- prefer explicit separation between canonical kernel state, surviving
  evidence, and outward projections;
- prefer humane and adapter-facing explanation that is visibly projected from
  canonical semantic claims plus evidence rather than carried as extra
  kernel-owned transport.

From this point, a candidate that removes only another nested leaf while adding
comparable projection scaffolding should lose to closure unless it still
produces a clear top-level shape reduction.

Late slices should also increasingly justify themselves in terms of which of
those explicit objects or maps they clarify in current code.

### What Success Means

Phase C is successful when a mathematically serious reader can answer, from the
repo:

- what object the kernel is evaluating at stop time
- what counts as state, evidence, and transition
- what the current objective-gap relation and escalation labels, `repair`,
  `reorient`, `halt`, and truthful `stuck` actually mean
- which parts are hard constraints versus heuristics
- which thresholds and weights are hand-set
- which interpretations are valid and which would overclaim the formalism
- which current distinctions look irreducible and which look like good
  compression candidates for a later cycle

And when all of the following are true:

- Candidate A is recorded as a completed first-slice gain, not mistaken for
  total Phase C completion
- the remaining main weak seams have been pressure-tested deeply enough that
  they are either current-cycle obligations or explicitly rejected
- more than one serious candidate family has been examined where the kernel
  still shows obvious brittleness or structural overengineering pressure
- the kernel is no longer carrying an obvious weak seam simply because release
  posture elsewhere is already clean
- the shipped adapter contract still holds, or any remaining live-validation
  gap is explicit and closure-blocking rather than silently ignored

Before declaring that threshold satisfied, run the explicit closure gate in
`docs/KERNEL_MATH_PHASE_C_CLOSURE_CRITERIA.md`. That gate exists to keep the
repo from stopping early because the branch feels calmer, and to prevent
"elegance" from becoming an endless-loop standard without a bounded audit test.
That same gate now also blocks closure if adapter-preservation truth has gone
stale or contradicted the kernel story.
The final-core plan further tightens that standard by making closure compete
directly against only the strongest remaining top-level shape reductions, not
the next available residue cleanup.

### Known Formal Concerns To Resolve Or Bound

Phase C must explicitly engage with these concerns:

- the kernel is currently best read as a deterministic bounded controller or
  state machine over structured stop evidence and canonicalized failure
  signatures
- `moved` currently means changed, not necessarily improved
- terminal unchanged-gap naming can drift into stronger inference than the
  current signatures actually justify
- challenge, requirement, truth, and invariant evidence do not yet read as one
  fully unified evidence algebra
- terminal-state encoding and naming may still be slightly awkward
- some language can still overstate the richness of the formalism
- some heuristics and thresholds are transparent but hand-set rather than
  calibrated
- some state and outcome surfaces may be broader than they need to be if better
  canonical kernel objects exist underneath them

### Exact Target Surfaces

Check these surfaces first and touch only what is necessary:

- `cortex/stop_contract.py`
- `cortex/challenges.py`
- `cortex/requirements.py`
- `cortex/invariants.py`
- `cortex/stop_signals.py`
- `cortex/stop_policy.py`
- `cortex/stop_runtime.py`
- `cortex/retry.py`
- `cortex/graveyard.py`
- `cortex/executive.py`
- one narrow kernel-math note if the repo needs an explicit formal reading

### Exact Deliverables

Phase C must produce the smallest strong deliverables that make outside critique
useful and implementation quality repeatable:

- a short `docs/KERNEL_MATH_NOTE.md` or equivalent narrow note that states the
  kernel's actual mathematical reading, its named state and transition objects,
  its hard constraints, its heuristics, its open formal questions, and the
  strongest current abstraction candidates
- a short `docs/KERNEL_MATH_IMPLEMENTATION_DECISION.md` or equivalent decision
  artifact when the repo is actually ready to choose a first or next
  implementation target
- a short `docs/KERNEL_MATH_FIRST_PRINCIPLES_METHOD.md` or equivalent method
  artifact that captures the first-principles reduction, comparative
  elimination, hardening-review, and closure-review discipline used for
  Candidate A so later slices follow the same quality bar
- a living `docs/KERNEL_MATH_HARDENING_LEDGER.md` that records slice-by-slice
  repo state, decision traces, commands, strongest proofs, residuals, and the
  current remaining hardening inventory
- additional small kernel-math slices when they are justified by the decision
  and audit standards, one seam at a time
- only the minimum code or terminology cleanup needed to remove materially
  misleading names, comments, or contract wording
- a short external-review question set focused on the real weak seams rather than
  generic "thoughts on the system"

The note should explicitly state:

- what the kernel measures or classifies
- what it does not measure
- where the system is deterministic
- where it is heuristic
- where improvement is inferred rather than proven
- which current kernel distinctions look fundamental versus merely accumulated
- what future formalization would need before a redesign is justified

### What Phase C May And May Not Do In `a2`

For `a2`, Phase C may:

- clarify the mathematical object the kernel is operating on
- identify abstraction candidates that could replace many local mechanisms later
- produce a stronger formal note and sharper external-review questions
- identify the smallest promising kernel-object simplifications worth studying
  after `a2`
- implement additional small kernel-math slices when they clearly improve
  honesty or remove brittleness without widening the product or seeding a
  stealth rewrite
- require each such slice to follow the same decision, hardening, and closure
  discipline that Candidate A used

For `a2`, Phase C must not automatically:

- rewrite the kernel
- replace the current control law
- refactor every outcome object
- collapse config surfaces immediately
- force a simplification campaign before release

This cycle is for broad hardening and strategic reduction now. Major generalized
structural simplification still belongs only to a later cycle if the evidence
and review justify it, but obvious current-cycle brittleness or structural
pressure must be fixed, bounded, or explicitly rejected before alpha release.

### What Not To Touch

Do not use Phase C to:

- invent a new framework
- create a global completion score
- add statistical-looking formulas without evidence
- perform a broad kernel rewrite before external critique
- redesign the realization model again unless kernel truth forces a narrow fix
- expand runtime coverage or reopen unchanged host blockers

### Verification Plan

Phase C verification must include:

- direct citation from the kernel note to current code seams
- explicit confirmation that the note does not overclaim interval, probabilistic,
  or learned behavior the kernel does not have
- explicit confirmation that any proposed abstraction candidate is presented as a
  hypothesis to pressure-test, not as silently decided architecture
- targeted tests for any renamed or clarified kernel behavior
- a review pass checking that public kernel language is more exact, not more
  ornate
- an up-to-date ledger of completed slices, open hardening areas, rejected
  candidates, and the current proof surface for each status

Phase C should also answer these review-prep questions:

- what is the state variable or state bundle at stop time
- what is the transition rule
- what is observed directly versus inferred
- what are the current hysteresis or retry assumptions
- which parameters are transparent but arbitrary
- which current seams appear to be real kernel distinctions
- which appear to be patch accumulation that might compress later

### Abort Conditions

Stop and reclassify the work if:

- the only way to make the math look cleaner is to claim more than the code
  supports
- a proposed clarification actually requires a major kernel redesign
- the note starts drifting into prestige math detached from product behavior
- a code term turns out to be misleading in a way that would force a much larger
  refactor than this phase can safely absorb
- abstraction pressure-testing starts turning into a hidden simplification
  campaign before release

### Definition Of Done

Phase C is done when:

- an outside reviewer can understand the actual kernel formalism in one pass
- the repo no longer hides its weakest formal assumptions behind vague language
- the remaining math weaknesses are explicit enough to invite useful critique
  instead of confused critique
- the strongest compression candidates are named clearly enough that later work
  can decide whether they are real improvements or false simplification
- Candidate A is closed and no longer confused with total kernel hardening
- the remaining main mathematical and structural weaknesses are either:
  - fixed by small justified slices,
  - tightly bounded and explicitly accepted as current alpha limits,
  - or explicitly rejected as the wrong next move with evidence
- the hardening ledger is current enough that a later reviewer can reconstruct
  what changed, what lost, what remains open, and why the current status is
  trustworthy
- the kernel is on a solid enough foundation that outside alpha readers are not
  being asked to overlook an obvious brittle seam for schedule reasons

Status update:

- `C-F-74` records that the old Phase C threshold was satisfied on the current
  manual branch;
- `docs/KERNEL_MATH_POST_CLOSURE_DISPOSITION.md` records the honest immediate
  post-closure disposition under that old goal;
- the active kernel-program authority is now
  `docs/KERNEL_MATH_PRE_CRITIQUE_PROGRAM.md`, so this `a2` plan no longer
  governs kernel direction by default.

## Part 5: Phase D - Post-A2 Deferred Work

### Phase D Thesis

Phase D exists to keep `0.01a2` from absorbing the next release.

Its purpose is not to plan everything later. Its purpose is to name what is
intentionally out of scope now.

### Exact Deferred Areas

Unless a prior phase proves one of these is truly release-blocking, defer:

- deeper kernel-math redesign after external review
- generalized assisted-runtime architecture
- broader native OpenAI product shaping on unchanged host behavior
- runtime-expansion work beyond the current named surfaces
- broad scorecard redesign
- broad evaluation-framework expansion
- architecture cleanup justified only by elegance
- broad kernel object compression or conceptual compression campaigns that go
  beyond the specific structural weaknesses Phase C has already proved are
  current-cycle obligations

### Kernel Object Compression / Conceptual Compression

If Phase C and external critique support it, the likely deeper post-`a2`
evolution path is not "add more local mechanisms." It is:

- reduce state and config sprawl
- compress many local distinctions into a clearer deficit, evidence, and object
  model
- replace some symptom-specific policy branches with broader abstractions
- reduce conceptual weight without weakening truth or humane support

That is a possible next-cycle evolution path, not a commitment for `a2`.

### Exact Deliverables

Phase D must produce:

- an explicit deferred-work list in the final `0.01a2` release handoff
- release notes and website language that do not imply deferred work already
  shipped

This plan file is itself part of the deferral artifact. No broader roadmap is
required for `a2`.

### What Not To Touch

Do not use Phase D to:

- smuggle next-release implementation into the current release branch
- reopen a closed slice because a future idea sounds cleaner
- keep shaping unchanged weak runtimes for emotional comfort

### Verification Plan

Phase D verification must include:

- the final release handoff names the deferrals explicitly
- public release copy does not imply those deferrals landed
- future chats can distinguish "deliberately deferred" from "forgotten"

### Abort Conditions

Stop and move an item back into Phase A, B, or C only if:

- new evidence makes it truly release-blocking
- a deferred ambiguity would cause a public truth mismatch

### Definition Of Done

Phase D is done when:

- the release ships without inheriting the next cycle
- future agents have a clean line between current-cycle obligations and later
  work

## Anti-Drift: What Counts As Drift In This Cycle

The following count as drift:

- turning `a2` into another runtime-expansion cycle
- letting native and assisted become separate product philosophies
- treating more prompts, more shaping, or more control as fake progress
- using kernel-math work as prestige math instead of useful clarification
- turning abstraction pressure-testing into a stealth rewrite before the release
  gate is cleared
- treating Candidate A as proof that broader kernel hardening is done when the
  remaining major weak seams are still unbounded
- continuing native OpenAI work on an unchanged surface without new information
- letting release truth outrun actual package or runtime truth
- rewording the scorecard as if it were a computed benchmark
- adding abstraction layers that do not directly improve truthful completion or
  release truth

## Anti-Drift: What Is Premature

The following are premature for this cycle:

- generalized assisted-runtime architecture
- broad new native-runtime cleanup by inertia
- large kernel rewrite before outside critique
- broad scorecard redesign
- evaluation-framework expansion beyond current release and kernel-math needs
- ambitious formal math that the code cannot honestly support
- broad simplification or config-collapse campaigns before Phase C establishes
  which distinctions are actually compressible
- declaring `a2` ready for publish merely because release posture is clean while
  kernel hardening remains obviously unfinished
- further product shaping on unchanged native OpenAI host limits if the blocker
  is already cleanly classified

## Real Blocker Vs Mere Polish

Treat something as a real blocker in this cycle only if it does one of these:

- creates a public truth mismatch
- makes the installed package teach the wrong thing
- prevents a truthful release decision
- leaves the kernel-math story materially misleading for an outside reviewer
- breaks the release workflow or package posture needed for publication

Treat something as polish if it does not change the truth of any of the above,
including:

- phrasing tweaks with no truth delta
- extra runtime probes on unchanged surfaces
- architecture cleanup without release or math impact
- additional explanatory material that does not change the decision boundary

## Final Success Condition For The Cycle

This cycle succeeds when all of the following are true:

- Cortex can ship `0.01a2` without overclaiming runtime reality
- installed runtime surfaces, repo docs, and release copy tell the same story
- the kernel remains one canonical humane contract across runtimes
- the kernel-math story is explicit enough to invite high-value external critique
- the kernel has reached a solid foundation threshold: the main mathematical and
  structural weaknesses are fixed, bounded, or explicitly rejected with
  evidence
- deeper redesign work is deferred deliberately rather than by neglect

If a proposed task does not move one of those truths, it is probably not part of
this cycle.
