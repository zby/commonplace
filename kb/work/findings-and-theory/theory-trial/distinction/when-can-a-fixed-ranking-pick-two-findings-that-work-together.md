# When can a fixed ranking pick two findings that work together?

A finding can settle nothing on its own. A reader with the rest of the archive can do without it too. Yet it can be exactly the finding to send.

The distinction is between **being needed to reach a conclusion at all** and **being needed for one particular way of reaching it**. Several ways may survive in the archive. A reader with room for two reports needs one complete argument, not the strongest part of each.

## Two reports for an appeal

Suppose two releases of a knowledge base missed their publication deadlines. Everyone agrees that in both cases a required source arrived after the deadline. A maintainer says the agents could have followed all the instructions in force each time. To challenge that claim, an auditor needs to document one case in which compliance was impossible. The maintainer will inspect at most two original records and will not accept a summary.

In this constructed example each record establishes a binding instruction for the affected page in just one release. Neither instruction takes priority. There are no exceptions.

| Release | Publication procedure | Source policy |
|---|---|---|
| 1 | P1: Publish the page by the deadline. | W1: Withhold the page until the source arrives. |
| 2 | P2: Publish the page by the deadline. | W2: Withhold the page until the source arrives. |

P1 with W1 establishes a conflict. So does P2 with W2. P1 with W2 does not: those records never governed the same decision. Unlike a case of [unsettled scope or precedence](../../../../theory/clear-instructions-can-compose-into-an-unsettled-contract.md), this case needs no further interpretation. It needs records that belong together.

Imagine judging each record by two questions. Does it prove a conflict on its own? No. Would removing it from the full archive leave the auditor unable to prove a conflict? No, the other release would still do. A filter requiring at least one yes would discard all four.

The individual removal judgments are correct. They cannot all be acted on together. Remove P1 and *then ask again*: P2 has become indispensable.

Now suppose some records have not arrived. With **P1, P2, W1** available, the auditor must choose P1 over P2. With **P1, P2, W2**, the auditor must choose P2 over P1. The reader, question, budget and two publication records have not changed. No fixed priority between those two records can make both choices. Even reserving one slot for each kind of instruction fails if each slot is filled independently.

The auditor can instead find a release present in both columns and take its two records. A system can recognize each instruction perfectly yet [exclude the right choice by how it divides the work](../../../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md).

## The boundary for ranking

It would be too strong to conclude that whenever evidence works in pairs, a selector must compare combinations afresh. Suppose instead the auditor needs two distinct documented failures, at least one from the current release. If every report documents a different failure, putting all current reports first works whenever the available reports can meet that request. No report suffices alone.

Here is the exact difference. Fix a reader, a question and a finite collection of reports. Any subset may arrive. The selector sends the two highest-ranked available reports, using a fixed order with fixed tie-breaking. A pair either suffices or does not, independent of order and of reports not sent. Call two reports **partners** if together they suffice.

**A fixed order can guarantee a sufficient pair whenever one is available if and only if the partner lists nest.** Compare any two reports X and Y. Consider only partners other than X and Y themselves. Either X must work with every partner of Y, or Y must work with every partner of X. The direction can differ between comparisons.

In the example of two documented failures, a current report can always replace an older one beside a third report. In the appeal, P1 cannot replace P2 beside W2, and P2 cannot replace P1 beside W1. Every record has exactly one partner. What matters is *which* one.

**Why nesting suffices.** Rank by number of partners in the full collection, greatest first. When comparing two reports, excluding each other subtracts one from both counts or neither. So with nesting, the higher report can replace the lower beside any third report that worked with the lower. Start with any sufficient pair. Replace a member outside the top two available reports with a missing member of the top two. Each replacement preserves success. At most two replacements give the top pair.

**Why nesting is necessary.** If the lists cross, there are four reports: X works with A but not B, and Y works with B but not A. Take whichever ranks last. Suppose it is X. Offer X, A and Y. The selector sends A and Y, which fail, although X and A would work. The same construction defeats any last report: offer it, its partner in the two working pairs, and the report known to fail with that partner. It does not matter whether X works with Y or A with B.

## What a history of choices can show

Some reports may always arrive together. A crossing then need not force a mistake. For actual handoffs, ask **which priorities did success require, rather than merely permit?**

Suppose the selector must fill a packet of a given size from the available reports. If only one packet would work, a successful fixed ranking must put every report in it above every report left out. The two three-record appeals force P1 above P2 and P2 above P1. That cycle rules out a fixed order even if no other combination ever arrives.

Conversely, for finitely many such handoffs with unique successful packets, no cycle means some fixed order works. Put first a report that nothing else must outrank, remove it and repeat. If there were no such report, following required predecessors would eventually revisit one. This test works for larger packets too.

Where several packets would work, a cycle inferred from the packets actually sent rules out reproducing the curator's choices, not necessarily meeting the goal. To rule out success, every way of choosing one acceptable packet per handoff must force a cycle. None of this predicts how often a fixed ranking will miss.

## Which repair?

The auditor sent P1 with W2. What should change?

- If those were the only records retrieved, no ranking could help. Search for W1 or P2.
- If the available records were P1, P2 and W2, ranking P2 and W2 above P1 fixes this handoff.
- If the selector must also handle the set P1, P2 and W1, that repair guarantees a miss there. Preserve the release identifier and let each report's priority depend on whether its partner arrived.

The last repair can still produce one score per report. Put reports with available partners first, then break ties by the same release order for both kinds of report. What the selector had to give up was judging each finding in isolation.
