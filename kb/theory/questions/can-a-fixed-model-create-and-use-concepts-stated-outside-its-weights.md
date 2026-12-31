---
type: types/note.md
description: "Can agents build expertise with written concepts and use it to create further ones? Tests separate classifying a case, reusing a judgment, and finding a way to keep the work affordable."
brief: can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.brief.md
traits: [has-external-sources]
tags: [learning-theory, continual-learning, discovery, context-engineering]
---

# Can a fixed model create and use concepts stated outside its weights?

## Stakes

**Can agents with fixed model weights develop expertise in a concept they first encounter in writing, then use that expertise to create another concept?**

Suppose a project requires two independent reviews before publication. An agent reads the project’s definition of independence and checks whether two reviews qualify. So far, someone else has supplied the distinction. Could it go on to discover a useful distinction the project missed?

The [research program](../../articles/research-program.md) asks how far a community could take this process. We conjecture that agents using today’s fixed models, a shared wiki and executable procedures could tackle more complex investigations than a typical practitioner working alone with the same time, starting materials and programming tools. By complexity we mean how many layers of concepts the work builds on and how many concepts it requires at once.

We can test **use** and **creation** separately before comparing the team with a person. Even if the team pulls ahead, both might eventually reach a step neither can manage.

In a discussion of concepts formed during training, AI researcher Richard Sutton says "All that is the weight learning. And you want to be able to continue doing that." ([Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md), verbatim) His case for continued weight updates leaves open how far a community can get by improving its written explanations, instructions and programs.

In an interview about continual learning, robotics researcher Sergey Levine points to a different challenge: "You might learn something that allows you to see something from the past in a new way." ([Levine](../../sources/sergey-levine-general-purpose-robotics-2027.ingest.md), verbatim) He expects weight updates to connect new experience with earlier knowledge. That raises a question for us: could agents using a fixed model discover which earlier judgments a newly written distinction gives them reason to reconsider?

## What counts as a concept here

We use “concept” in the ordinary sense of a representation that stands for a kind and helps us sort cases and draw inferences.

A written definition already counts as a concept. We call a concept **stated** when the distinction is explicit in words or code. We call it **native** to a model when the model can apply the distinction without being given the statement or the answer. A familiar distinction can be both.

The same publication rule could appear in two [representational forms](../definitions/representational-form.md). An agent might interpret a sentence about independence. A program might check whether two reviews came from different model families. In either case a reviewer can point to the wording or code and edit it. We call the natural-language rule and the formal-symbolic check [localized forms](../definitions/representational-form.md#applying-the-labels).

## Comparison with mathematical definitions

To see why it might matter what the team writes down, consider a chain of explicit definitions. Each introduces a name by a
condition in terms already available. If we can substitute the conditions
until only familiar terms remain, every claim using a new name has a
translation into the old vocabulary. Even then, writing out the translation
can be expensive. A condition that uses its predecessor twice can double
the text to be expanded at each level.

Mathematicians often avoid that expense. Once we know that two functions are continuous and that their composition is defined, we can conclude that the composition is continuous. We needn’t reopen the definition of continuity or reconstruct the proof of the theorem. Establishing continuity for an unfamiliar function may still take work.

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
on the result. Could an agent rely on a previous reviewer’s judgment that two reviews were independent just as readily? What would it have to check first?

## Can agents use one concept to create another?

Even for concepts we can define in familiar terms, the two conjectures can come apart.

- **Use.** Given a stated concept it lacks natively, a fixed model can [apply the definition across tasks](../llm-agents-may-put-a-definition-to-work-much-like-code.md). We expect it to classify cases and draw inferences about as accurately as with a native concept on tasks matched for the pattern of inferences and number of interacting conditions.
- **Creation.** Agents can propose a distinction, test alternatives and
  select one that helps later investigators. If people have to supply or
  choose every fruitful distinction, competent use alone leaves the
  community dependent on them.

What connects the two is the work investigators do after someone supplies a definition. [Agents can keep learning how to use it](../learning-to-use-a-concept-can-continue-after-its-definition-is-settled.md). One might find a quick way to establish that a case qualifies. Another might discover what follows once it does. Can a successor use either result to define a further concept, then pass that on in turn?

### What would stop the sequence?

First, can we state the distinction well enough? For example, a reviewer may recognize a misleading analogy in practice yet give a rule that rejects good analogies too. If fresh readers still misclassify cases after repeated clarification, the problem may lie in what the rule says, even when it fits easily in one call.

Even an adequate statement incurs [recurring costs](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). The system must notice when the concept matters, supply enough of its meaning and guard against a familiar reading taking over. A program can do some of this work outside the call. Count the cost of preparing it, running it and checking that it still applies.

Two features of a task affect what the team has to do with its definitions.

- **Depth** is the length of the longest chain of definitions back to the model’s native vocabulary, assuming no cycles. [Following references takes work](../model-resolved-indirection-adds-interpretation-work-to-llm-execution.md). If a successor must repeatedly unfold the definitions beneath each new one, the cost can exhaust the budget even with reuse, separate calls and executable checks.
- **Width** is the number of stated concepts a step must apply together. Even with trustworthy intermediate results, every affordable solution might leave a step that requires more concepts than one call can reliably handle.

A failed attempt tells us where one method broke down. To show that the task itself is out of reach, we would have to rule out better ways of dividing the work within the same budget.

[Performance can deteriorate before the token limit](../soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md)
even where a different arrangement of calls succeeds. A limit on a single
call matters to the whole system when the work left in its
[most demanding call](../feasibility-is-the-heaviest-forks-net-load.md)
cannot be reduced enough within budget.

## Evidence so far

- **Use in ordinary work.** Commonplace’s agent instructions link to definitions such as [codification](../definitions/codification.md), turning an interpreted decision into rules a program enforces. We see agents use the term, but we have not removed the definition to see if they need it. We also don’t know how many layers of definitions they actually use.
- **Competing meanings.** The [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md) records decisions about how to distinguish meanings that share a name. [Dropping a qualifier](../vocabulary-collisions-prevented-at-write-time-not-read-time.md) can invite the familiar reading. The ledger shows the effort spent keeping meanings apart, not how often agents choose the wrong one.
- **Who selected the proposal?** In [one Commonplace revision](../evidence/commonplace-revision-used-theory-guided-computational-search.md) a model proposed changes and the operator chose among them. [Choosing what to keep](./what-gaps-remain-in-our-learning-loop.md) is part of the task we want agents to perform themselves.

These observations leave both conjectures open. In particular, [could an agent recognize a useful proposal](./can-an-llm-recognize-a-useful-new-concept.md) if its advantage appears only on later cases?

## Tests

For the model comparisons, use fresh instances of one fixed model. Keep
the cases, tools and budget the same except for the intervention under
test. Score new cases, including near misses. Record accuracy, the largest
context used by any call, total work and human help separately. Include
the cost of preparing, finding, checking and revising what later calls use.

### Does the stated condition govern the answer?

Return to the publication rule. Two separate sessions of the same model approved the current draft. One project accepts separate sessions as independent. Another requires different model families. The same reviews qualify under the first policy but not the second.

- **Withhold the definition.** Without the policy, the agent should ask which standard applies. Compare the full definition with its name alone, examples alone and neither. A drop in accuracy when the condition is removed tells us what it [contributed on this path](../linked-note-durable-payload-is-what-consumption-path-cannot-supply.md).
- **Change the definition.** Switching from the first policy to the second should reverse the verdict on the two sessions of the same model. Two approvals from separate sessions of different model families should still qualify.
- **Change the name.** Keep the condition fixed. Does a coined term make the agent less likely to substitute a familiar meaning of *independent*?

### How much of a definition chain must travel together?

Now build longer chains around the publication decision. The distinction between a definition, a judgment and a consequence gives us three tests of **depth**.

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

For the third job, compare three ways of supplying definitions: give the full list, expand each term where it occurs, or let agents look up definitions as needed. Vary depth separately from input length where possible.

The crucial test for prose is whether successors can trust earlier judgments without repeating the work. Track how often they reopen earlier cases and how often an error survives into the final answer. A shorter prompt buys little if accuracy falls or repeated checking exhausts the budget.

**Width.** Hold the number of definitions fixed and vary how many must
interact in the proposed solution. Compare with tasks of the same shape
using familiar concepts. Then allow agents to reorganize the work, including
the step that combines partial answers. A decline in the first comparison
can coexist with success in the second.

### Can the agent find earlier judgments worth revisiting?

In the publication example we told the agent which decision to make. The question prompted by Levine’s remark is harder: can the agent find the decisions a new distinction affects?

Give an agent an archive of reviews of an assistant’s replies to a choir director. Include the original messages and the times the choir left for rehearsal. Now supply one distinction: [a warning can arrive before rehearsal but too late to bring a missing stool](../recombining-familiar-concepts-can-yield-a-new-distinction.md#what-could-keep-a-distinction-out-of-reach). Which reviews assumed the director could act on a warning merely because it was sent? Which established only that it was sent?

Identify the affected judgments and the ones that should stand before the trial. Compare runs with and without the distinction. Score which reviews the agent selects separately from how well it explains and corrects each overstatement. In a separate run, name the affected reviews. Success only when given that list would point to a difficulty finding relevant cases. Neither result tests whether the agent could invent the distinction.

### Can the system create a useful distinction?

This time supply a disputed case but leave the distinction for the agents to discover. Let them propose competing definitions
and choose one on an initial set of cases. Draw one rejected proposal at
random before revealing the later cases. Give fresh agents the chosen
definition, the sampled alternative or neither. Compare their ability to
predict a consequence or design a repair on the later cases. Have independent
judges score the results. Record who supplied each distinction and who
selected it. If the rejected proposal consistently helps more than both
the chosen one and the baseline, the agents generated a useful distinction
and missed its value.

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

Use reference solutions of increasing depth or width to select tasks. Let each side find a better approach. Score success on fresh cases. For each further distinction, trace which earlier results the solution used and how many it combined in one step. A shortcut can solve a hard task without demonstrating a longer chain of concepts.

Repeat across practitioners and independent runs. If the agents reach no higher than the typical individual at the required accuracy, the comparison goes against the conjecture for that task family. To investigate a lead, repeat with fresh teams given the same time and tools but without the accumulated methods. A lead that survives intact would need another explanation, such as a division of labor that lets the agents try more alternatives.

## Scope

We infer native competence from behavior. An agent might reconstruct a distinction from the task or recognize a familiar idea under a new name. Withholding or changing a definition can reveal reliance on a particular statement. Neither test establishes what the weights contain. [The Bitter Lesson selects production methods, not representational forms](../the-bitter-lesson-selects-production-methods-not-representational.md#open-questions) keeps the related question of when two formulations express the same concept.

Even the archive test directs attention to a new distinction. To test [whether the team notices when it matters](../knowledge-storage-does-not-imply-contextual-activation.md), give a successor an ordinary task without naming the concept. Record whether the team’s procedures bring it into use and whether that changes a decision.

## Unsettled

Which benefits of changing a model’s internal representations could a team reproduce by [reorganizing its written knowledge](../the-bitter-lesson-may-favor-automating-knowledge-organization.md), and at what cost? In particular, would a team that can revisit earlier judgments on request also recognize the need to do so in ordinary work?

- **How many concepts can one call apply together?** Can agents find a better [division of the work](./when-do-we-need-decomposability.md) when a step becomes too wide?
- **Where does the mathematical comparison break down?** An investigator may revise a definition after finding a counterexample. Which earlier consequences and classifications survive? The retained quotes in the [Lakatos Part I ingest](../../sources/lakatos-proofs-and-refutations-i.ingest.md) do not cover the revision of a definition.
- **Does codification remove the depth limit?** Where a usage condition can be [codified](../definitions/codification.md), a program can apply it and return a verdict. How much context and work does the caller still need to decide whether to trust the verdict here?
- **What selects a fruitful concept?** A later evaluation can tell us whether agents made a good choice. What can guide the choice before the later uses are known?
- **Will stronger models make the question moot?** A later model may already use concepts that today need stating. Will the community still form distinctions that the new model needs help applying? [Will stronger models dissolve off-weights improvements?](./will-stronger-models-dissolve-off-weights-improvements.md) holds the general version.

---

Relevant Notes:

- [One case for continued weight updates rests on the recurring cost of using retained experience](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — extends: prices recognition and application of an existing concept across forms and leaves formation open
- [Minimum viable vocabulary is the naming set that most reduces extraction cost for a bounded observer](../minimum-viable-vocabulary-is-the-naming-set-that-most-reduces.md) — grounds: states why a small set of names can lower what a bounded reader must compute, the saving the failure condition weighs against context cost
- [Does LLM guidance speed up the search for new concepts?](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) — contrasts: asks how fast candidate concepts are found, where this question asks whether a stated concept can be used and kept at all
- [A fixed-model house must retain missing procedures for theory use](../a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md) — grounds: a stated concept is usable only if the model already has, or is given, the procedures to apply it
- [A compact cue can activate a methodology already in model weights](../a-compact-cue-can-activate-a-methodology-already-in-model-weights.md) — contrasts: the case where a name works because the concept is native, a competing explanation for successful use
