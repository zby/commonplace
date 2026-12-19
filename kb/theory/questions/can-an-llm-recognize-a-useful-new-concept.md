---
type: types/note.md
description: "When several ideas have already worked, can a language model foresee which will change later decisions, rather than invent a plausible application for each?"
tags: [learning-theory, discovery, evaluation, llm-reliability]
---

# Can an LLM recognize a useful new concept?

Give a language model a new concept and ask what it might be good for. A convincing answer leaves a question open: **would the model make an equally good case for an idea that leads nowhere?**

Suppose several concepts have already helped solve the problems that prompted them. Which will suggest a measurement nobody thought to take, reveal a mechanism behind another problem or make a new kind of intervention possible? Can the model recognize that potential before the further use is known?

## Two ideas with the same score

Suppose a team finds two ways to identify duplicate payments in its records:

- Look for a second charge after the checkout page reports a timeout.
- Look for a second payment attempt after the first charge went through but before the buyer received confirmation.

In these records both rules identify exactly the same duplicate payments. A [checker for the stated objective](../generate-and-verify-reaches-any-finite-configuration.md#mathematical-discovery-with-a-known-checker) gives them the same score.

The second rule draws attention to an interval: **an action has taken effect, but the person who requested it doesn't know that yet**. What else can go wrong during that interval?

A ticket buyer might reserve a second seat because confirmation of the first reservation never arrived. Instead of asking only how to deliver confirmations faster, the team might ask how a buyer can retrieve an existing reservation before making another.

If we tell the model about the ticket service, we can ask it to apply the idea there. But could it [anticipate which of two equally successful ideas will transfer](../selecting-theories-by-explanatory-reach-should-beat-source-fit.md) before seeing the next case? Could it go further and identify a class of services at risk without being told where to look?

## Useful to whom?

The first rule might be more valuable to a team that already handles lost confirmations across its services but needs a way to locate one faulty checkout page. [What an idea adds to existing knowledge](../choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md) is not the same as how widely it applies.

A suggested application may be [worth investigating](../candidacy-evidence-licenses-escalation-not-acceptance.md) long before there is reason to rely on it. But suppose the team has time to investigate only one of several promising ideas. Can the model identify which would change the team's next decision most, given what it already knows?

## What would distinguish foresight from a good story?

The payment example illustrates the question. It would make a poor demonstration of foresight: the model might already know both uses. Even a concept published after training might have an earlier equivalent.

There is a separate difficulty with hindsight. A [benchmark built around a known discovery](../known-target-discovery-benchmarks-show-reachability-not-discovery.md) can show that the system could reconstruct it. That leaves open whether the model would have picked it out as worth pursuing before its value was known.

The revealing cases are those where the model favors one idea over another **before** anyone knows how either will work out. Do the differences it anticipates actually matter in later work? If only its favorites get tried, how would we discover the valuable ideas it passed over?

This question starts with the ideas in hand and grants their original success. [How to find them](./does-llm-guidance-speed-up-the-search-for-new-concepts.md) and [how to judge the evidence for the original claims](./can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md) are separate problems.
