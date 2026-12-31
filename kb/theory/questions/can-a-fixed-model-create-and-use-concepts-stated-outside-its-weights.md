---
type: types/note.md
description: "Can agents build expertise with written concepts and use it to create further ones? Tests separate classifying a case, reusing a judgment, and finding a way to keep the work affordable."
brief: can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.brief.md
traits: [has-external-sources]
tags: [learning-theory, continual-learning, discovery, context-engineering]
---

# Can a fixed model create and use concepts stated outside its weights?

## Stakes

**Can agents with fixed model weights develop expertise in a concept they
first encounter in writing, then use that expertise to create another
concept?** [Retaining what changes later behavior](../deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md)
gives the system a way to learn. A successor still has to work out when
an earlier distinction matters and what follows from it.

Our conjecture is comparative. On investigations that build new concepts
on earlier ones, a community using today's fixed models, a shared wiki
and executable procedures can reach a level of complexity beyond what an
individual practitioner can handle in the same time with the same starting
materials and programming tools. The [research program](../../articles/research-program.md)
asks how far improving what investigators pass on can take us. Whether
accumulation could continue without limit is a stronger question. Both
learners might eventually encounter a step neither can manage.

Speaking of the concepts formed in training, Richard Sutton says "All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) His case for continued weight updates leaves open how far a community can get by improving its written explanations, instructions and programs.

Sergey Levine points to a different challenge: "You might learn something that allows you to see something from the past in a new way." ([Levine](../../sources/sergey-levine-general-purpose-robotics-2027.ingest.md), verbatim) He expects weight updates to connect new experience with earlier knowledge. That raises a question for us: could agents using a fixed model discover which earlier judgments a newly written distinction gives them reason to reconsider?

## What counts as a concept here

We use “concept” in the ordinary sense of a representation that stands for a kind and helps us sort cases and draw inferences.

A written definition already counts. When a model interprets a name and its usage conditions as guidance, the concept has a natural-language [representational form](../definitions/representational-form.md). When a program mechanically applies an explicit predicate, the concept has a formal-symbolic form. Both are [localized forms](../definitions/representational-form.md#applying-the-labels). A reviewer can point to the relevant unit and edit it.

We call a concept **stated** when it has such a unit. We call it **native** to a model when the model can apply it without being supplied the unit or its verdict. A concept can be both. Our question is hardest when the model needs help with a concept introduced after training.

## Comparison with mathematical definitions

Consider a chain of explicit definitions. Each introduces a name by a
condition in terms already available. If we can substitute the conditions
until only familiar terms remain, every claim using a new name has a
translation into the old vocabulary. Even then, writing out the translation
can be expensive. A condition that uses its predecessor twice can double
the text to be expanded at each level.

What makes a concept cheap to use? Consider the composition of two
continuous functions. Once we know that each function is continuous
and that the composition is defined, we can invoke the theorem about
composition. We can do this without opening the definition of continuity
or reconstructing the proof of the theorem. Establishing continuity for
an unfamiliar function may still take work.

This example separates three things a successor can inherit.

- A **definition** states what qualifies. A familiar name such as
  *continuous* can also suggest an everyday meaning that would mislead
  a reader of the proof.
- A **judgment about a case** establishes that a particular function
  qualifies, under stated assumptions.
- A **consequence** licenses a further inference when its premises hold.
  The same consequence can help with many new cases.

[An abstraction can remove prerequisites for the next advance](../abstraction-can-remove-prerequisites-for-the-next-advance.md)
when the successor can establish those premises and has grounds for relying
on the result. A proof can check an application while leaving open whether
the definition was worth choosing. And where a model interprets prose,
even the effect of substituting a defining condition needs testing.

## The sub-conjecture

A fresh instance of a fixed model can use a concept supplied in localized
form. A system of such instances can also create and select useful concepts,
including ones defined in terms of earlier acquisitions. These claims can
come apart.

- **Use.** Given a stated concept it lacks natively, the model can sort new
  cases and draw inferences about as well as with a native concept of similar
  difficulty. [The single-definition conjecture](../llm-agents-may-put-a-definition-to-work-much-like-code.md)
  asks what a definition can do across tasks.
- **Creation.** Agents can propose a distinction, test alternatives and
  select one that helps later investigators. If people have to supply or
  choose every fruitful distinction, competent use alone leaves the
  community dependent on them.

Once a definition is available, [agents can keep learning how to use it](../learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md).
An agent might discover a sufficient condition for membership or write a
program that checks it. Another might discover what follows from membership.
A later agent can use either result in defining a further concept. This
is the step we want to see repeated.

### What would stop the sequence?

An internalized concept may influence a decision without taking up prompt
space. An external one incurs [recurring costs](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).
The system has to recognize when to use it, supply enough of its meaning
to act on and guard against a familiar reading taking over. A program can
do some of this work outside the call. Its cost includes preparation,
execution and checks that it still applies.

For a chain of definitions without cycles, take **depth** to be the
length of the longest path of definitions back to the model's native
vocabulary. Take **width** to be the number of stated concepts a step
must apply together. Neither counts the tokens, computation or judgment
each concept requires.

There are two ways the proposed route to accumulation could fail on a
given family of tasks, at a required accuracy and within a total budget.

- **Unfolding becomes unaffordable.** A successor must keep opening
  definitions beneath the current one. Opening a few levels is compatible
  with the conjecture. The obstacle arises if deeper concepts force enough
  additional work to exhaust the budget even after allowing for reuse,
  separate calls and executable checks.
- **Too many concepts must be applied together.** Even with trustworthy
  intermediate results, every affordable way of solving the task leaves
  some step wider than a call can reliably handle. A failed attempt shows
  where that method broke down. A successful method gives an upper bound
  on the smallest width required. Establishing a lower bound requires
  saying which operations, prior knowledge and resources are available.

[Resolving references takes work](../model-resolved-indirection-adds-interpretation-work-to-llm-execution.md).
[Performance can deteriorate before the token limit](../soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md)
even where a different arrangement of calls succeeds. A limit on a single
call matters to the whole system when the work left in its
[most demanding call](../feasibility-is-the-heaviest-forks-net-load.md)
cannot be reduced enough within budget.

## Evidence so far

- **Shallow use in ordinary work.** The vocabulary table in `AGENTS.md` registers about twenty terms with linked definitions. Agents working here apply terms such as [codification](../definitions/codification.md) and [program refinement](../definitions/program-refinement.md) in ordinary work. This is observation under normal operation. No run removed a definition to see whether competence dropped, and several registered terms are close to meanings the model already has. Some registered definitions rest on others. For example, [decomposition-based answerability](../definitions/decomposition-based-answerability.md) rests on [system decomposition](../definitions/system-decomposition.md), but the depth of the chains used in these tasks is unknown.
- **A familiar meaning competes with the stated one.** The [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) lists terms where a registered sense and at least one other sense share a name: two concepts under one name. Each record exists because a written decision was needed to keep them apart. [Vocabulary collisions should be prevented at write time](../vocabulary-collisions-prevented-at-write-time-not-read-time.md) gives the mechanism: when an excerpt drops the qualifier, "the prior pulls toward the common reading". The ledger shows that defending a stated sense costs effort. It does not measure how often an agent resolves the wrong sense.
- **People selected proposals.** In [one Commonplace revision](../evidence/commonplace-revision-used-theory-guided-computational-search.md) a model proposed changes from retained theory and the operator selected among them. The autonomous version of the creation claim has no support here. [What gaps remain in our learning loop?](./what-gaps-remain-in-our-learning-loop.md) lists the operator roles that remain.
- **Selecting a concept remains open.** One paper asks "Vocabulary autonomy: can it create and reuse new conceptual primitives?" ([vocabulary and verifier gaps](../../sources/beyond-fixed-representations-vocabulary-verifier-gaps.ingest.md), verbatim) We also need a way to judge which proposals to keep. [Learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) explains why a fixed evaluator cannot credit a concept whose value its criteria cannot express. [Can an LLM recognize a useful new concept?](./can-an-llm-recognize-a-useful-new-concept.md) asks whether the model can make that judgment itself.

None of this is a test the sub-conjecture could have failed.

## Tests

For the model comparisons, use fresh instances of one fixed model. Keep
the cases, tools and budget the same except for the intervention under
test. Score new cases, including near misses. Record accuracy, the largest
context used by any call, total work and human help separately. Include
the cost of preparing, finding, checking and revising what later calls use.

### Does the stated condition govern the answer?

- **Ablation.** Compare the definition with its name alone, examples alone
  and neither. A drop on removing the condition tells us what it
  [contributed on this path](../linked-note-durable-payload-is-what-consumption-path-cannot-supply.md).
  A tie with examples alone could mean they already suffice.
- **Edit propagation.** Change one condition. Predict which verdicts should
  change and which should stay put before running the test. A stale
  judgment, a missed edit and a familiar sense overriding the new one can
  all produce the old verdict.
- **Coined name against redefined word.** Give the same definition under
  each name. Does the coined name reduce wrong-sense verdicts or the
  explanation needed to prevent them? A tie would weaken this reason for
  preferring a coined name.

[Case 12 in the proposal-selection checks](../definitions/selection-based-learning-checks.md#case-12-keeping-a-current-decision)
offers a pilot for edit propagation. A sequencer chooses a landing
schedule, checks whether it is still feasible and can discard it. The
revision of 15 December 2026 allows retention over a stated horizon.
Here is how that affects the test for a
[proposal-selection loop](../a-proposal-selection-loop-requires-search-evaluation-and-retention.md).

| What does the sequencer retain and evaluate? | Earlier reading | Revised reading |
|---|---|---|
| The schedule within this session | Outside | Inside |
| The schedule across sessions | Outside | Outside |
| The procedure for choosing schedules | Outside | Outside |

Give different agents the two readings without the change history or
verdicts. Use unfamiliar analogues. Can an agent explain why the check
can reject a schedule yet leave the procedure untouched? Then change the
case so that the sequencer tests competing procedures and keeps the
winner for later sessions. Give a successor that judgment. Can it
identify what else it needs to know to distinguish [single-loop from double-loop learning](../definitions/single-loop-and-double-loop-learning.md)?
The deciding fact is whether the sequencer can revise the criterion
that governs the choice of procedure.

### Can the agent find earlier judgments worth revisiting?

Give an agent an archive of past reviews and a new written distinction that names none of them. For example, [a warning can arrive before rehearsal but too late to bring a missing stool](../recombining-familiar-concepts-can-yield-a-new-distinction.md#what-could-keep-a-distinction-out-of-reach). Which reviews concluded that the director could act on the warning merely because it was sent? Which established only that it was sent? Include the original messages and departure times so the agent can check.

Identify the affected judgments and the ones that should stand before the trial. Compare runs with and without the distinction. Score which reviews the agent selects separately from how well it explains and corrects each overstatement. In a separate run, name the affected reviews. Success only when given that list would point to a difficulty finding relevant cases. Neither result tests whether the agent could invent the distinction.

### How much of a definition chain must travel together?

Suppose a project publishes a note if two independent reviews approve
the current version. Two sessions using the same model approved it.
One project accepts separate sessions as independent. Another requires
different model families. Give agents the same records and publication
rule but withhold the definition of independence. An agent has grounds
to ask which policy applies. The records alone cannot settle the matter.

**Depth.** Build longer chains with analogous pairs of cases. Test three
different jobs.

1. Can the agent decide whether the reviews qualify from the records and
   the applicable definitions?
2. Give a successor the publication rule and a checked judgment that two
   independent reviews approved this version under the project's policy.
   Can it conclude that the note qualifies without the logs or the
   definition of independence? Now reveal that separate sessions suffice.
   Can it tell that the model families are still unknown?
3. Can the system produce and reuse the judgments itself, then reopen the
   affected ones when the policy changes? Prepare reusable results before
   revealing the downstream questions.

For the third job compare supplying the full chain, substituting each
defining condition into the next and letting agents consult lower levels
as needed. Vary depth separately from input length where possible and
report any expansion. Equal accuracy at lower peak load would support a
capacity advantage. If total work exceeds the budget, that advantage has
yet to make the task affordable.

**Width.** Hold the number of definitions fixed and vary how many must
interact in the proposed solution. Compare with tasks of the same shape
using familiar concepts. Then allow agents to reorganize the work, including
the step that combines partial answers. A decline in the first comparison
can coexist with success in the second.

### Can the system create a useful distinction?

At the next disputed boundary, let agents propose competing definitions
and choose one on an initial set of cases. Draw one rejected proposal at
random before revealing the later cases. Give fresh agents the chosen
definition, the sampled alternative or neither. Compare their ability to
predict a consequence or design a repair on the later cases. Have independent
judges score the results. Record who supplied each distinction and who
selected it. If the rejected proposal consistently helps more than both
the chosen one and the baseline, the agents generated a useful distinction
and missed its value. Reconstructing the known schedule revision would
leave foresight untested.

### How far can each learner go?

Compare a community of fixed-model agents with individual practitioners
on the same sequence of unfamiliar investigations. Each practitioner
works alone without model assistance. The agents receive no human guidance
during a run. Both sides start with the same records, reference works and
programming tools. Both can take notes and write programs. Give them the
same elapsed time. Set the computing budget for each side in advance,
counting all model calls against the agents' budget. Set the accuracy
required on fresh cases and how to summarize the individual scores before
the comparison.

Increase the depth or joint use of concepts required by the reference
solution. Let each side find a better approach. At what level can each
still solve new cases and use an earlier result to develop a useful
further distinction? Repeat across practitioners and independent runs.
If the agents reach no higher than the typical individual at the required
accuracy, the comparison goes against the conjecture for that task family.
Compare the agents with and without their accumulated methods to see how
much of any lead depends on what they learned.

## Scope

We infer native competence from behavior. An agent might reconstruct a distinction from the task or recognize a familiar idea under a new name. Ablation and edit tests probe reliance on a particular statement. They cannot establish what the weights contain. [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md#open-questions) keeps the related question of when two formulations express the same concept.

Supplying a definition bypasses [the problem of noticing when it matters](../knowledge-storage-does-not-imply-contextual-activation.md). For a test of the whole system, give the next investigator an ordinary task without naming the concept. Record whether the procedure brings it into use and whether that changes a decision. A system advantage could come from software or the division of labor even if no individual model call can match a person.

## Unsettled

Which benefits of changing a model’s internal representations could a team reproduce by reorganizing its written knowledge, and at what cost? Finding the right cases during a deliberate review leaves open whether an agent would see an old case differently when it next encounters it without a prompt to reconsider.

- **What is the per-invocation limit on joint use?** "Integration capacity" has been used for this limit in discussion. The term is not registered, and it collides with the Integration phase of the [discovery lifecycle](../definitions/discovery-lifecycle.md). The limit may be the soft-degradation boundary under another name, or a distinct quantity.
- **Does the width of a step grow as the record grows?** The KB has no measurement of how many registered terms its own tasks apply together, or of whether that number has risen. Can agents find a better [decomposition](./when-do-we-need-decomposability.md) when a step becomes too wide?
- **Where does the mathematical comparison break down?** An investigator may revise a definition after finding a counterexample. Which earlier consequences and classifications survive? The retained quotes in the [Lakatos Part I ingest](../../sources/lakatos-proofs-and-refutations-i.ingest.md) do not cover the revision of a definition.
- **Does codification remove the depth limit?** Where a usage condition can be [codified](../definitions/codification.md), a program can apply it and return a verdict. How much context and work does the caller still need to decide whether to trust the verdict here?
- **What selects a fruitful concept?** A later evaluation can tell us whether agents made a good choice. What can guide the choice before the later uses are known?
- **Will stronger models make the question moot?** A later model may already use concepts that today need stating. Will the community still form distinctions that the new model needs help applying? [Will stronger models dissolve off-weights improvements?](./will-stronger-models-dissolve-off-weights-improvements.md) holds the general version.

---

Relevant Notes:

- [Representational form](../definitions/representational-form.md) — defined-in: how a consumer interprets a stated condition or executes a rule
- [One case for continued weight updates rests on the recurring cost of using retained experience](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — extends: prices recognition and application of an existing concept across forms and leaves formation open
- [Minimum viable vocabulary is the naming set that most reduces extraction cost for a bounded observer](../minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md) — grounds: states why a small set of names can lower what a bounded reader must compute, the saving the failure condition weighs against context cost
- [Does LLM guidance speed up the search for new concepts?](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) — contrasts: asks how fast candidate concepts are found, where this question asks whether a stated concept can be used and kept at all
- [A fixed-model house must retain missing procedures for theory use](../a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md) — grounds: a stated concept is usable only if the model already has, or is given, the procedures to apply it
- [A compact cue can activate a methodology already in model weights](../a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — contrasts: the case where a name works because the concept is native, a competing explanation for successful use
