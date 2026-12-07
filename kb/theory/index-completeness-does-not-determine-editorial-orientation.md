---
description: "Test a reading recommendation by holding the documents fixed and varying the reader’s task; a membership check can pass even when the first recommendation is wrong."
type: theory/types/structured-claim.md
traits: [title-as-claim]
tags: [kb-maintenance, curation]
---

# A complete member list does not tell a reader what to open first

Checking that an index lists every member can establish that nothing is missing. It cannot establish that the first recommendation is useful for the reader’s task.

## Evidence

Suppose a protocol collection contains a specification and a troubleshooting guide. A developer implementing the protocol needs the specification’s message format. An operator diagnosing a failed deployment needs the guide’s diagnostic checks. The documents, titles, and descriptions are identical in both cases. Either reading order passes the same completeness check, but the useful first document changes.

## Reasoning

To test a reading recommendation, hold the collection fixed and vary the task. If the best starting point changes, the recommender needs some basis for distinguishing the tasks. That basis might be a query, a known audience, or a label such as “start here for deployment failures.” A complete list can carry such guidance; membership alone cannot supply it.

This matters when rebuilding an index. From membership alone a system can regenerate the list, but not a maintainer’s choice to put one document first for troubleshooting or the reason given for that choice. Preserve that information if readers should receive the same guidance after a rebuild. If the goal is useful guidance rather than reproduction of a particular choice, a generator can instead select a starting point for the current task. Judge the result by whether it helps that reader [decide what to read next](./agents-navigate-by-deciding-what-to-read-next.md), not by whether every member appears.

## Caveats

A reader auditing membership needs no recommendation. If all intended readers need the same prerequisite first, a fixed order can serve them all. What justifies that order is the prerequisite, not the completeness of the list. Neither case requires a human editor or separate pages.

---

Relevant Notes:

- [Indexes lower recall when they suppress retrieval that would find more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) — contrasts: a reader can stop too early because a list looks complete; a genuinely complete list can still give a poor starting point
- [Ranking link candidates under a fixed inspection budget](../reference/proposals/ranking-link-candidates-under-a-fixed-inspection-budget.md) — see-also: choosing which candidate to inspect is a separate decision from presenting selected links to a reader.
