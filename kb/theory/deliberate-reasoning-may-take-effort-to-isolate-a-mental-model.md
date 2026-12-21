---
description: "Why familiar operations can still demand concentration, and how to test whether an expected answer interferes with an agent’s independent check."
type: types/note.md
traits: [title-as-claim]
tags: [context-engineering, evaluation]
---

# Deliberate reasoning may take effort to isolate a mental model

The starting observation is introspective: during deliberate thought (often called System 2 thinking), much of the effort feels like keeping things separate. The hypothesis is that when the operations are familiar, a substantial part of concentration goes into controlling what can influence each step of a mental model.

Imagine adding a column of payments beside a column of refunds. The hard part may be keeping a refund out of the running total even as you read across the row. Yet you want the meaning of *payment* to remain active: if every payment is positive, a fall in the total signals an error. Isolation here is selective. The neighboring amount must stay out while the relationship between successive totals must remain available.

Even the same information can change roles. Yesterday’s total might bias today’s calculation toward a familiar figure. Once today’s total is fixed, a large difference between the two may be worth investigating. The challenge is to keep an expectation from shaping the result it will later help check. Repeating the calculation under the same expectation can reproduce the same bias.

## What does attention isolate?

Perhaps attention and isolation describe the same effort from two sides. Attention selects what to focus on. Isolation describes what must lose influence for that focus to hold. On this account, the effort of sustaining attention would include the effort of maintaining isolation. Counting them as separate costs could count the same effort twice.

The “one thing” in focus can be a whole problem. While adding payments, you shift attention from the next amount to a carry to the new total. What stays fixed across those shifts is which amounts belong in the sum and how each addition should change it. Concentration may consist in keeping those boundaries intact while moving attention within them.

The experience of focusing leaves the mechanism open. Making the next payment more prominent might suffice even if nothing actively suppresses the refund. And keeping track of the carry might still take effort with no competing amount in sight.

## What would count against it?

One prediction concerns people adding a marked column. Keep the additions, layout, time allowance and access to scratch paper fixed. Randomly vary whether the adjacent column contains plausible payment amounts or equally long strings of unrelated characters. At comparable accuracy, people should report greater effort with the competing amounts. Repeatedly finding equal or lower effort without an accuracy loss would count against this account. A difference alone would not tell us how much effort isolation consumes or distinguish it from the extra work of visually locating the right column.

## A separate test for KB review

Suppose a KB note says a policy applies to all records. Can a reviewer reconstruct the policy’s scope from the source without importing *all* from the note? One model call could receive the source and the scope question, including any definitions and exceptions, but not the note’s answer. A later call could compare the recorded reconstruction with the note and inspect the passages the author relied on.

The design question is whether delaying exposure helps more than asking the first call to disregard the proposed answer. Across matched cases with deliberately overbroad answers, compare how often each approach reproduces the overstatement. Include accurate answers to check whether withholding the answer merely increases disagreement. Neither outcome would establish how humans concentrate.

## Scope

The motivating observation does not establish that humans isolate mental models better than LLMs. Both can use external aids. The proposed difference concerns which influences each can exclude with the same aids available. Isolation cannot correct a mistaken premise shared by the calculation and its check.

## Open Questions

**TODO:** Revisit whether to split the KB review test into a separate note once the human hypothesis is sharper. The two are still conjectural, and a result about withholding information from an agent would not explain how a person directs attention.

---

Relevant Notes:

- [Context contamination operates below an agent’s compliance reasoning](./context-contamination-operates-below-an-agents-compliance-reasoning.md) — contrasts: withholding an input and asking an agent to ignore it impose different conditions on the check.
- [Reasoning production is not reasoning evaluation](./reasoning-production-is-not-reasoning-evaluation.md) — grounds: reconstructing the right answer still leaves the author’s argument to be checked.
