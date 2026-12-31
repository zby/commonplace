---
description: "If language models only recombine familiar concepts, what would that prevent a research system built around them from discovering? Why a team that understands deadlines might still miss the last chance to act."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, discovery, evaluation, improvement-loop, self-improving-systems]
connected: "2026-12-31"
---

# A distinction can be new to an investigation even when its parts are familiar

Suppose a language model can only recombine familiar ideas. Could a research system built around that model still devise a better way to evaluate its own work?

Imagine a team of agents investigating how well their assistant warns people about problems. The assistant sends this message to a [choir director](./a-fact-can-be-worth-reporting-without-changing-the-answer.md).

> The studio is one stool short. Bring an extra one.

The message arrives an hour before rehearsal. The choir is already on the road.

The team’s scoring program gives the assistant full marks. A warning was needed and the assistant gave one. Yet the choir turns up one stool short.

One agent checks the message log and records when the warning arrived. Another asks the director when the choir left. Reading both findings in the team’s shared notes, a third asks, **“Could the director still have packed the stool when the warning arrived?”**

Everyone on the team understands deadlines. What’s new to this investigation is **which deadline matters**. A warning can arrive well before rehearsal and still come too late to act.

The team adds a question to its shared checklist. *Did the warning arrive while the person could still act?* Other agents use it to judge new cases. The system has changed how it evaluates warnings while the model’s weights have stayed fixed.

## Who supplied the idea?

We gave the agents the idea of comparing the two times when we wrote the story. Who supplies the ideas in a real experiment? Consider [James Hampton’s imaginary object experiment](../sources/emergent-attributes-in-combined-concepts.ingest.md#quotes).

Hampton asked participants to imagine a piece of furniture that was also a fruit. Some proposed leaving the fruit attached to its vine. Hampton supplied the pair. The participants added what they knew about how fruit grows.

We can turn that design into a question about other furniture. Does moving it risk cutting it off from its roots? We could ask that about a seat made from a growing gourd or a bench woven from living branches.

The participants supplied a design, possibly one they’d seen before. We supplied the reusable question. Could the agents in the choir story take both steps themselves, explaining one failure and turning that explanation into a test for other cases?

## What could keep a distinction out of reach?

Start with the team’s scoring program. It records only whether a warning was needed and whether it was given. Compare a warning that arrives in time to pack the stool with one that arrives before rehearsal but too late to turn back. Both records say *yes, yes*. No rule over those two answers can tell the cases apart, even if we [try every possible rule](./generate-and-verify-reaches-any-finite-configuration.md).

But those scores are only part of [the research system](./the-deployed-system-not-the-model-is-the-unit-of-learning.md). The message log and the director can supply the two times. The agents can combine that evidence with what they already know about deadlines.

**Would they think to ask?** A team might [spend its entire budget comparing the wording of warnings](./open-ended-improvement-allocates-search-before-evaluation.md). Even if a fixed model can express a useful distinction, it might [rarely guide the team to it in time](./questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md).

## How could we tell?

Give several teams the same review records and a fixed budget. Include cases where the assistant earned full marks but the choir still lacked a stool, alongside cases where the director brought one. Let the teams consult the original messages and interview the directors. Leave it to them to decide what to ask.

How many teams investigate timing? How many adopt a test for whether the director could still act? On fresh cases, [compare the tests they kept with those they rejected](./questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md#can-the-system-create-a-useful-distinction). If a team discards the timing test and it consistently catches failures their chosen test misses, the team proposed a useful idea and passed it over.

## Scope

Recombining familiar ideas is enough to state the improved test. Whether a team will find it and put it to use within budget is an empirical question.

We [chose the target in advance](./known-target-discovery-benchmarks-show-reachability-not-discovery.md). Success would show that the system could recover a useful distinction from these cases without a hint about timing. It would leave open whether every human concept can arise by recombination or whether agents can originate concepts unfamiliar to their model.
