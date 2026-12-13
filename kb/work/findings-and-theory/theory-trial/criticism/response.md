# Can I reuse a quotation check without unblinding the judge?

I would inspect **the display service's shuffle rule**, not the record of which answer needs checking. Reusing a check turns a harmless record of the display order into a way to identify the new answer. Even hiding that record doesn't always fix it.

## What the judge can work out

A constructed case. I compare answers from an incumbent system and a proposed replacement. Only the incumbent's answer has a current quotation check. A check costs four credits and certifies the text without changing it. I want to spend less than eight credits including investigation, present the same two certified texts, and keep the comparison blind.

The judge knows the procedure. Holding the displayed texts fixed, swapping which system wrote them must not change the joint distribution of everything else the judge sees before voting.

An archivist assigns the answers to slots 1 and 2 by a secret fair coin toss. A display service independently tosses a fair coin to put the slots in left-to-right order `12` or `21`. The judge sees a mandatory receipt naming each slot checked and, for reproducibility, a record of the display order. There are no other clues linking slots to texts. Today the checker always checks 1 then 2. Even together, the records tell the judge nothing about which side is the replacement.

The [draft's question about a plan that works either way](../assisted/reading-copy.md) saved me asking for the archivist's assignment. I can already tell the checker to check only uncertified texts. That saves one check and certifies both answers whichever slot needs it.

Then I worked out what the judge would see:

| Replacement on screen | Equally likely pairs of (slot checked, display order) |
|---|---|
| Left | `(1, 12)` or `(2, 21)` |
| Right | `(1, 21)` or `(2, 12)` |

**Either record alone looks like a fair coin. Together they identify the replacement every time.** No clever choice of which slot to check can help. To save one check and certify both texts, I must check exactly the replacement.

I would release the display order only after the vote is irrevocable. Now the judge sees `checked 1` half the time whichever side is new.

## Why I'd open the shuffle rule

Now let the display service use order `12` nine times in ten. The archivist still assigns slots fairly. Even with the order hidden, the judge sees `checked 1` **nine times in ten** when the replacement is on the left and **once in ten** when it's on the right. Exactly the same possibilities remain open after either receipt as with a fair shuffle. I would reject reuse.

Suppose the service offers both modes. All that's unknown is which is which. I can select a mode and defer the order record, but cannot change slots, suppress check receipts or reroll the actual display. A one-credit read of the enforced setting identifies the fair mode. I can keep the comparison blind for five credits instead of eight.

Even free, independent trial displays can't guarantee that saving. Every finite history of orders is possible under either setting. Nor can I mix the modes. With the replacement in slot 1, its chance of appearing on the left is at least half. With it in slot 2, at most half. These chances must match because the judge sees the slot checked. They match only if I always choose the fair mode, even if I can choose differently by slot. If I could impose my own fair shuffle, I'd skip the read.

## Which possibilities may I discard?

I'd keep the question about one common plan, but qualify the step from a repair for each answer to a successful procedure. Delivery and cost can be checked one run at a time. **Blindness cannot.** If I split on which slot needs checking, certify each branch and discard the other, I lose the very comparison I need.

I can split on the installed rule, provided I compare the judge's complete view under both possible authorships **within each rule**, including how often each record appears. In the draft's queue case I'd check that only the batch reaches reviewers. Here the texts never changed, yet a record from a service I hadn't touched became informative.

F · 2026-12-13, 16:23–16:35 UTC · about 12 minutes · no session change.
