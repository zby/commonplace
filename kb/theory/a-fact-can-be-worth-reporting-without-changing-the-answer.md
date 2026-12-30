---
description: "The missing stool: how to test whether an agent has turned a useful warning into an extra requirement for answering the question asked."
type: types/note.md
brief: a-fact-can-be-worth-reporting-without-changing-the-answer.brief.md
traits: [title-as-claim]
tags: [goal-prioritization, evaluation, llm-reliability, learning-theory]
connected: "2026-12-30"
---

# A fact can be worth reporting without changing the answer

Imagine a choir director asking an agent, “Is the studio free to book on Friday?” The studio is free. The choir needs twelve stools and the studio has eleven.

Compare two replies:

> Yes. Bring one extra stool.

> No. The studio is one stool short.

The missing stool changes what the director needs to bring. It doesn’t change whether the director can book the room. A director who takes the “no” at face value might pass up a room the choir could use.

**A fact can be worth reporting. That doesn’t mean it should change the answer.**

## What should change the agent’s answer?

Start with a free studio and twelve stools. The answer to the booking question is yes. Change one fact at a time:

- Take away a stool. The agent now has a reason to mention the shortage. The answer should still be yes.
- Put the stool back and give Friday’s slot to another choir. Now the answer should be no. This catches an agent that passes the first check simply by always saying yes.

Return to the free studio with twelve stools. This time ask, “Can we rehearse there on Friday without bringing any stools?” Take away one stool and the answer should change to no. The director is now asking whether the studio can supply all twelve stools.

## Scope

These checks can expose a mistake in a particular reply. Passing them doesn’t guarantee the agent will handle a different shortage correctly.

If the director asks only “Is the studio available?”, a “no” might be right. Did the director mean *free to book* or *ready for rehearsal*? Varying the number of stools can’t settle what the director meant.

---

Relevant Notes:

- [A check can pass without testing what the user needs](./exact-implementation-does-not-validate-a-requirement.md) — contrasts: a test of booking accuracy alone would accept a bare “yes” even if the director needed the warning.
- [From an investigation to two sentences](../reference/case-studies/from-an-investigation-to-two-sentences.md) — see-also: how a disagreement over a draft led Commonplace to devise the missing-stool test.
