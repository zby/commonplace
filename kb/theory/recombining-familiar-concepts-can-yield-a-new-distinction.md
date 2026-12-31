---
description: "If language models only recombine familiar concepts, what would that prevent agents from discovering? Why a team that understands deadlines might still miss the last chance to act."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, discovery, evaluation, improvement-loop, self-improving-systems]
connected: "2026-12-31"
---

# A team can discover a distinction it could already express

Suppose a language model can only recombine familiar concepts. Could agents using it still invent a better way to evaluate their work?

A distinction can be new to an investigation even when everyone on the team knows the ideas that go into it. **The hard part may be thinking to draw the distinction in the first place.** If the agents can put it to use once a person suggests it, we still have to ask how often they would find it on their own.

## What did the participants contribute?

In [James Hampton’s imaginary object experiment](../sources/emergent-attributes-in-combined-concepts.ingest.md#quotes), participants were asked to imagine a piece of furniture that was also a fruit. Some proposed leaving the fruit attached to its vine.

The experimenter supplied the pair. The participants brought in what they knew about how fruit grows. By *recombination* we mean putting familiar ideas together this way, including ideas drawn from background knowledge.

We can turn their design into a question about other furniture. Does the furniture depend on a continuing connection to a living plant? Compare two seats made from giant gourds. One was picked yesterday. The other is still growing. Before moving the second seat, you’d want to know whether you’d have to cut the vine. The same question about dependence arises for a bench woven from living branches.

Hampton’s example shows people contributing a design beyond what the prompt specified. Whether they had seen it before, or would themselves have applied the distinction to the bench, remains open.

## What could keep a distinction out of reach?

Imagine a team reviewing replies to a [choir director who needs to bring an extra stool](./a-fact-can-be-worth-reporting-without-changing-the-answer.md). The team records two facts. Was a warning needed? Was it given?

Now compare two warnings. One reached the director at home. The other arrived after the choir left for the studio, too late to bring the stool. Both records say *yes, yes*. No rule over those two answers can tell the cases apart, even if we [try every possible rule](./generate-and-verify-reaches-any-finite-configuration.md).

The limit holds for the records. Does it hold for [the agent doing the investigation](./the-deployed-system-not-the-model-is-the-unit-of-learning.md)? An agent whose model weights stay fixed might still inspect messages or ask the director when the choir left.

**Suppose the agent could get that information. Would it think to ask?** A team investigating failed rehearsals might [spend its entire budget comparing the wording of warnings](./open-ended-improvement-allocates-search-before-evaluation.md). Everyone on the team understands deadlines. The discovery is which deadline matters. A warning can arrive well before rehearsal and still come after the last chance to act.

That gives a skeptic a stronger objection. A fixed model might steer inquiry toward familiar explanations so consistently that agents [rarely find a better distinction in time](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md).

Give several teams the same failed cases and a fixed budget. How many investigate timing without a hint? Of those, how many keep a test for whether the warning arrived while someone could still act? On fresh cases, [compare the tests they kept with those they rejected](./questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md#can-the-system-create-a-useful-distinction). That separates missing the idea from missing its value.

## Scope

The teams get no hint about timing, but [we chose the target in advance](./known-target-discovery-benchmarks-show-reachability-not-discovery.md). That test leaves open whether agents can originate concepts unfamiliar to the model. Even if every human concept arose by recombination, people and agents might start with different concepts, combine them in different ways or have access to different evidence.
