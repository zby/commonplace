---
description: "Predicts where a decision index should beat multi-query log search, where time and speaker should suffice, and how to test indexing likely questions instead."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# What an agent knows at lookup should predict which indexes improve recall

An agent about to change a design asks, “Did we ever rule this out?” Another asks, “What did Mara say about this yesterday?” The same message could answer both questions. The first agent knows what kind of record to look for. The second knows who spoke and when. We can anticipate those differences without knowing which design change either agent will consider.

A **lookup route** narrows the store by an attribute the reader supplies. Searchable raw logs already let an agent try several text queries and filter by captured fields such as time, session and speaker. A decision index adds a route by kind: it identifies records that state decisions, leaving the original logs available.

Our statistical conjecture is that an index helps more when the task supplies its key than when the task already supplies a different key recorded in the logs. Consider two predictions for stores too large to read in full at each lookup. When a proposed change paraphrases an earlier decision, adding a decision index should raise recall: agents should find a larger fraction of the applicable decisions. When the task names a recent conversation by speaker and time, we expect no recall gain from the same index, even when the conversation contains a decision.

The mechanism is exclusion before reading. While the whole store fits in one window, reading everything works because the reader needs only to recognize the record on sight. Once reading the entire store across one or more calls becomes too costly to repeat per lookup, a route must rule out records without reading them, by comparing something the reader supplies against an entry stored or scanned for each record. No route can narrow the store faster than chance on an attribute the reader cannot supply or guess. A task such as checking for a prior decision supplies the kind of record directly, even when it gives little clue to the words the author chose. Filtering by kind can bring a decision into the first few results by excluding discussions that use the same words. For precedent checks, we expect agents to find more records this way than they miss by spending part of their search budget on the index. For a recent exchange, time and speaker can already narrow the search to a handful of turns.

Consider the analogous choice in a relational database. An index on customer ID can serve many questions about one customer, yet do little for a report on yesterday's orders across all customers. The size of the table alone doesn't tell us which index to build. The analogy has a limit: a database can index a supplied ID mechanically. Someone must judge which discussions settled a question, and the agent must decide to consult the index.

"Raw logs plus search" is therefore not an unstructured baseline. Text search over logs is one route, which requires some of the wording; querying captured log fields adds routes by timestamp, session or speaker. None of those routes is keyed to what kind of conclusion a record holds, such as that it is a design decision. The dispute is about which routes to provide.

This is not a new retrieval principle. Cataloguing already separates the kind of a record from its subject, and information retrieval already studies searchers and authors who use different words. Applying those ideas to LLM agent memory leaves our comparison open. An agent-memory benchmark report compared raw event logs against raw logs plus an after-task wiki on a 40-episode SQL suite. It found that "sleep-time wiki consolidation helps smaller and mid-tier models (+0.227 on Sonnet 5.5, +0.134 on Haiku 5.5, and +0.118 on GPT-6 Luna)" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim), whereas the gain "disappears on the strongest models (-0.004 on GPT-6.1 Terra and -0.011 on Opus 5.5)" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim). That suite measured task reward with a reflection wiki on repeated schema tasks rather than lookup recall, false-absence rate or filing cost for kind and topic routes on paraphrased lookups. Whether strong models also close the lookup gap therefore remains to be tested.

## What each route assumes

| Route | What the reader must know | Who or what assigns entries |
|---|---|---|
| Reading everything | Enough to recognize the record | Nobody |
| Grep over raw logs | Some of the wording | Nobody |
| Full-text index | Some of the wording | Code |
| Log queries by time, session or speaker | Roughly when, which session or who spoke | Code, at capture |
| Alphabetic index of titles | The name | Code |
| Decision records marked as a group | That it is a decision | Judgment, unless a step such as an approval records it |
| The same decisions, unmarked | Some of the wording; otherwise the reader must classify texts on each lookup | Nobody |
| Map of content (a curated page of links on a topic) | The topic | Judgment, which also arranges the entries |
| Embedding search | Similar wording or meaning | An embedding model |

Four points qualify the table.

- **Skipping consolidation still leaves structured access.** The same benchmark report tested a memory system "without any encoding or consolidation step" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim), yet let the agent run SQL queries and full-text search on its captured event logs. That setup avoided summarizing the events, not indexing or querying their fields.
- **A group can be marked in several ways.** A directory, a file-name convention and a metadata field are roughly interchangeable for lookup. [Their guarantees differ](./directory-placement-is-total-frontmatter-classification-is-partial.md).
- **A marked group can be listed in full, unlike a ranking.** A list of all records marked as decisions has a definite end, whereas embedding search returns a similarity order with no natural cutoff.
- **Curated topic pages are usually selective.** Because a map of content omits records on purpose or by oversight, it aids recall of included records while absence from it says little.

## Code, embedding models and judgment assign different entries

Deterministic code indexes only what is explicit in the text or its capture metadata, such as words, titles, timestamps or session identifiers. It covers every record mechanically and is cheap to rebuild.

Embedding models also cover every record mechanically and can be rerun, while matching related phrasing beyond exact words. Instead of discrete membership, they return a continuous ranking with no explicit category that a rule or complete listing can use.

Judgment—by a person or a classifying prompt—assigns categories that capture does not record directly, such as "this is a decision" or "this belongs on the topic page". It can match what an agent's task supplies, at the cost of classification work and the risk of missing or misfiling records. Choosing which routes to build remains a design judgment in every case: even an alphabetic index requires deciding whether to index titles, every word or something else.

## Three questions about a route

**1. Does its assumption match what the agent knows at that moment?** Suppose an agent is about to propose archiving old session transcripts. Its instructions tell it to check for an earlier decision. Its context does not contain the title of the relevant architecture decision record (ADR), [ADR 149](../reference/adr/149-session-logs-expire-and-lasting-content-is-extracted.md), whose title says "session logs". The instruction supplies the kind of record, so the agent can start with the list of decisions. But the ADR's body also says "session transcripts" and "does not archive them". The agent could find it using the task's own words.

**2. Does it narrow enough?** Two costs grow with the store. One is scanning the text, which an index fixes. The other is the number of matches, which an index does not fix. In Commonplace, the agent-operated knowledge base this note belongs to, a December 2026 ripgrep search for "transcript" matched nearly 1,400 tracked Markdown files under `kb/` (excluding gitignored snapshots and run state). Most were analyses of external systems, temporary working notes or summaries of external sources; only five were accepted ADRs. Matches can exceed what fits in the agent's context. Ranking shortens the list but may drop the record that mattered. The same limit applies to groups: an agent can read all 116 accepted ADR titles now, but it could not read many thousands. The drop from nearly 1,400 files to five tells us how much the decision label narrows one broad query, not whether it beats several well-chosen text queries.

**3. Is it worth preparing in advance?** We can plan to mark decisions without anticipating whether a future agent will ask about archives, access rights or costs. The bet is that the instruction to check precedent will recur even as the questions change. A designer can analyse the choice by listing the operations that need a lookup and what inputs the agent has at that point. Commonplace's [content routing](../reference/content-routing.md)—its table deciding which directory stores each kind of content—does part of this: it justifies each storage location by what already carries the content and which operation reads it. Such analysis opens the choice to criticism; it does not guarantee that the categories are right. A poor set of categories can be replaced while the records still exist, at a cost that grows with the store.

A coarse label has a corresponding limit. Commonplace's note on types observes that directory placement and declared document type add "only a coarse prior" about [what kind of document a hit is](./why-notes-have-types.md); such a prior is weak for judging one hit, yet still narrows where a lookup starts.

## When an empty result means something

An empty text search may mean that the record does not exist or that the reader used the wrong words. A group can do better, but only if it can be listed in full, records were filed in it reliably, and the reader can recognize the right one.

A complete list still misses a decision that was never filed, as ADR 149 shows. Its direction was first set as a boundary of one workshop—a [temporary working folder kept separate from lasting references](./a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) and closed when the work ended. After that workshop closed, no current document stated the decision, and an agent later recommended the opposite. A complete list of ADRs would have shown nothing. An empty group is evidence about what was filed, not about what was decided. A group that wrongly looks complete can also [stop a search that would have found more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md).

## What may be specific to LLM agents

Two points matter more for an agent than for a library catalogue. First, everything the agent reads from a result takes up limited context, so a long list costs more than time. Second, choosing to use a route is separate from recognizing what it returned. An agent can have a good list of decisions and never open it. An instruction such as "before changing a design, check the decisions" can supply the first step, but [the rule needs a signal](./rule-based-context-selection-needs-a-pre-existing-signal.md) that a design is about to change.

## The strongest objection and test

A capable agent can try several words cheaply—for decisions about transcripts, "retention", "expiry" or "logs"—and may find the record through text search without any group marking. That objection parallels the SQL benchmark, where stronger models gained nothing from an added wiki. A list of category titles, meanwhile, can spend context on irrelevant entries and prompt the agent to stop early.

Compare two tasks over the same retained records. For one, ask whether a proposed change conflicts with a prior decision, using different wording from the decision. For the other, ask what a named participant said about the issue in a specified recent period. Pair tasks around the same decisions where possible. Include cases with no applicable record to check whether agents invent answers.

Choose tasks from their instructions before seeing search results. Keep easy text matches and busy periods with many conversations. At each model tier, give both groups the same task, searchable logs and inspection budget. Only one group also gets the decision index. Use actual filing practices and count runs where the agent ignores the index or stops too early.

Compare recall separately for each task. A tie or loss on precedent checks refutes the predicted gain. A gain on recent exchanges refutes the prediction that captured fields suffice. Equal gains would challenge our explanation even if the index helped overall. An inconclusive result does not establish a tie.

Among tasks with an applicable record, count how often the agent concludes that none exists. On precedent checks we predict no increase in these errors, and a decrease with a complete, reliably filed register. Check coverage independently of what the agent found. Measure tokens and tool calls separately from filing and upkeep: a gain in recall alone cannot tell us how often the route must be used to repay its cost.

## Open questions

**TODO: Why expect it to be easier to anticipate what readers will know than what they will ask?** A designer could generate likely questions for each record and index those instead. At equal preparation cost, compare the two indexes on later tasks unseen during preparation. Do kind labels win when the questions change but the instruction to check precedent recurs? Do anticipated questions win when readers repeatedly ask variants of the same question?

**TODO: What brings an unexpected connection to the reader's attention?** An investigator comparing medical screening tests may never think to look for a lesson from document review. A topic page on comparing detection methods could bring the two together, but who recognizes the common problem and puts both examples there? Predicting how an agent searches for a known kind of record leaves that step unexplained.

## Scope

- **Stores within one context window.** When the entire store fits alongside the task in one call, reading everything needs no lookup routes.
- **Low-reuse categories.** Categories consulted too rarely for lookup savings to repay filing lose on net cost even if they improve single-lookup recall.
- **Incomplete or selective filing.** A selective topic page can prevent a false conclusion of absence by leading the agent to the record. To rely on a miss, the agent must be able to recognize the record and check every entry in a reliably filed group that would include it.
- **Following links.** The conjecture covers routes that start a lookup; following a link starts from a record the agent has already reached.
- **Automatic context injection.** Pushing records into context relocates the lookup rather than removing it: whatever selects records to push still needs routes matching its available signals, such as task words, file paths or workflow stage.
- **Guessing is bounded trial over routes.** A reader uncertain of an attribute can try candidate words or categories and inspect what returns. Each guess still supplies a value for the route to match. Too many matches to inspect in full can leave the target unseen, but even a long list can put it first.
- **Finding is not keeping.** No search route recovers a record that was never captured or has already expired.

---

Relevant Notes:

- [Agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) — extends: takes up the decision that follows a lookup, whether a returned pointer is worth opening
- [Link-following and search impose different metadata requirements](./link-following-and-search-impose-different-metadata-requirements.md) — contrasts: compares the context each navigation mode gives the reader; this note compares what the reader must bring
- [Flat memory predicts specific cross-contamination failures that are empirically testable](./flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — contrasts: separates records by lifecycle to prevent contamination, not to match what a reader knows
- [Why directories despite their costs](./why-directories-despite-their-costs.md) — contrasts: weighs one way of marking groups for human navigation and local rules
