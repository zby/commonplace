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

## Shared purpose assessment: implemented and replayed, 2026-12-21

[Develop](../../instructions/cp-skill-develop/SKILL.md) and
[automated revision](../../instructions/simplification-passes/revise-an-article-or-note.md)
now [assess what the reader needs](../../instructions/assess-purpose.md)
before choosing an edit (`d209eef57`). Both distinguish what readers need
to cite from what the draft happens to contain. The assessment grants no
editing authority. Develop may choose a new contribution within the
operator's question. Revise protects settled claims and can recommend a
change it cannot make.

In the [reachability experiments](./purpose-assessment-experiments.md),
all four replay runs identified a citable conditional argument. They
disagreed on whether to restructure the note. A citing question also sent
readers there for replies to objections. Should the replies stay there,
or should the question take responsibility for them? The
[design case](./design-cases.md#when-a-citing-note-promises-more-than-the-proof)
tests how to recommend a different arrangement without editing a neighbor.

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
