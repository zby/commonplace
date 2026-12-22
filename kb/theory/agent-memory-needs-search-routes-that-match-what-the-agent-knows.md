---
description: "Compares grep, full-text, date, title, kind, topic and embedding routes by what the reader must already know, who assigns entries and what limits them; raw logs plus search is one such route"
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Agent memory needs search routes that match what the agent knows

An agent looking for a record does not always know its wording. It may know only the date, the topic or the kind of record it needs. Agent memory should offer search routes for the things agents repeatedly know when they come looking, not for wording alone.

The reason is that every way of finding a record assumes that the reader already knows something about it. The only exception is reading everything, which assumes only that the reader will recognize the record on sight, and that stops being possible as the store grows.

"Raw logs plus search" is therefore not the unstructured option. Its main route assumes that the reader can supply some of the wording. The dispute is about which routes to provide, not whether to have structure.

This is not a new retrieval principle. Cataloguing already separates the kind of a record from its subject, and information retrieval already studies searchers and authors who use different words. We apply those ideas to agent memory. The argument below is untested.

## What each route assumes

| Route | What the reader must know | Who or what assigns entries | Done in advance |
|---|---|---|---|
| Reading everything | Enough to recognize the record | Nobody | Nothing |
| Grep over raw logs | Some of the wording | Nobody | Nothing |
| Full-text index | Some of the wording | Code | Index of words; may add ranking and word-form matching |
| Log files named by date | Roughly when | Code, at capture | Almost nothing |
| Alphabetic index of titles | The name | Code | Sorted list |
| Decision records marked as a group | That it is a decision | Judgment, unless a step such as an approval records it | A mark on each record |
| The same decisions, unmarked | Some of the wording; otherwise the reader must classify texts on each lookup | Nobody | Nothing |
| Map of content (a curated page of links on a topic) | The topic | Judgment, which also arranges the entries | Selection and arrangement |
| Embedding search | Similar wording or meaning | A model | A vector for each text |

Three rows need a comment.

- **Logs are never fully raw.** Capture already gives them order, timestamps, sessions and speakers. Hatchery tested agent memory "without any encoding or consolidation step" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim), yet its agent used SQL and full-text search over recorded events. It avoided summarizing the events, not structuring access to them.
- **A group can be marked in several ways.** A directory, a file-name convention and a metadata field are roughly interchangeable for this purpose. [Their guarantees differ](./directory-placement-is-total-frontmatter-classification-is-partial.md).
- **A group is not a ranking.** The records marked as decisions can be listed in full. Embedding search gives an order with no natural end. A map of content is usually selective, so absence from it says little.

## Code and judgment assign different things

Some routes are syntactic: code assigns the entries. Others are semantic: a person or a model judges what a record is or what it is about. The distinction applies only to the assigning step. Choosing what to index is a semantic decision in every case. Even an alphabetic index needs someone to decide whether to list titles, every word or something else.

Code covers every record and is cheap to run again, but it uses only what is explicit in the text or its capture. Judgment can assign what the reader is more likely to know, such as "this is a decision". It costs work, and it can miss or misfile records. The two complement each other.

## Three questions about a route

**1. Does its assumption match what the agent knows at that moment?** Suppose an agent is about to propose archiving old session transcripts. It knows that it should check for an earlier decision. It does not know that the title of the relevant architecture decision record (ADR), [ADR 149](../reference/adr/149-session-logs-expire-and-lasting-content-is-extracted.md), says "session logs". A list of decisions helps here because the agent knows what to check but not the words. If it knew an exact phrase, search would be the better route.

**2. Does it narrow enough?** Two costs grow with the store. One is scanning the text, which an index fixes. The other is the number of matches, which an index does not fix. The body of ADR 149 does say "transcripts", so grep can find it. But in December 2026 a search for "transcript" matched nearly 1,400 Markdown files in the Commonplace knowledge base. Only five of them were accepted ADRs. Matches can exceed what fits in the agent's context. Ranking shortens the list but may drop the record that mattered. The same limit applies to groups: an agent can read all 116 accepted ADR titles now, but it could not read many thousands. Combining routes, here kind and wording, narrows further than either alone.

**3. Is it worth preparing in advance?** Choosing routes is a decision about the future, because it predicts what later readers will know. We think that is a bit easier than predicting their queries, and one choice serves many lookups. It can also be analysed. A designer can list the operations that need a lookup and what the agent knows at that point. Commonplace's [content routing](../reference/content-routing.md) does part of this: it justifies each destination by what already carries the content and which operation uses it. Such analysis makes the choice open to criticism, not correct. A poor set of categories can be replaced while the records still exist, at a cost that grows with the store.

These questions also limit what a label can do. Commonplace's note on types says that placement and type add "only a coarse prior" about [what kind of document a hit is](./why-notes-have-types.md); such a prior is weak for judging one hit but can still be useful for choosing where to look.

## When an empty result means something

An empty search may mean that the record does not exist or that the reader used the wrong words. A group can do better, but only if it can be listed in full, records were filed in it reliably, and the reader can recognize the right one.

ADR 149 shows the limit. Its direction was first set as a boundary of one workshop. When the workshop closed, no current document stated it, and an agent later recommended the opposite. A complete list of ADRs would have shown nothing. An empty group is evidence about what was filed, not about what was decided. A group that wrongly looks complete can also [stop a search that would have found more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md).

## What may be specific to LLM agents

Two points matter more for an agent than for a library catalogue. First, everything the agent reads from a result takes up limited context, so a long list costs more than time. Second, choosing to use a route is separate from recognizing what it returned. An agent can have a good list of decisions and never open it. An instruction such as "before changing a design, check the decisions" can supply the first step, but [the rule needs a signal](./rule-based-context-selection-needs-a-pre-existing-signal.md) that a design is about to change.

## The strongest objection

A capable agent can try several words cheaply: "retention", "expiry", "logs". It may then find the decision without any marking. A list, meanwhile, can fill the context with irrelevant titles and end the search early.

A test would hold the model, texts and tools fixed and give every run the same instruction to check prior decisions. Only the filter for decisions would vary. It would include cases that use the record's exact wording, cases that paraphrase it and cases where no applicable record exists. It would measure:

- applicable records found and applied;
- false conclusions that nothing exists;
- lookup cost, with the cost of filing counted separately.

The claimed advantage of marking decisions fails if search does as well on the paraphrased cases at equal cost.

## Scope

- **The claim concerns lookups by a reader.** Following a link assumes that the reader has already reached the record that contains it. When a system pushes a record into context, the assumption moves to whatever selects it, which must know something about the task.
- **What the reader knows can be a guess.** A reader can try words or categories and learn from the results. Each attempt still assumes something.
- **What would refute it.** The premise, that every route assumes some knowledge, is close to true by definition. The claim that memory needs routes beyond wording is not. It fails if plain search does as well as the added routes in tests like the one above, for the other kinds of knowledge as well as for decisions. A store small enough to read whole does not need the routes either.
- **Finding is not keeping.** No route recovers a record that was never written or has been deleted.

---

Relevant Notes:

- [Agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) — extends: takes up the decision that follows a lookup, whether a returned pointer is worth opening
- [Link-following and search impose different metadata requirements](./link-following-and-search-impose-different-metadata-requirements.md) — contrasts: compares the context each navigation mode gives the reader; this note compares what the reader must bring
- [Flat memory predicts specific cross-contamination failures that are empirically testable](./flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — contrasts: separates records by lifecycle to prevent contamination, not to match what a reader knows
- [Why directories despite their costs](./why-directories-despite-their-costs.md) — contrasts: weighs one way of marking groups for human navigation and local rules
