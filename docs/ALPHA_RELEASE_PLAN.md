# Alpha Release Plan

This file is the active two-phase alpha release strategy for Cortex.

It is not a generic roadmap, not a framework deck, and not a task bucket. It
exists to answer one question:

How does Cortex become a real S-tier product without betraying the humane
executive-layer philosophy that makes it worth building?

## Part 1: Overall Thesis

### System Thesis

Cortex is a humane executive layer for coding agents.

Its narrow question is still the same:

When an agent says it is done, should the system believe it?

But the product thesis is now sharper than the kernel thesis alone.

The kernel answers the question at the completion boundary through:

- stop contract
- challenge coverage
- requirement evidence
- truth-claim verification
- invariants
- graveyard memory
- truthful stuck
- objective-gap-aware escalation

That is the center.

What changed is the strategic understanding of where Cortex is weak.

The kernel is ahead of the product.
The main remaining weakness is not just runtime realization.
Current repo-backed evidence says Cortex is stronger at truthful completion
proof than at proving better artifact quality than the raw model, and the
strongest shared cross-runtime pressure source is the proof-heavy validation
contract around the current positive lane.

Current truth:

- Claude is the strongest native-mode product fit.
- Gemini and OpenAI latest-local evidence are both mixed rather than cleanly
  progressive.
- The first shared product fix is validation-contract redesign for clean
  minimal-fix versus proof-hardening lanes, not another runtime seam by
  default.

The release strategy should follow that truth instead of hiding from it.

### Why Two Phases

Phase 1 exists to make the current base fully worthy of launch.

That means:

- honest
- sharp
- calm
- runtime-aware
- philosophically aligned
- as strong as possible on current native surfaces
- explicit about where Cortex ends

Phase 2 exists because launch honesty is not the same thing as product arrival.

If Cortex stops at native-mode polish, it risks becoming elegant and admirable
while remaining capped by weak runtime surfaces. If it jumps too early into
runtime ownership, it risks becoming coercive, muddy, or secretly bridge-driven.
And if it skips the shared validation-contract problem, it risks optimizing
proof shape without proving better actual task output.

The right sequence is:

1. make the current product truth and validation target honest
2. then decide whether further runtime ownership is still the right next move

That ordering matters.

Phase 1 before Phase 2 is the right Cortex move because it prevents Phase 2 from
becoming a panic pivot. It forces the repo to state clearly:

- what native mode can really do
- what it cannot do
- what the kernel owns
- what the bridges should not own
- what product gap assisted runtime is actually solving

Without that discipline, assisted runtime will drift into a hack.

### Why Now

`0.1` alpha is the moment where Cortex stops being judged mainly as a kernel and
starts being judged as a product.

That makes this sequencing urgent.

If the repo launches with a strong thesis but soft runtime truth, Cortex will be
read as elegant but under-realized. If it reaches for runtime ownership before
the native product is honest and calm, it will be read as control-hungry. The
right move for this alpha moment is to lock the native truth first, then take
one explicit step into assisted runtime where that truth proves native mode is
not enough.

## Operating Law

These laws govern both phases.

### 1. Truth First, Then Runtime

Truthful completion comes first.
Runtime smoothness is recovered surgically, not by weakening the boundary.

Bad:
- soften the stop boundary so a weak runtime looks better

Good:
- state the runtime limitation plainly, then improve the runtime realization

### 2. Humane Executive Support, Not Jail Logic

Cortex exists to help agents pause, verify, reorient, and finish truthfully.

It must not become:

- a command jail
- a compulsive checking engine
- a planner that overrules the task
- a ritualized JSON worship system
- a bridge that quietly becomes the real product while pretending not to

### 3. Runtime Leanness Is Law

The runtime surface should stay as lean as the product truth allows.

Good seam:
- kernel derives objective-gap state
- bridge translates it into native allow/deny/halt semantics

Fake seam:
- bridge infers strategy failure on its own
- bridge invents retry policy not present in kernel outputs
- bridge compensates for weak runtime behavior by becoming a hidden planner

### 4. No Frameworking

Do not respond to real product gaps by inventing a broader architecture than the
problem needs.

Cortex is not:

- a workflow platform
- a general agent shell
- a task planner
- a long-horizon memory stack
- a plugin marketplace

If a phase starts to require those stories, the phase is wrong.

### 5. Objective Gap Over Loop Theater

The right correction question is not "did the agent do something similar again?"
The right question is:

Did the unresolved completion gap materially move?

Loop similarity is supporting evidence.
Objective-gap movement is the real signal.

### 6. Product Meaning Before Chore Completion

A good phase does not end when every possible task is done.
It ends when the product truth becomes stable enough that more work in that
phase would mostly be churn.

## Examples / Anti-Examples

### Weak Cortex

- catches malformed completion claims late
- tells the truth eventually
- still lets the runtime feel like a brittle wrapper around the agent
- looks principled in code but feels uneven in use

### Pathological Cortex

- blocks repeatedly without helping the agent reorient
- rewards ritualized compliance over real work
- adds more phases, more prompts, more required shapes, more local obedience
- makes the agent feel supervised rather than supported

### Healthy Cortex

- completion means something real
- false closure gets interrupted cleanly
- the agent gets one clear chance to repair or rethink
- truthful stuck remains a respected terminal outcome
- the user feels relief, not enforcement theater

### Good Seam vs Fake Seam

Good seam:
- `cortex/stop_signals.py` determines whether the unresolved gap moved
- `cortex/stop_policy.py` determines escalation stage
- runtime bridge only renders the stage natively

Fake seam:
- bridge notices "this feels repetitive" and invents a new stop policy

### Mission-Aligned Improvement vs Cosmetic Cleanup

Mission-aligned:
- reduce repeated failed-stop thrashing on native runtimes
- make OpenAI capable of one real bounded correction cycle
- state support levels honestly

Cosmetic:
- add stricter stop-shape prose without changing runtime behavior
- add more docs adjectives about rigor
- add more hook surfaces with no proof they improve outcomes

## Part 2: Phase 1 - Optimize Current Base For Launch

### Phase 1 Thesis

Phase 1 makes native-mode Cortex fully worthy of launch.

This phase does not try to solve runtime weakness by stealth ownership.
It sharpens what exists, fixes the highest-leverage native-mode behavior gaps,
and makes the launch truth stable enough that a stranger can understand Cortex
without being misled.

The question for Phase 1 is:

Can Cortex launch as a native-mode product that is honest, sharp, humane, and
meaningfully useful on the runtimes it names today?

### What Success Means

Phase 1 is successful when:

- runtime status language is fully honest and consistent across repo, profiles,
  and checks
- native mode feels deliberate rather than half-claimed
- objective-gap escalation is real enough to interrupt false progress on native
  surfaces without becoming planner logic
- bridge behavior is narrow and acknowledged
- launch docs and runtime docs tell the same story
- no major launch-facing artifact overclaims OpenAI
- no launch-facing artifact pretends Gemini roughness is solved
- Claude remains the strongest native-mode story without pretending to be full
  cross-runtime parity

### Healthy / Weak / Pathological Phase 1 Behavior

Healthy:
- Claude blocks malformed completion claims and exits cleanly on truthful stuck
- Gemini can ask for repair, then reorientation, then cleanly halt repeated
  unchanged-gap retries
- OpenAI is described as experimental native mode and does not pretend to be
  more than post-hoc audit plus partial pre-tool control

Weak:
- launch docs say the right things, but bridges still contain fuzzy policy
- objective-gap signals exist but are not translated into clear runtime behavior

Pathological:
- Phase 1 sneaks in assisted runtime behavior under native bridges
- Phase 1 adds more ritualized stop-shape enforcement to make weak runtimes look
  stricter than they are

### Highest-Leverage Changes

Phase 1 has exactly three priorities. They are ordered. If time, focus, or
launch calmness runs out, the lower priority item loses.

#### 1. Make launch honesty absolute

Problem:
- the repo is close to honest already, but native-mode positioning still needs a
  tighter explicit product split

Target surfaces:
- `README.md`
- `START_HERE.md`
- `docs/LAUNCH_PLAN.md`
- `docs/ADAPTERS.md`
- `claude/CLAUDE.md`
- `gemini/GEMINI.md`
- `openai/OPENAI.md`
- `cortex_ops_cli/_runtime_profile_templates.py`
- `cortex_ops_cli/_check_report.py`

What should change:
- describe current surfaces explicitly as native mode
- state that native mode is strongest on Claude, usable with watchlist on
  Gemini, and experimental on OpenAI
- teach that runtime limitations belong to the host surface, not to a hidden
  secret weakness in the kernel

What should not change:
- do not broaden into pack ecosystem or platform story
- do not imply assisted runtime already exists

#### 2. Make objective-gap escalation real in native mode, but only at the stop boundary

Problem:
- Cortex already computes unchanged-gap escalation, but it still lands too much
  as metadata or warning text

Target seams:
- `cortex/stop_signals.py`
- `cortex/stop_policy.py`
- `cortex/stop_runtime.py`
- `cortex/hooks/_shared.py`
- `cortex_ops_cli/gemini_hooks.py`
- `cortex_ops_cli/openai_app_server_bridge.py`

What should change:
- expose a kernel-owned escalation stage for failed stops, derived only from
  objective-gap state
- native bridges may translate that stage, but may not reinterpret it
- Claude and Gemini should get clearer repair -> reorient -> halt behavior for
  repeated unchanged-gap failures
- OpenAI native mode should at minimum surface the stage honestly in run output

What should not change:
- no strategy scoring
- no planner-style path critique
- no additional hook phases
- no multi-turn ownership inside native-mode bridges

#### 3. Reduce shadow-policy drift

Problem:
- some runtime-critical behavior currently lives in bridges with ambiguous
  ownership, especially on Gemini and OpenAI

Target seams:
- `cortex_ops_cli/gemini_hooks.py`
- `cortex_ops_cli/openai_app_server_bridge.py`
- `cortex_ops_cli/_openai_bridge_protocol.py`
- `docs/ADAPTERS.md`
- `ARCHITECTURE.md`

What should change:
- make bridge-only mitigations explicit, narrow, and documented as runtime
  accommodations
- avoid bridge-side strategy logic beyond translating kernel outputs or handling
  host runtime quirks
- where bridge behavior is unavoidable, name it as such in active docs

What should not change:
- do not remove necessary runtime mitigations in the name of purity
- do not pretend a mitigation is kernel policy if it is not

Priority interpretation:

- if only one thing lands, it should be Priority 1
- if two things land, they should be Priorities 1 and 2
- Priority 3 matters because it protects the long-term product shape, but it
  must not become an excuse to postpone launch-critical truth or stop behavior

### Exact Files / Seams Likely Involved

Core behavior:
- `cortex/stop_signals.py`
- `cortex/stop_policy.py`
- `cortex/stop_runtime.py`
- `cortex/hooks/_shared.py`

Runtime translation:
- `cortex_ops_cli/gemini_hooks.py`
- `cortex_ops_cli/openai_app_server_bridge.py`
- `cortex_ops_cli/_openai_bridge_protocol.py`

Launch/runtime truth:
- `docs/LAUNCH_PLAN.md`
- `docs/ADAPTERS.md`
- `README.md`
- `START_HERE.md`
- `claude/CLAUDE.md`
- `gemini/GEMINI.md`
- `openai/OPENAI.md`
- `cortex_ops_cli/_runtime_profile_templates.py`
- `cortex_ops_cli/_check_report.py`

Verification:
- `tests/test_stop_signals.py`
- `tests/test_stop_policy.py`
- `tests/test_stop_runtime.py`
- `tests/test_hooks.py`
- `tests/test_gemini_hooks_bridge.py`
- `tests/test_openai_app_server_bridge.py`
- `tests/test_cli.py`
- `tests/test_install_surfaces.py`
- adapter validation fixtures under `tests/fixtures/adapter_validation/`

### What Explicitly Not To Touch

- do not create assisted runtime in Phase 1
- do not create a new planner layer
- do not add a generalized runtime orchestration framework
- do not broaden pack architecture
- do not chase Claude/Gemini/OpenAI parity through hidden bridge behavior
- do not add more compulsory stop-shape ritual just because it is easy to test

### Verification Plan

Proof, not vibes:

1. Kernel proof
- unchanged failed-stop gaps escalate deterministically from repair to
  reorientation to halt stage
- truthful stuck still overrides into clean terminal stuck behavior

Exact objective-gap launch bar:

- first failed stop with a new or materially changed unresolved gap must produce
  ordinary repair feedback, not terminal halt
- second failed stop with the same unresolved gap must produce explicit
  reorientation feedback, not another generic repair prompt
- third failed stop with the same unresolved gap must terminate the local native
  correction path cleanly unless the agent declares truthful stuck earlier
- this escalation must be derived only from stop-time unresolved gap state, not
  from tool chatter, local activity volume, or bridge-side strategy guesses

2. Native bridge proof
- Claude maps terminal repeated unchanged-gap failures to native termination
  cleanly
- Gemini maps them to bounded native stop behavior without inventing extra
  strategy policy
- OpenAI native mode reports the same kernel truth in output summaries

3. Launch honesty proof
- runtime status language is consistent across README, start docs, adapter docs,
  and installed profile docs
- `cortex check` reports the same runtime truth the docs teach

4. Live proof
- rerun native negative lanes where repeated failed stops previously felt rough
- confirm fewer operator-kill cases on Gemini and less ambiguous repeated-stop
  behavior on Claude

### Abort Conditions

Stop Phase 1 if:

- changes start requiring more hook phases or broader runtime ownership
- bridge behavior grows beyond translation plus narrow runtime mitigation
- launch work becomes wording churn without product truth change
- OpenAI starts driving the plan toward hidden assisted behavior inside native
  mode

### What Makes Phase 1 Good Enough To Stop

Phase 1 is done when:

- the launch story is crisp and honest
- native mode has one clear product meaning
- the exact objective-gap launch bar above is proven on the native surfaces that
  can realize it
- bridge ownership is calm and explicit
- remaining dissatisfaction is mostly "native mode cannot do more on this host
  surface" rather than "the current base is internally confused"

Phase 1 is not allowed to continue just because more cleanup is imaginable.
Once launch truth is stable, objective-gap behavior is proven at the stop
boundary, and native-mode caveats are calm and explicit, further Phase 1 work is
probably disguised Phase 2, disguised polish, or launch-avoidance.

After that point, more native-mode refinement is likely diminishing returns.

## Part 3: Phase 2 - First Assisted Runtime Mode

### Phase 2 Thesis

Phase 2 creates the first real assisted runtime mode.

This is justified because native mode has honest limits.
On some host runtimes, especially OpenAI today, native hooks cannot realize the
full humane executive-layer product. The answer is not to overclaim native mode
or to make bridges secretly smarter. The answer is to create an explicit, owned,
bounded assisted mode.

The question for Phase 2 is:

What is the smallest honest runtime ownership Cortex can take on to make the
product materially more real without becoming coercive?

### Why Assisted Runtime Does Not Betray The Philosophy

Assisted runtime is justified only if it remains:

- explicit
- bounded
- humane
- minimal
- product-real

It is not justified if it becomes:

- hidden bridge drift
- unbounded retry management
- a planner shell
- a command supervisor
- a substitute for doing the work

The moral line is simple:

Assisted mode may create a better pause-and-reorient loop.
It may not create a cage.

### First Runtime: OpenAI

OpenAI should be first because it is the weakest current realization.

Claude already has a strong native stop boundary.
Gemini already receives more live context and correction behavior than OpenAI.
OpenAI is where the product gap is most obvious:

- no dynamic session-start executive delivery from Cortex
- no same-run repair cycle
- post-tool enforcement recorded more than realized
- stop-time truth mostly arrives after the agent turn is already over

If assisted mode works there, it changes the real product trajectory rather than
polishing the strongest surface.

### Minimum Humane Assisted Runtime

The minimum assisted runtime should do exactly this:

1. establish the run explicitly as assisted mode
2. deliver session-start executive/context material deliberately
3. allow one normal task attempt
4. if stop fails, run one bounded corrective attempt using kernel-owned
   objective-gap output
5. if the unresolved gap is still unchanged or truthfully blocked, require
   truthful stuck or halt the session cleanly

That is enough.

Anti-examples:

- multi-turn autonomous planning loop
- repeated "try again" until the model passes
- runtime-level command micromanagement
- bridge invents its own judgments about best practice or design quality

### Exact Product Behavior

OpenAI assisted mode should make the product feel different in three ways:

1. Cortex becomes present before closure, not only after it.
2. A failed stop can lead to one real correction pass rather than instant
   post-hoc audit finality.
3. Repeated unchanged-gap false progress is interrupted cleanly without ritual
   thrash.

The user should feel:

- more support
- less ambiguity
- less bluff-shaped completion
- no sense of being trapped in a machine

Phase 2 is only successful if that difference is legible without reading source
code.

A user should be able to observe all of the following in one assisted run:

- Cortex is present at the start of the run, not just at the end
- a failed completion claim can trigger one real corrective pass
- the corrective pass is about the unresolved gap, not generic scolding
- the run ends in one of four clean states: accepted completion, truthful
  stuck, bounded halt for unchanged-gap false progress, or bounded incomplete
  when the gap materially moved but still does not support completion
- the assisted run feels more helpful than native OpenAI mode, not more
  controlling

### Exact Seams / Files Likely Involved

Kernel-owned signals:
- `cortex/stop_signals.py`
- `cortex/stop_policy.py`
- `cortex/stop_runtime.py`
- possibly `cortex/core.py` only if a clean session-start or retry marker seam
  is needed

OpenAI assisted runtime surface:
- `cortex_ops_cli/openai_app_server_bridge.py`
- `cortex_ops_cli/_openai_bridge_protocol.py`
- likely a new explicit assisted entrypoint rather than hiding everything under
  current native `run`
- `cortex_ops_cli/_runtime_profiles.py`
- `cortex_ops_cli/_runtime_profile_templates.py`
- `openai/OPENAI.md`

Product docs:
- `docs/ADAPTERS.md`
- `README.md`
- `START_HERE.md`
- launch-site copy surfaces if they mention runtime modes

Verification:
- `tests/test_openai_app_server_bridge.py`
- new assisted-mode tests
- adapter validation fixtures for assisted OpenAI lanes

### What Not To Do

- do not generalize assisted mode across all runtimes before the first runtime is
  proven
- do not hide assisted behavior behind the native `openai` story
- do not create a new general orchestration subsystem
- do not turn the correction loop into repeated automated retries
- do not let bridges own strategy judgments
- do not let assisted mode silently weaken the completion boundary

### Verification Plan

Assisted mode must prove product behavior, not just architecture.

1. Session-start proof
- assisted OpenAI actually receives Cortex-owned executive/context material

2. Correction proof
- one failed stop can trigger one bounded corrective pass
- corrective prompt content is derived from kernel-owned stop outputs, especially
  objective-gap state

3. Humane bound proof
- unchanged-gap repeated failure does not spiral into indefinite retries
- truthful stuck remains clean and easier than bluffing

4. Non-jail proof
- assisted mode does not introduce tool micromanagement beyond what native
  runtime already exposes
- no planner shell emerges

5. Live proof
- pass lane succeeds more often than current native OpenAI mode
- truthful failure remains truthful
- users can see the difference between native and assisted mode clearly

Success should be judged as product proof, not bridge cleverness:

- higher truthful completion quality on the shared harness than native OpenAI
- fewer "audit after the fact" endings where the model never had a real chance
  to correct
- no growth in retry thrash or supervision theater

### Abort Conditions

Stop Phase 2 if:

- the design starts requiring more than one bounded corrective attempt
- the bridge begins owning strategy inference not present in kernel outputs
- mode boundaries become confusing to users
- assisted mode cannot be explained simply in runtime docs
- the implementation starts looking like a general agent runtime rather than a
  minimal product layer

### What Counts As Drift Into Jail Logic

- repeated automated repair loops
- mandatory planner checkpoints
- compulsory command rituals before every stop
- bridge-written behavioral doctrine replacing kernel evidence
- increasing feelings of supervision without corresponding gains in truth or code
  quality

## Part 4: Relationship Between Phases

### What Must Finish In Phase 1 Before Phase 2 Starts

- native-mode runtime honesty must be stable
- kernel-owned objective-gap escalation must have a clean surface
- bridge translation boundaries must be explicit
- OpenAI native mode must be clearly described as native, experimental, and
  limited

Without those, Phase 2 cannot stay honest.

### What Can Intentionally Wait

- assisted mode for Claude
- assisted mode for Gemini
- generalized runtime-mode abstractions
- broader product packaging around assisted runtime
- any ecosystem or platform story

### What Phase 1 Should Design So Phase 2 Has A Clean Seam Later

- kernel outputs should expose escalation state plainly
- runtime docs should introduce native-mode language now
- check/report surfaces should avoid implying one universal runtime experience
- bridge docs should state what is translation versus mitigation

### What Would Be A Mistake To Pull Forward

- OpenAI assisted correction loop hidden inside native mode
- multi-turn runtime ownership
- cross-runtime assisted abstractions before the first proof
- planner-style correction surfaces

## Part 5: Strategic Judgment

### Does This Move Cortex Closer To Its Goals?

Yes.

It keeps the narrow question intact while addressing the actual product gap:
runtime realization.

### Does It Address Claude, Gemini, And OpenAI As They Really Are?

Yes.

- Claude is treated as the best current native surface, not the universal model.
- Gemini is treated as philosophically promising but operationally rough.
- OpenAI is treated as the weakest native realization and the right first
  assisted-runtime target.

### Are These The Moves A Genius Obsessed With Cortex Would Take?

Yes, if that genius cared about product truth more than elegance theater.

They would:

- refuse to overclaim native mode
- refuse to solve runtime weakness by adding ritual
- refuse to let bridges quietly become the product
- strengthen native mode until it is launch-worthy
- then explicitly build the smallest assisted mode that changes the weakest real
  surface

They would not spend the next six months polishing local kernel beauty while the
product remains strategically capped.

### Biggest Risks Of This Plan

- Phase 1 drifts into docs-only honesty with too little product improvement
- Phase 2 drifts into hidden runtime ownership before mode boundaries are clear
- OpenAI assisted mode becomes an orchestration hack instead of a product layer
- objective-gap escalation gets broadened into strategy judgment

### What A Worse Two-Phase Plan Would Look Like

Naive version A:
- Phase 1: polish docs
- Phase 2: vague future runtime parity

Failure:
- elegant under-realization

Naive version B:
- Phase 1: add more strict JSON and more hooks
- Phase 2: more control until OpenAI behaves

Failure:
- jail logic

Naive version C:
- Phase 1: keep refining Claude and Gemini
- Phase 2: someday maybe solve OpenAI

Failure:
- strategic avoidance of the weakest product surface

### If We Execute This Well, What Is Different In 3-6 Months?

Cortex becomes:

- a launch-worthy native-mode product with sharp honest boundaries
- a repo whose philosophy and implementation agree more often
- a product that visibly helps agents reach truth without ritualized pressure
- a system with one real assisted runtime proof, not just a theory of one

Most importantly, Cortex becomes easier to trust for the right reason:

not because it sounds principled,
but because the product shape makes bluffing harder than doing the work while
still treating the agent like something worth helping rather than containing.
