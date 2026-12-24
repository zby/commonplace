---
description: "Statistical conjecture: once a store outgrows context, adding kind or topic routes to searchable raw logs (text plus capture metadata) improves paraphrased lookup quality; compares nine routes by reader input and assignment"
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Adding kind or topic routes should beat logs alone on paraphrases once a store outgrows context

The conjecture is statistical and applies once an agent's memory store outgrows one context window. What an agent "knows" at lookup means the attributes available in its current task and context: often the kind or topic of record needed, without distinctive wording from the record. A lookup route is a way of narrowing the store by one attribute the reader supplies. "Searchable raw logs" here means multi-query text search combined with queries on captured fields such as timestamps, sessions and speakers. Compared with searchable raw logs alone, adding routes keyed to kind or topic should improve lookup quality on paraphrased lookups. Specifically, it should raise recall—and for reliably filed complete groups also lower false conclusions that no record exists—without worsening either measure.

The mechanism is exclusion before reading. While the whole store fits in one window, reading everything works because the reader needs only to recognize the record on sight. Once reading the entire store across one or more calls becomes too costly to repeat per lookup, a route must rule out records without reading them, by comparing something the reader supplies against an entry stored or scanned for each record. No route can narrow the store faster than chance on an attribute the reader cannot supply or guess. When an agent can supply a record's kind or topic rather than its distinctive phrasing, text search works only if guessed words appear in the record and match few enough files to inspect within context.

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

**1. Does its assumption match what the agent knows at that moment?** Suppose an agent is about to propose archiving old session transcripts. Its instructions tell it to check for an earlier decision. Its context does not contain the title of the relevant architecture decision record (ADR), [ADR 149](../reference/adr/149-session-logs-expire-and-lasting-content-is-extracted.md), whose title says "session logs". A list of decisions helps here because the task supplies the kind of record to check, rather than the words in its title or a body phrase narrow enough to isolate it. If the agent already had a distinctive phrase from the record, text search would be the better route.

**2. Does it narrow enough?** Two costs grow with the store. One is scanning the text, which an index fixes. The other is the number of matches, which an index does not fix. The body of ADR 149 does say "transcripts", so grep can find it. In Commonplace, the agent-operated knowledge base this note belongs to, a December 2026 ripgrep search for "transcript" matched nearly 1,400 tracked Markdown files under `kb/` (excluding gitignored snapshots and run state). Most were analyses of external systems, temporary working notes or summaries of external sources; only five were accepted ADRs. Matches can exceed what fits in the agent's context. Ranking shortens the list but may drop the record that mattered. The same limit applies to groups: an agent can read all 116 accepted ADR titles now, but it could not read many thousands. Combining routes, here kind and wording, narrows further than either alone.

**3. Is it worth preparing in advance?** Choosing routes is a decision about the future, because it predicts what later readers will know. We think that is a bit easier than predicting their queries, and one choice serves many lookups. A designer can analyse the choice by listing the operations that need a lookup and what inputs the agent has at that point. Commonplace's [content routing](../reference/content-routing.md)—its table deciding which directory stores each kind of content—does part of this: it justifies each storage location by what already carries the content and which operation reads it. Such analysis opens the choice to criticism; it does not guarantee that the categories are right. A poor set of categories can be replaced while the records still exist, at a cost that grows with the store.

A coarse label has a corresponding limit. Commonplace's note on types observes that directory placement and declared document type add "only a coarse prior" about [what kind of document a hit is](./why-notes-have-types.md); such a prior is weak for judging one hit, yet still narrows where a lookup starts.

## When an empty result means something

An empty text search may mean that the record does not exist or that the reader used the wrong words. A group can do better, but only if it can be listed in full, records were filed in it reliably, and the reader can recognize the right one.

A complete list still misses a decision that was never filed, as ADR 149 shows. Its direction was first set as a boundary of one workshop—a [temporary working folder kept separate from lasting references](./a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) and closed when the work ended. After that workshop closed, no current document stated the decision, and an agent later recommended the opposite. A complete list of ADRs would have shown nothing. An empty group is evidence about what was filed, not about what was decided. A group that wrongly looks complete can also [stop a search that would have found more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md).

## What may be specific to LLM agents

Two points matter more for an agent than for a library catalogue. First, everything the agent reads from a result takes up limited context, so a long list costs more than time. Second, choosing to use a route is separate from recognizing what it returned. An agent can have a good list of decisions and never open it. An instruction such as "before changing a design, check the decisions" can supply the first step, but [the rule needs a signal](./rule-based-context-selection-needs-a-pre-existing-signal.md) that a design is about to change.

## The strongest objection and test

A capable agent can try several words cheaply—for decisions about transcripts, "retention", "expiry" or "logs"—and may find the record through text search without any group marking. That objection parallels the SQL benchmark, where stronger models gained nothing from an added wiki. A list of category titles, meanwhile, can spend context on irrelevant entries and prompt the agent to stop early.

Decision records offer a concrete instance of testing any route marked by kind or topic across model tiers. Hold the model, corpus and searchable-log tools fixed, and give every run the same instruction to check prior records of the target kind before acting. Vary only access to the added kind or topic route across cases that share the record's wording, cases that paraphrase it and cases where no applicable record exists. Each run measures:

- Applicable records found, and whether the run applied them.
- False conclusions that no applicable record exists.
- Per-lookup cost in tokens and tool calls, counted separately from the cost of assigning and maintaining the route's entries.

Take paraphrased lookups in stores too large to read whole, comparing searchable raw logs alone against the same store with a kind or topic route added. The conjecture fails at a given model tier if searchable raw logs alone match or beat the store with the added route on both recall and false-absence rate, or if one measure improves only by worsening the other. Comparing per-lookup savings against entry-assignment and maintenance cost then sets the recurrence rate a route needs before it pays off on net cost.

## Scope

- **Stores within one context window.** When the entire store fits alongside the task in one call, reading everything needs no lookup routes.
- **Low-reuse categories.** Categories consulted too rarely for lookup savings to repay filing lose on net cost even if they improve single-lookup recall.
- **Incomplete or selective filing.** Added routes reduce false conclusions of absence only when entries are filed reliably and listed in full; unfiled records and selective topic pages give weak evidence of absence.
- **Following links.** The conjecture covers routes that start a lookup; following a link starts from a record the agent has already reached.
- **Automatic context injection.** Pushing records into context relocates the lookup rather than removing it: whatever selects records to push still needs routes matching its available signals, such as task words, file paths or workflow stage.
- **Guessing is bounded trial over routes.** A reader uncertain of an attribute can try candidate words or categories and inspect what returns. Each attempt still supplies a conjectured value on that route's attribute, and fails once plausible guesses miss the record or return more matches than fit in context.
- **Finding is not keeping.** No search route recovers a record that was never captured or has already expired.

---

Relevant Notes:

- [Agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) — extends: takes up the decision that follows a lookup, whether a returned pointer is worth opening
- [Link-following and search impose different metadata requirements](./link-following-and-search-impose-different-metadata-requirements.md) — contrasts: compares the context each navigation mode gives the reader; this note compares what the reader must bring
- [Flat memory predicts specific cross-contamination failures that are empirically testable](./flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — contrasts: separates records by lifecycle to prevent contamination, not to match what a reader knows
- [Why directories despite their costs](./why-directories-despite-their-costs.md) — contrasts: weighs one way of marking groups for human navigation and local rules
