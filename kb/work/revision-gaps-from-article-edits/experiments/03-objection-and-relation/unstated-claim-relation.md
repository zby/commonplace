---
gate_id: structural/unstated-claim-relation
name: Unstated claim relation
description: "Two or more main claims share a document without the text saying how they depend on, support, contrast with, or stay independent of each other."
type: types/review-gate.md
lens: structural
watches: [body]
staleness: changed
reading-scope: linked-files
depth: 3
---

## Failure mode

A document advances two or more distinct main claims, hypotheses, or
proposals in the same piece, but never states how they relate. The reader
cannot tell whether Claim B is a consequence of Claim A, a fallback if
Claim A fails, an independent parallel bet, or a separate topic that
belongs in another document.

## Test

Identify the document's main claims (thesis statements, core conjectures,
or top-level recommendations). If the document makes only one main claim,
report **PASS** immediately.

When the document makes two or more distinct main claims:

1. **Check for an explicit relation.** Does the text state—in the opening,
   at the transition between sections, or in a closing synthesis—whether
   the claims depend on each other, reinforce each other, are independent,
   or stand in tension?
2. **Apply the length rule before reporting.** Ask for the shortest fix:
   one sentence naming the relation (for example, "the second proposal is
   a fallback if the first stalls" or "the two proposals are independent"),
   or a recommendation to split the unrelated claim out. Do not ask the
   author to invent a new connecting argument if the claims are simply
   independent.

Do not report sub-claims that clearly serve as evidence or steps for one
parent thesis, or local sentence-to-sentence leaps inside a single
argument (`prose/unsupplied-step`). Note: if `prose/unsupplied-step` keeps
its item 4 ("How do the claims relate?"), this gate overlaps with it and
only one should be retained.

Report **WARN** for each pair of main claims whose relation is unstated.
Name both claims in one sentence each, and suggest the shortest fix (one
bridging sentence naming the relation, or splitting the unrelated claim
out—marking "author must decide" when the text does not settle the
relation).

Report **PASS** if the document has one main claim or states how its main
claims relate.

## Example (fail)

A director's memo proposes two initiatives in consecutive sections:
Section 1 argues that the museum should stay open until 9 p.m. on Mondays
to attract working commuters. Section 2 argues that the museum should
photograph and publish its ceramic collection online. The memo closes by
asking the board to approve both, without saying whether evening ticket
revenue funds digitization, whether online catalogues drive evening
visits, or whether they are independent proposals bundled for one vote.

WARN: Main claims are (1) opening Monday evenings attracts commuters and
(2) publishing the ceramic collection online is worth funding. Their
relation is unstated. Shortest fix (author must decide): add one sentence
stating whether they depend on each other or are independent proposals
submitted together, or split them into separate memos.

## Example (pass)

The same memo opens: "This memo proposes two independent initiatives for
the spring budget: Monday evening hours to increase commuter attendance,
and online publication of the ceramic collection. Either can be approved
without the other."
