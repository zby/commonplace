---
description: When note titles are claims rather than topics, following links between them reads as a chain of reasoning — the file tree becomes a scan of arguments, and link semantics (since, because, but) encode relationship types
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

## What the next link adds

Open the linked note. Its first paragraph takes another title as a premise: “Since [agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) …” Now you can trace the argument back one step further. A reader must decide whether to open the note. An inline link comes with a sentence explaining why the note matters. A search result lacks that sentence. Its description may need to supply the missing context.

The **title** says what the linked note argues. The **citing sentence** says what the writer makes of it. “Since” introduces a reason to accept the next step. “But” can introduce the same claim as an objection. “See” simply points to a reference. [Commonplace’s linking rules](../reference/adr/009-link-relationship-semantics.md), for example, ask writers to make the relationship explicit in the prose around an inline link.

In a [first-person account of traversing a curated graph](../sources/agentic-note-taking-23-notes-without-reasons-202689418851669643.ingest.md), an agent describes how an explicit reason for following a link helps it decide what to read next. In an index, claim titles let you scan for relevant arguments, but they can’t tell you why one note cites another.

Seeing the premise also helps readers decide where to stop. If you accept the difference between search and link-following, you can return to designing the results list. If you doubt it, you know which note to open. The title exposes the premise; you still need the argument to assess it.

## When to name the subject instead

Ask what a reader should be able to do with the title alone.

| Reader’s task | Title | Example from Commonplace |
|---|---|---|
| Use a premise | State the claim | “Since [agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) …” |
| Look up one of several rules | Name the subject | “For the rules on resolving type paths, see [Collections and types](../reference/collections-and-types.md).” |
| Check the meaning of a term | Name the term | “We use [codification](./definitions/codification.md) in this specific sense.” |

In the second example, *Collections and types* explains both where to find a type specification and how its requirements combine with a collection’s rules. Naming it after either answer would hide the other. A writer who needs the rationale for the type model can cite a narrower claim: [document types state value invariants for procedure parameters](./document-types-state-value-invariants-for-procedure-parameters.md).

Choose the title for the reader’s task. If a claim title feels forced, ask whether the claim is still unclear or whether readers need a reference instead.

---

Relevant Notes:

- [Linking theory](./linking-theory.md) — extends: asks how much uncertainty a link removes for the context it costs.
- [Title as claim exposes commitments, enabling Popperian maintenance](./title-as-claim-exposes-commitments-enabling-popperian-maintenance.md) — extends: a maintainer can scan titles for claims worth challenging.
- [Title as claim makes overlap between notes visible](./title-as-claim-makes-overlap-between-notes-visible.md) — extends: comparing titles can expose duplicate arguments under different labels.

Source:

- Adapted from the [arscontexta methodology note](https://github.com/agenticnotetaking/arscontexta) on how claim titles let readers follow an argument across links. This note adds the boundary for multi-claim documents. See the [arscontexta review](../agent-memory-systems/reviews/arscontexta.md) for context.
