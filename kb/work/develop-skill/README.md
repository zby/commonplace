# Develop a draft into one recommended contribution

Operator direction, 2026-12-19: design `cp-skill-develop` as a separate skill
from [automated revision](../../instructions/cp-skill-automated-revision/SKILL.md).
The operator wants to read the work the agents recommend, without having to
compare alternatives or adjudicate routine editorial decisions.

## Which judgment is delegated?

**Revise an established note.** Protect what previous work established. A
qualification that looks redundant may answer an earlier objection or limit
a claim another note relies on. Account for the brief, prior decisions,
evidence and incoming links before removing it. If the note needs a different
thesis or a split, recommend development rather than silently switching tasks.

**Develop a draft.** Treat the draft as one possible answer to the operator's
request. Keep the purpose, explicit commitments and evidence requirements.
Let the agents reconsider the thesis, scope, argument, examples, links, title
and division into notes. If the evidence defeats the idea, explain why rather
than forcing a note into existence.

The operator grants this latitude by choosing development, not by supplying
a recent file. Protect the obligation, not necessarily its wording. A new
draft may contain a negotiated qualification. An established note may be
open for reconsideration. Neither choice silently waives an operator decision
or authorizes a change to the brief.

## What the operator should receive

Return **one recommendation**, which may comprise several notes. Start with
a proposed ceiling of three notes across the whole commission, not three per
split. Each additional note should have a reason to be read or linked to on
its own. Check each note and the set: did anything important disappear,
does the argument still hold across the boundaries, and would fewer notes
serve readers as well?

Lead with the finished text or links in reading order. Say how the result
answers the original question, why fewer notes would not suffice, and what
remains uncertain or deferred. If evidence defeats the idea or the KB already
covers it, recommend no new note and retain the reasons. Keep alternatives
available for inspection, not required for approval.

**Operator decision after the first pilot, 2026-12-19:** invoking
[development](../../instructions/cp-skill-develop/SKILL.md) authorizes
publication to the working tree after independent review. The operator
wants to read the best version at its ordinary path, not approve a staged
candidate. Keep the change report optional. Test the set as a unit without
assuming authority to change citing notes.

## Purpose comparison, 2026-12-21

Operator goal: share purpose assessment between Develop and automated
revision without sharing permission to change the argument.

**Protocol.** Give fresh Pi authors (GPT-6.3 Astra and GPT-6.2 Sol) the
[reachability draft at 8ad70cff8](https://github.com/zby/commonplace/blob/8ad70cff8/kb/theory/search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md)
in separate worktrees with Develop from `a19777f02`. Ask them to develop it
in place, once with no other direction and once adding only:

> Give other notes a short, citable premise establishing conditional reachability, so their arguments can concentrate on oracle availability and search cost.

Withhold the later rewrite, brief and 900-word target. Compare the purpose
recorded before drafting, the last draft and publication separately. The
parent relayed fresh same-model reviews. Count headings but not frontmatter
or the Relevant Notes footer. Local records: `revise-exp/develop-results.md`
and `revise-exp/results.md` beside the checkout.

| Author | Draft alone | With purpose | Independent review |
|---|---:|---:|---|
| Astra | 1,278 words | 509 words | Both accepted |
| Sol | 1,019 words | 436 words | Both blocked after repair |

Both authors dropped the seven-objection catalogue in both conditions.
Without direction they framed the task around the need for continued
training and kept the interview. With direction they wrote a standalone
proof for other authors and dropped the interview. Sol's second reviews
challenged the scope of the title in one case and whether a retry would
catch transient evidence in the other. Neon could not start for lack of quota.

In the earlier automated revision runs with the same sentence, Astra made
only the opening independently citable. Sol recommended restructuring the
whole note but stopped for a decision. A stop alone does not show that the
assessor misunderstood the task. These are single runs with different
harnesses across workflows, not an isolated test of one instruction.

For the shared assessment, check what the reader needs to cite before
choosing an edit. Include a contrasting case where the opening alone should
suffice. Compare the obligations each workflow identifies, not just word counts.

## Open design questions and closure

Test this boundary: [multistage writing](../../instructions/cp-skill-write-multistage/SKILL.md)
starts with an intended contribution and works out how to support it.
Development may choose **which contribution** best serves the purpose, even
when it recommends only one note. What can the two skills share? Does
development need a command of its own?

Use the [design cases](./design-cases.md) for worked walkthroughs. Record
what the agents decide, what the operator sees and where authority ends.
Can the operator assess the result without reconstructing discarded options?
These walkthroughs evaluate the design, not implementation reliability.

Record decisions and unresolved cases here. Close when the operator accepts
a routing and review design that addresses those cases or decides against
the separate skill. Extract durable decisions into the appropriate library
documents, then remove this directory and its index entry. Workshop discussion alone does not authorize developing a live note.
