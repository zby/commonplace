---
description: "When more agent runs succeed, did fewer handoffs go wrong, or did agents get better at noticing and repairing bad inputs?"
type: types/note.md
tags: [evaluation, llm-reliability]
---

# How can we tell error prevention from error recovery?

## Stakes

Suppose a KB workflow now delivers more claims with correct citations. Does the first agent choose better passages, or does the reviewer catch and replace more bad citations? The difference matters if we want to reuse the reviewer with a less reliable upstream agent.

## Current answer

One possibility is to compare how both versions of the reviewer handle the same mistake. The [Levine interview ingest](../../sources/sergey-levine-general-purpose-robotics-2027.ingest.md#recommended-next-action) suggests a case: give the reviewer the same claim and source in separate runs, once with a link to the supporting passage and once with a working link to an unrelated passage.

[Checking that the link opens leaves the reader’s question unanswered](../exact-implementation-does-not-validate-a-requirement.md): does the passage support the claim? Did the reviewer notice the mismatch, find the right passage and leave the reader a usable citation? A reviewer might also find the right passage by ignoring every supplied link. What evidence would distinguish that strategy from [a workaround triggered by a detected problem](../a-goal-holding-interpreter-fails-soft-workarounds-tax-a-bounded-budget.md)?

## Unsettled

- Which mistakes introduced for a test resemble the ones agents actually pass downstream, including the clues available to detect them?
- If a change prevents the easiest mistakes, how should we compare recovery on the harder cases that remain?
- When does a successful repair cost enough time or context to jeopardize the rest of the task?
