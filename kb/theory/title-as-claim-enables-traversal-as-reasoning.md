---
description: "How a claim title helps readers decide whether to follow a link to check a premise, and when a subject or term makes a better title."
type: types/note.md
traits: [has-external-sources, title-as-claim]
tags: [document-system, links, claims-and-grounding, kb-maintenance]
---

# Title as claim enables traversal as reasoning

A topic title tells you what a note is about. A claim title tells you what it argues. When one note builds on another, that difference lets you see the premise before you follow the link.

Suppose you’re deciding what to show beside each search result. You come across this argument:

> Since [link-following and search impose different metadata requirements](./link-following-and-search-impose-different-metadata-requirements.md), don’t assume that a title that works as an inline link will suffice in a list of search results.

The linked words are the title of another note. Before opening it, you can already see which premise to question. *What information does a reader following a link have that someone scanning search results lacks?*

Replace the title with *Navigation metadata*. You can write “see *Navigation metadata*,” but you’ve lost the premise. You can put it back by stating the difference yourself. A claim title gives every writer who cites the note a ready way to state it.

The wording comes from the note itself. Readers see the same claim in an index or a search result, even without a citing sentence.

## How far to follow the argument

Open the note about link-following and search. Its first paragraph takes another title as a premise: “Since [agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) …”

The first note explains why that decision matters for your results list. An agent deciding whether to follow an inline link can read the sentence around it. An agent scanning search results lacks that sentence. The result’s description may need to supply the missing context.

Do you need to open the second note? If you accept that navigation involves deciding what to read next, you can get back to designing the results list. If you question that premise, the second note is where to look for its justification.

That stopping point matters for an agent with limited context. It can scan many titles and load the full arguments only where it needs them.

## What the citing sentence adds

The **title** says what the linked note argues. The **citing sentence** says what the writer makes of it. “Since” introduces a reason to accept the next step. “But” can introduce the same claim as an objection. “See” simply points to a reference. [Commonplace’s linking rules](../reference/adr/009-link-relationship-semantics.md), for example, ask writers to make the relationship explicit in the prose around an inline link.

In a [first-person account of traversing a curated graph](../sources/agentic-note-taking-23-notes-without-reasons-202689418851669643.ingest.md), an agent describes how an explicit reason for following a link helps it decide what to read next. A title alone can’t tell you why one note cites another.

## When to name the subject instead

Ask what a reader should be able to do with the title alone.

| Reader’s task | Title | Example from Commonplace |
|---|---|---|
| Use a premise | State the claim | “Since [agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) …” |
| Consult a multi-part reference | Name the subject | “For the rules on resolving type paths, see [Collections and types](../reference/collections-and-types.md).” |
| Check the meaning of a term | Name the term | “We use [codification](./definitions/codification.md) in this specific sense.” |

In the second example, *Collections and types* explains both where to find a type specification and how its requirements combine with a collection’s rules. Naming it after either answer would hide the other. A writer who needs the rationale for the type model can cite a narrower claim: [document types state value invariants for procedure parameters](./document-types-state-value-invariants-for-procedure-parameters.md).

A specification can cite a claim to justify a rule. The claim note can point back to the specification to show where the rule applies. Each title still serves its own readers.

If a claim title feels forced, ask whether the claim is still unclear or whether readers need a reference instead.

---

Relevant Notes:

- [Agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) — grounds: explains how an agent weighs the likely value of following a link against the cost of opening it.
- [Link-following and search impose different metadata requirements](./link-following-and-search-impose-different-metadata-requirements.md) — extends: shows what a search result needs to convey when the citing sentence is absent.
- [Instruction specificity should match loading frequency](./instruction-specificity-should-match-loading-frequency.md) — extends: applies the same principle of progressive disclosure to instructions an agent loads at different stages of a task.
- [Linking theory](./linking-theory.md) — extends: asks how much uncertainty a link removes for the context it costs.
- [Title as claim exposes commitments, enabling Popperian maintenance](./title-as-claim-exposes-commitments-enabling-popperian-maintenance.md) — extends: a maintainer can scan titles for claims worth challenging.
- [Title as claim makes overlap between notes visible](./title-as-claim-makes-overlap-between-notes-visible.md) — extends: comparing titles can expose duplicate arguments under different labels.

Source:

- Adapted from the [arscontexta methodology note](https://github.com/agenticnotetaking/arscontexta) on how claim titles let readers follow an argument across links. This note adds the boundary for multi-claim documents. See the [arscontexta review](../agent-memory-systems/reviews/arscontexta.md) for context.
