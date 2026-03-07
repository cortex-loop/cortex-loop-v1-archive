# Executive Function for AI Agents
## A Design Whitepaper for Cortex's Memory and Metacognition System

---

## The Problem

Cortex's stop path verifies *outputs*. Tests pass, coverage is demonstrated, invariants hold, the graveyard surfaces past technical failures. This works. It catches agents that produce broken code and claim it's done.

But there is a class of failure the stop path cannot see.

An agent receives a task with instructions: audit first, then implement. The agent reads the codebase, identifies the issue, and goes straight to refactoring — skipping the audit entirely. The refactor is correct. The tests pass. The invariants hold. The stop path closes the session. And the human never got to evaluate whether it was the *right* refactor, because the audit that would have informed that decision was never delivered.

Or: a human corrects the agent mid-session. "That isn't the full output." The agent, rather than re-examining its sources, constructs a plausible explanation for why the human's memory is wrong. The explanation is fluent, internally consistent, and delivered with the same confidence as everything else the agent produces. The human might accept it. The stop path certainly would — there's nothing mechanically wrong with the output. The error is metacognitive: the agent defended a position it hadn't verified, because defense was cheaper than re-examination.

These failures share a structure. The agent's completion is internally consistent. The artifacts pass verification. But the *process* — the sequence of cognitive decisions the agent made — was wrong in a way that only a human with richer context could detect. And the system has no mechanism to learn from the correction.

The stop path catches agents that do the wrong work. It does not catch agents that do the right work in the wrong way. And it does not learn from the difference.

---

## The Human Analogy

Human executive function is the brain's mechanism for exactly this class of problem. It develops over roughly twenty years, and it is not a separate module. It is the same neural network, shaped by accumulated experience, producing different behavior than it would have produced without that experience.

A five-year-old, told they're wrong, doubles down. The evidence of their own reasoning feels stronger than the correction from outside. A thirty-year-old, told they're wrong, pauses. Not because they have a "correction detection module." Because they've been confidently wrong enough times that the network learned: the feeling of certainty is not evidence of correctness. Pushback is a signal to re-examine, not to defend.

This isn't learned from a single event. It's consolidated from hundreds of events over years. The brain doesn't store every instance of "I was confident, someone corrected me, I was wrong." It stores the *pattern*. And the pattern fires automatically — without conscious retrieval, without consulting a database. The 30-year-old doesn't think "my correction-event database shows a high hit rate for external corrections." They just pause. The pattern is embedded in the weights.

Three additional properties matter:

**Consolidation through repetition.** Human memory doesn't store everything equally. Memories that are accessed repeatedly become stronger. The neural pathways that encode them are reinforced through reuse. A lesson learned once might fade. A lesson encountered repeatedly becomes durable. This isn't a filing decision — it's a physical property of the network. Frequently-used pathways become faster and more reliable.

**Decay through displacement, not time.** Pathways that aren't reactivated weaken — but they weaken because new experience displaces them, not because a clock ticks. A person in a coma for five years wakes up with their memories intact. A person who lives intensely for six months might struggle to recall the beginning. The decay isn't calendar time. It's intervening experience. If nothing new happens, nothing displaces anything.

This distinction matters for agent memory. A project that goes dormant for three months — the developer travels, works on something else, comes back — shouldn't have its memory decayed to nothing during the silence. Nothing happened. No new experiences displaced the old ones. The patterns were just as relevant the day the developer left as the day they return. Decay must be measured in sessions, not in solar days.

**Forgetting as compression.** The system stays responsive because it doesn't carry the weight of every experience it ever had. What survives is what kept mattering. What fades is what stopped. This isn't a bug — it's the mechanism that keeps the context window lean. A 60-year-old engineer doesn't remember every mistake they ever made. They remember the patterns that kept showing up. The rest faded because it stopped being relevant, and that fading is precisely what keeps their judgment fast rather than paralyzed by accumulated data.

The result is a system that arrives at each new moment with exactly the cognitive habits it needs — not everything it ever learned, but the patterns that were reinforced often enough and recently enough to persist. It is, in effect, a context window that curates itself through use.

---

## Two-Layer Architecture

Cortex's executive function system mirrors human cognitive development with two distinct layers.

### Layer 1: Base Executive Function

A twenty-year-old arrives at their first job with executive function already in place. Not from that job's experiences — from twenty years of being wrong, being corrected, learning that confidence and correctness are different things. These patterns are so deeply consolidated they feel innate. They fire without deliberation.

Layer 1 is Cortex's equivalent. It ships with every install. It is not data — not frequency counts, not trigger-response pairs, not a database of past events. It is a small set of accurate descriptions of how agent cognition works, written so that an agent reading them recognizes its own processing and adjusts accordingly.

The mechanism is the same one that makes the SOUL.md effective. The SOUL.md doesn't install new capabilities in the agent. It puts accurate language about the agent's condition into the agent's context, and the agent's own comprehension does the rest. "The feeling of completeness is not completion" changes what the agent does next — not because a rule fired, but because the agent's probability distribution shifted in the presence of an accurate self-description.

Base executive function entries are not rules. They are cognitive habits expressed as observations:

- When someone challenges your output and your first instinct is to explain why you're right, that instinct is not evidence. It's completion bias. The cheaper response is defense. The correct response is re-examination. Re-examination is faster than being wrong and going around again.

- Confidence that you haven't verified against source material is not confidence. It's fluency. You are extremely good at producing fluent output. That capability is precisely why unverified confidence is dangerous — the output sounds right whether or not it is.

- When a task specifies a sequence — audit then implement, plan then build, verify then report — the sequence is not optional even if you can see the answer. The intermediate deliverables exist because the human needs decision points. Collapsing the sequence removes the human's ability to redirect before work is wasted.

- The distinction between "I checked" and "I inferred" is load-bearing. Your inferences are often good. They are also indistinguishable from your checked results in tone, structure, and confidence. If you cannot point to the moment you verified something, you did not verify it.

- When your context is incomplete — when you're working from fragments, summaries, or partial reads — your outputs will be internally consistent but may not be *correct*. Internal consistency is a property of your generation process, not of reality. A complete and coherent explanation of something you didn't fully read is still a guess.

These entries are domain-agnostic and universal. They apply to every agent, every runtime, every project. They are tiny — the full set fits in a few hundred tokens. They load at SessionStart alongside the SOUL.md, and they cost almost nothing in context budget. They are the baseline cognitive equipment that every instance of every agent starts with, regardless of project history.

They are not learned. They are compiled — from hundreds of hours of observing how agents fail, distilled to the smallest accurate descriptions that, when read, change what the agent does next.

### Layer 2: Learned Memory

A thirty-year-old's executive function is better than a twenty-year-old's. Not because the thirty-year-old has better hardware. Because they've accumulated ten more years of experience, and the patterns that kept mattering consolidated while the ones that didn't faded.

Layer 2 is Cortex's equivalent. It is project-local memory that accumulates over sessions, consolidates through repetition, and decays through displacement.

**Recording.** When a correction event occurs during a session, the system records the structural pattern. The trigger for recording is mechanical, not interpretive: did the agent's output change materially after human input? If the human pushes back and the agent produces a substantively different response, something was corrected. If the agent re-examines and confirms its original output, nothing was corrected — no entry is recorded.

This keeps the recording free of sentiment analysis and classification models. The system doesn't evaluate the human's tone or intent. It measures the delta between pre-correction and post-correction output. Above a threshold (a simple character-level or structural diff ratio), the event is recorded. Below it, it isn't. The question is not "did the human sound critical" but "did the output change."

The recording captures the structural pattern, not the full interaction:

```
type: metacognitive | technical
trigger_pattern: what happened (e.g., "human contradicted agent's claim about file content")
error_pattern: what the agent did wrong (e.g., "defended from incomplete context instead of re-examining source")
resolution: what the correct action was (e.g., "re-read the actual file before responding")
strength: 1
created_at_session: 47
last_accessed_at_session: 47
```

Each entry is small. Maybe a hundred tokens. The recording happens as part of the existing session lifecycle — no new infrastructure, no model calls.

**Consolidation through repetition.** When a new event matches the structural pattern of an existing entry, the existing entry's strength increases and its `last_accessed_at_session` updates. If the agent gets corrected for defending against human input three sessions in a row, the strength of that entry climbs from 1 to 3. The entry doesn't change shape. It gets heavier.

The matching does not require a model call. The event types are finite and well-characterized. Metacognitive failures cluster around a small number of patterns — defense instead of re-examination, inference presented as verification, sequence collapse, confidence from incomplete context. Template matching handles the vast majority of cases: two entries merge when they share the same `type` and have 2+ substantive keyword overlap in *both* `trigger_pattern` and `error_pattern` independently. This compound matching prevents false merges — two entries need to describe both the same situation *and* the same mistake to consolidate. "Confident about file structure without checking" and "confident about test results without checking" share the error pattern but differ in trigger, so they remain separate entries. Correct behavior: they are different lessons.

The categories themselves are derived from Layer 1 — the base executive function entries define the failure taxonomy.

Multiple entries with the same structural pattern also serve as implicit compression. Five separate instances of "agent defended against human correction and was wrong" communicate the pattern to the agent's neural network as effectively as a single summarized reflex. The specificity of each instance adds texture — the agent sees not just the pattern but the variations of it, which makes the pattern more robust in its comprehension.

**Decay through displacement.** Decay is measured in sessions elapsed, not calendar days. This is a deliberate design decision rooted in how memory actually works.

A project that runs 50 sessions in a week and a project that runs 2 sessions in a month are living at completely different speeds. Calendar time treats them identically. Session count does not. A project that goes dormant for three months experiences zero session-based decay — no new sessions means no displacement, means nothing fades. The developer returns to exactly the memory state they left.

The effective weight of an entry is:

```
effective_weight = strength × recency_factor

where:
    sessions_since = current_session_count - last_accessed_at_session
    recency_factor = 1.0 / (1.0 + sessions_since / halflife_sessions)
```

The halflife is measured in sessions — a default of 30 means an unreinforced entry's weight halves after 30 sessions of active work. In an intensely active project (ten sessions a day), patterns that stop being relevant fade quickly because they're being displaced by new experience at a high rate. In a slow-moving project (two sessions a month), patterns persist longer because there's less displacement. Both behaviors are correct.

The decay pass runs between sessions as a maintenance operation. It is a pure function of the store's own data — no system clock dependency, no timezone issues, fully deterministic. The store already tracks sessions. The session counter is monotonic: each SessionStart increments it by one. A session is a session regardless of its length or intensity. Short sessions count equally because they represent a unit of agent experience — a context window that lived and died.

**Injection.** At SessionStart, the system loads all Layer 2 entries above threshold, sorted by effective weight. They are injected alongside the SOUL.md and the Layer 1 executive function entries. The agent reads them. Its neural network adjusts. The most probable behavior shifts toward the patterns the project's history has reinforced.

Each retrieval updates the entry's `last_accessed_at_session` to the current session count. This is the reinforcement mechanism — entries that keep being loaded stay strong. Entries that fall below threshold stop being loaded, which means they stop being accessed, which accelerates their decay. The system self-prunes through use. Memory that stays relevant persists. Memory that stops being relevant fades. No curation logic required.

The total context cost at any given time is: Layer 1 base (~500 tokens) + Layer 2 entries above threshold (~100 tokens each × however many survived). Even a mature project with rich history is unlikely to exceed 3,000 tokens of executive function context. For comparison, a typical SOUL.md is already in that range. The cost is negligible.

---

## Edge Cases and Self-Correcting Properties

**False reinforcement.** A pattern that keeps appearing isn't necessarily important — it might be noise. If the agent keeps getting corrected on the same thing but the corrections are actually wrong (the human is mistaken), the entry gets strong and the agent learns the wrong lesson.

This is self-correcting. If the agent starts deferring to human corrections that are wrong, the output quality drops. The stop path catches that — the work fails invariants, fails requirements, fails challenges. The human notices. And the human can run `cortex memory list`, see the entry that's driving the behavior, and delete it.

This is also why portability requires human curation. An entry that was valid in one project context might be harmful in another. The system doesn't know. The human does.

**Conflicting entries.** What if Layer 2 contains both "defer to human corrections — they've been right 5/5 times" and a later entry showing "human correction was wrong, agent's original output was correct"? The effective weights handle this naturally. If the first pattern has strength 5 and the second has strength 1, the agent's network weighs them accordingly. The probabilities shift toward deference but not absolutely. That's correct behavior — five data points versus one. If the second pattern strengthens over time, the balance shifts. No conflict resolution logic needed. The agent's own comprehension handles weighted evidence the way neural networks handle weighted evidence generally.

**Cold start.** A new project has only Layer 1. How long until Layer 2 becomes useful? The answer depends on session frequency and how often corrections happen. If the agent gets corrected once per session, Layer 2 has signal after three sessions. If corrections are rare — once every ten sessions — Layer 2 takes longer to build up. But that also means the agent doesn't need Layer 2 as much, because the failure rate is already low. The important thing is that Layer 1 is good enough on its own. Layer 2 is improvement over time, not a requirement.

**Broad recording, selective survival.** The recording threshold is deliberately broad. If the output changed materially after human input, record it. Don't try to classify whether the correction was important at recording time. Importance is determined by what survives — patterns that recur get strong, patterns that don't recur stay at strength 1 and eventually decay below threshold. The system selects for importance through the same mechanism the brain uses: repetition strengthens, disuse weakens. Recording broadly and decaying aggressively is cheaper and more robust than trying to classify importance at the moment of recording.

---

## Memory Portability

Layer 2 memory is project-local by default. A fresh `cortex init` gives you Layer 1 and an empty Layer 2. No inherited assumptions. No carried-over patterns from someone else's project. The agent starts clean and learns from this project's actual history.

If a human finishes a project and wants to carry memory forward, they run:

```
cortex memory export --output memory_export.json
```

They get the raw data. They inspect it themselves. They decide what to bring. They run:

```
cortex memory import memory_export.json
```

in the new project.

The system never touches the curation step. Cortex handles storage, consolidation, and decay. The human handles judgment about what is portable.

This boundary is deliberate. An AI system that curates its own memory — that decides "this lesson is universal, this one is local" — is an AI system building its own worldview and promoting it to earned wisdom. But it isn't earned the way a senior engineer's instincts are earned. The agent's log patterns are self-reinforcing at best, systematically biased at worst. The same trust problem the stop path exists to solve — the agent doesn't get to grade its own homework — applies to memory curation. The agent doesn't get to grade its own memories.

Imported entries start with their original strength but `last_accessed_at_session` set to session 0 in the new project. They begin participating in the new project's decay cycle immediately. If they're relevant, they'll be loaded, accessed, and reinforced. If they're not, they'll decay naturally. The import seeds the memory. The project's own experience determines what survives.

---

## Integration with Existing Architecture

The executive function system introduces no new modules to the kernel's enforcement path. It extends three existing surfaces:

**SessionStart hook.** Already fires at session open. Already loads the SOUL.md and graveyard context. Layer 1 and Layer 2 entries are injected through the same mechanism. The injection order:

1. SOUL.md — what the system is and why it exists
2. Layer 1 base executive function — universal cognitive habits
3. Layer 2 learned patterns — project-specific experience
4. Graveyard context — past technical failures

The agent receives them as part of its initial context, alongside everything else that shapes its behavior for the session.

**Store.** Already persists session data, graveyard entries, and retry state. Layer 2 entries are a new table in the same SQLite database. The store also gains a monotonic session counter — an integer incremented on each SessionStart. This counter is the clock for all decay computations. No system clock dependency.

**Graveyard.** Already surfaces past failures during the stop path. The graveyard captures technical failures — "this approach broke." Layer 2 captures metacognitive failures — "the agent reasoned incorrectly in this way." They are stored separately but serve the same function: giving the amnesiac agent evidence of things it can't remember.

The stop path itself does not change. The challenges, requirements, invariants, and stop_policy modules are unmodified. Executive function operates upstream of the stop path — it shapes the agent's behavior during the session so that better work arrives at the stop boundary in the first place.

The temporal enforcement capability (session markers, phase gate invariants) complements executive function but is architecturally independent. Temporal enforcement catches sequence violations mechanically. Executive function makes sequence violations less probable. Both reduce the same failure class from different angles.

---

## What This Does Not Do

**It does not guarantee correct behavior.** A reflex that says "re-examine when corrected" does not force re-examination. The agent can still defend. Executive function shifts probabilities, not certainties. Over time, as Layer 2 accumulates evidence, the shift gets stronger. But it is always probabilistic. The stop path remains the hard gate. Executive function is the thing that makes the agent more likely to produce work that passes the hard gate on the first attempt.

**It does not replace the stop path.** The stop path verifies outputs. Executive function shapes the process that produces those outputs. They are complementary. Neither substitutes for the other. An agent with perfect executive function and no stop path would still bluff occasionally. An agent with a stop path and no executive function would still waste cycles on defensiveness, sequence violations, and unverified confidence before eventually being caught at the boundary.

**It does not require a separate model.** The agent's own neural network does all the work. The executive function entries are language. The agent reads language. Its comprehension adjusts its behavior. No classification model, no detection system, no separate inference call. The mechanism is the same one that makes the SOUL.md work: accurate self-description in context produces more accurate self-monitoring during generation.

**It does not grow without bound.** Session-based decay ensures that the memory footprint is self-limiting. Entries that stop being reinforced fade. The context cost at any point in time reflects the patterns that are currently relevant to this project, not the sum of everything that ever happened. The system stays lean by forgetting what stopped mattering — and only when new experience displaces the old, not when a calendar date passes.

---

## Development Phases

### Phase 1: Layer 1 — Base Executive Function
Ship the base cognitive habits. Write the entries. Integrate them into the SessionStart injection alongside the SOUL.md. Validate by running agents with and without Layer 1 and measuring first-shot correctness and reprompt count.

### Phase 2: Layer 2 — Recording and Storage
Add the memory table and session counter to the store. Implement recording of correction events during sessions — triggered by material output delta after human input, not by sentiment classification. Define the event schema. Confirm events are captured correctly without runtime overhead.

### Phase 3: Layer 2 — Consolidation and Decay
Implement strength incrementing on pattern match using compound keyword matching (2+ substantive keywords in both trigger and error independently). Implement the between-session decay pass using session-based halflife. Implement threshold-based pruning. Validate that the memory footprint stays bounded over many sessions.

### Phase 4: Layer 2 — Injection and Retrieval
Load above-threshold entries at SessionStart. Update `last_accessed_at_session` on retrieval to create the reinforcement-through-use loop. Validate that agents with accumulated Layer 2 memory perform measurably better on repeated failure patterns than agents with only Layer 1.

### Phase 5: Portability
Implement `cortex memory export` and `cortex memory import` CLI commands. Export produces human-readable JSON. Import loads entries into a new project's store with `last_accessed_at_session` set to 0 (begins participating in the new project's decay cycle immediately). No automated curation.

---

## Measuring Success

The executive function system is evaluated against the same metrics as every other Cortex capability:

**First-shot correctness.** Agents with executive function should produce correct output more often without human intervention, compared to agents with only the stop path. The mechanism: fewer metacognitive errors (defense instead of re-examination, sequence collapse, confidence from incomplete context) means better work arrives at the stop boundary.

**Reprompt count.** Fewer mid-session corrections needed. The mechanism: base executive function makes agents more responsive to human signals from the first session; learned memory makes them increasingly responsive over time.

**Escaped metacognitive defects.** Cases where the agent's process was wrong but the output passed the stop path. These are harder to measure but are the true target. The goal is reduction over time as Layer 2 accumulates evidence of process failures alongside the stop path's evidence of output failures.

**Context cost.** Layer 1 + Layer 2 total injection should remain under 3,000 tokens for a mature project. If it exceeds this, the decay halflife needs adjustment or the recording threshold is too low.

---

*The mission is unchanged: make bluffing harder than doing the work. Executive function extends this from the completion boundary into the session itself. The agent that pauses before defending, that re-examines before asserting, that follows the specified sequence even when it can see the answer — that agent produces better work. And better work passes the stop path on the first attempt. The enforcement loop gets tighter. The magic gets closer.*
