---
description: "When an extra index helps an agent find records: compares decision and general-problem indexes with searches by wording, speaker and time, and argues that recurring tasks are easier to anticipate than questions."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# What an agent knows at lookup should predict which indexes improve recall

An agent about to change a design asks, “Did we ever rule this out?” Another asks, “What did Mara say about this yesterday?” The same message could answer both questions. The first agent knows what kind of record to look for. The second knows who spoke and when. We can anticipate those differences without knowing which design change either agent will consider.

A **lookup route** narrows the store by an attribute the reader supplies. Searchable raw logs already provide structured access. An agent can try several text queries and filter by captured fields such as time, session and speaker. A decision index adds a route by kind: it identifies records that state decisions, leaving the original logs available.

We expect an index to improve recall more when it lets the agent search by something it knows but couldn't use to search the logs. A decision index should therefore help the first agent more than the second. The first knows it wants a decision, but raw logs don't mark which records are decisions. The second knows who spoke and when, and can already search the logs by both. This is a statistical conjecture: it concerns average recall across many lookups, not every lookup. Recall is the fraction of applicable records the agent finds. For stores too large to read in full at each lookup, we make two predictions at each model tier:

- **Checking precedent.** When a proposed change paraphrases an earlier decision, adding a decision index should raise recall.
- **Retrieving a recent exchange.** When the task names a speaker and a recent time period, we expect no recall gain from the same index, even when the exchange contains a decision.

The mechanism is exclusion before reading. To filter by kind, the agent must know or guess which kind to request. An instruction to check precedent supplies that clue directly. The agent can then exclude discussions that use the right words but never settled the question. How much this buys depends on how many records the filter excludes and how cheaply the agent could guess a distinctive phrase instead. On precedent checks, we expect the filter to bring more decisions within the agent's reading budget than the agent misses by spending part of that budget on the index. For a recent exchange, speaker and time often narrow the search to a handful of turns already.

Consider the analogous choice in a relational database. An index on dispute status can help answer many questions about disputed orders if few orders are disputed. It does little for a report on yesterday's orders across all statuses. The size of the table alone doesn't tell us which index to build.

The analogy has two limits. A database can index a recorded status mechanically. Someone must judge which discussions settled a question, and the agent must decide to consult the index. Also, a database query that runs to completion can return the same rows after a slower scan. An agent that exhausts its reading budget may never see the answer.

This is not a new retrieval principle. Cataloguing already separates the kind of a record from its subject, and information retrieval already studies searchers and authors who use different words. Applying those ideas to LLM agent memory leaves our comparison open. An agent-memory benchmark report compared raw event logs against raw logs plus an after-task wiki on a 40-episode SQL suite. It found that "sleep-time wiki consolidation helps smaller and mid-tier models (+0.227 on Sonnet 5.5, +0.134 on Haiku 5.5, and +0.118 on GPT-6 Luna)" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim), whereas the gain "disappears on the strongest models (-0.004 on GPT-6.1 Terra and -0.011 on Opus 5.5)" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim). Those scores measure reward on SQL tasks. The after-task wiki gives the agent notes written after earlier tasks, whereas a decision index points to records. The scores do not tell us whether the index would improve recall or reduce mistaken conclusions that no record exists.

## What each route assumes

| Access method | What the reader must know | Who or what assigns entries |
|---|---|---|
| Reading everything (no lookup) | Enough to recognize the record | Nobody |
| Grep over raw logs | Some of the wording | Nobody |
| Full-text index | Some of the wording | Code |
| Log queries by time, session or speaker | Roughly when, which session or who spoke | Code, at capture |
| Alphabetic index of titles | The name | Code |
| Decision records marked as a group | That it is a decision | Judgment, unless a step such as an approval records it |
| The same decisions, unmarked | Some of the wording; otherwise the reader must classify texts on each lookup | Nobody |
| Map of content (a curated page of links on a topic) | The topic | Judgment, which also arranges the entries |
| Page on a general problem | That the task is a case of that problem | Judgment |
| Embedding search | Similar wording or meaning | An embedding model |

Four points qualify the table.

- **Skipping consolidation still leaves structured access.** The same benchmark report tested a memory system "without any encoding or consolidation step" ([The bitter lesson for agent memory](../sources/the-bitter-lesson-for-agent-memory.ingest.md), verbatim), yet let the agent run SQL queries and full-text search on its captured event logs.
- **A group can be marked in several ways.** A directory, a file-name convention and a metadata field are roughly interchangeable for lookup. [Their guarantees differ](./directory-placement-is-total-frontmatter-classification-is-partial.md).
- **A label sets a membership boundary.** We can list every record marked as a decision. A similarity ranking alone gives no cutoff beyond which the remaining records are irrelevant.
- **Curated topic pages are usually selective.** Because a map of content omits records on purpose or by oversight, it aids recall of included records while absence from it says little.

## Code, embedding models and judgment assign different entries

Deterministic code indexes only what is explicit in the text or its capture metadata, such as words, titles, timestamps or session identifiers. It covers every record mechanically and is cheap to rebuild.

Embedding models also cover every record mechanically and can be rerun, while matching related phrasing beyond exact words. Instead of discrete membership, they return a continuous ranking with no explicit category that a rule or complete listing can use.

Judgment—by a person or a classifying prompt—assigns categories that capture does not record directly, such as "this is a decision" or "this belongs on the topic page". It can match what an agent's task supplies, at the cost of classification work and the risk of missing or misfiling records. Choosing which routes to build remains a design judgment in every case: even an alphabetic index requires deciding whether to index titles, every word or something else.

## Three questions about a route

**1. Does its assumption match what the agent knows at that moment?** A matching attribute makes a route usable, not necessarily better than its rivals. Suppose an agent is about to propose archiving old session transcripts. Its instructions tell it to check for an earlier decision. Its context does not contain the title of the relevant architecture decision record (ADR), [ADR 149](../reference/adr/149-session-logs-expire-and-lasting-content-is-extracted.md), whose title says "session logs". The instruction supplies the kind of record, so the agent can start with the list of decisions. But the ADR's body also says "session transcripts" and "does not archive them". The agent could find it using the task's own words.

**2. Does it narrow enough?** A full-text index can speed up an exact word search without changing which records match. Adding a filter by kind changes which records match. In Commonplace, the agent-operated knowledge base this note belongs to, a December 2026 ripgrep search for "transcript" matched nearly 1,400 tracked Markdown files under `kb/` (excluding gitignored snapshots and run state). Most were analyses of external systems, temporary working notes or summaries of external sources; only five were accepted ADRs. Matches can exceed what fits in the agent's context. Ranking can put the right record first even on a long list, or leave it below the last result the agent inspects. The same limit applies to groups: an agent can read all 116 accepted ADR titles now, but it could not read many thousands. The drop from nearly 1,400 files to five tells us how much the decision label narrows one broad query, not whether it beats several well-chosen text queries.

**3. Is it worth preparing in advance?** We can plan to mark decisions without anticipating whether a future agent will ask about archives, access rights or costs. The bet is that the instruction to check precedent will recur even as the questions change. A designer can analyse the choice by listing the operations that need a lookup and what inputs the agent has at that point. Commonplace's [content routing](../reference/content-routing.md)—its table deciding which directory stores each kind of content—does part of this: it justifies each storage location by what already carries the content and which operation reads it. Such analysis opens the choice to criticism; it does not guarantee that the categories are right. A poor set of categories can be replaced while the records still exist, at a cost that grows with the store.

A coarse label has a corresponding limit. Commonplace's note on types observes that directory placement and declared document type add "only a coarse prior" about [what kind of document a hit is](./why-notes-have-types.md); such a prior is weak for judging one hit, yet still narrows where a lookup starts.

## Why tasks may be easier to anticipate than questions

The bet on precedent checks depends on where each clue comes from. The particular question comes from the case at hand: which design, which archive, which change. The reason for looking often comes from the procedure the agent is following, and one procedure covers many cases. Whoever writes "before changing a design, check the decisions" fixes what kind of record every agent following that instruction will look for. Nothing comparable fixes the cases.

This clue is easier to predict because it says less. Knowing that an agent wants a decision doesn't tell us which one, so the agent must still search or read within the group. A designer could instead generate likely questions for each record and index those. An anticipated question can lead straight to the answer, but only if someone asks something close to it.

We therefore expect an index by kind to do better when a procedure recurs while its cases vary. We expect anticipated questions to do better when readers keep asking variants of the same question. This is a conjecture; we have not compared the two.

## When the agent must recognize its problem first

An instruction to check precedent names the kind of record. An index by general problem asks more of the agent: it must recognize that its task is a case of that problem.

Suppose a team credited a new document-review procedure with catching a larger share of errors because it found twice as many. Nobody asked whether there were twice as many to find. Someone files the lesson on a page about comparing detection methods. Later, an agent compares two screening tests for a disease. A text search for "screening" or "sensitivity" may miss a lesson written about errors in documents. But the agent knows it is comparing two ways of detecting something. If it describes its task that way, it can find the page without suspecting that document review is relevant.

Looking up the lesson by general problem takes two acts of recognition:

- **When the lesson is filed,** someone must see the general problem in the document-review case. That happens once. [Naming the problem](./recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md#naming-amortizes-recognition), with a test for what counts as an instance, lets later readers match their task against the name instead of rediscovering the similarity.
- **At each lookup,** the agent must describe its own task at the same level. An agent that thinks of its task only as evaluating a cancer test may never open the page. A standing instruction to consult past lessons [doesn't tell it which lesson applies](./fixed-review-rules-must-identify-when-incident-lessons-apply.md).

We therefore expect an index by general problem to improve recall less reliably than an index by a kind the instruction names. A designer can supply part of the missing clue by asking agents to state what general problem they face before they search. To test the explanation, give agents the same screening task with and without that request, and with and without the problem index. The index should help more when the request is present.

An agent already reading a page on screening tests might instead see a link labelled “Before comparing the number of cases detected, check how many cases there were to find.” The author has recognized the connection. The agent still has to judge whether the link is relevant, but it need not think of searching for “comparing detection methods.” That is [a different starting point](./link-following-and-search-impose-different-metadata-requirements.md) from the one the index conjecture addresses.

## When an empty result means something

An empty text search may mean that the record does not exist or that the reader used the wrong words. A group can do better, but only if it can be listed in full, records were filed in it reliably, and the reader can recognize the right one.

A complete list still misses a decision that was never filed, as ADR 149 shows. Its direction was first set as a boundary of one workshop—a [temporary working folder kept separate from lasting references](./a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) and closed when the work ended. After that workshop closed, no current document stated the decision, and an agent later recommended the opposite. A complete list of ADRs would have shown nothing. An empty group is evidence about what was filed, not about what was decided. A group that wrongly looks complete can also [stop a search that would have found more](./indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md).

## What may be specific to LLM agents

Two points matter more for an agent than for a library catalogue. First, everything the agent reads from a result takes up limited context, so a long list costs more than time. Second, choosing to use a route is separate from recognizing what it returned. An agent can have a good list of decisions and never open it. An instruction such as "before changing a design, check the decisions" can supply the first step, but [the rule needs a signal](./rule-based-context-selection-needs-a-pre-existing-signal.md) that a design is about to change.

## The strongest objection and test

A capable agent can try several words cheaply—for decisions about transcripts, "retention", "expiry" or "logs"—and may find the record through text search without any group marking. That objection parallels the SQL benchmark, where stronger models gained nothing from an added wiki. A list of category titles, meanwhile, can spend context on irrelevant entries and prompt the agent to stop early.

Pair two requests about the same retained decision: check a proposed change against precedent, and recover what a named participant said about the issue during a recent period. Before running searches, record which attributes each request supplies and which words it shares with the target. Keep paraphrases with easy text matches and periods with many conversations. Include requests with no applicable record to check for invented answers.

For each model tier, run each request twice under the same token and tool-call limits. Both versions allow multiple text queries and filters by time, session and speaker. One also lets the agent restrict results to records marked as decisions. Use ordinary filing practices. Count missed filings, unused filters and early stops in the main comparison, then examine them separately to explain failures.

**What would refute the predictions?** Set the smallest recall difference that matters before testing. Judge each task separately at each model tier. A tie within that margin or a loss on precedent checks refutes the predicted gain at that tier. A gain on recent exchanges refutes the second prediction. Equal gains challenge the proposed explanation even if the index helps overall. If the evidence cannot distinguish a tie from a meaningful gain, the result is inconclusive.

**Could the recent exchange just be easier?** Report recall without the decision filter for both tasks. If agents already find every recent exchange, no added index can improve that score. Repeat both comparisons without the time and speaker filters. This gives four combinations of filters on the same records. The explanation predicts that removing time and speaker filters hurts exchange retrieval more than precedent checks. To see whether matching meaning can substitute for marking decisions, also compare logs with and without the decision filter when both offer embedding search.

**Can the agent trust a miss?** Among requests with an applicable record, count how often the agent concludes that none exists. On precedent checks we predict no increase in these errors under ordinary filing, despite the risk of premature stopping. Repeat the test with a decision index independently checked for complete coverage. There we predict a decrease.

Count lookup costs separately from filing and upkeep. A gain in recall alone cannot tell us how often the route must be used to repay its cost.

## Open questions

- **Do kind labels beat anticipated questions?** At equal preparation cost, compare the two indexes on later tasks unseen during preparation. Include tasks where the questions change but the instruction to check precedent recurs, and tasks where readers repeatedly ask variants of the same question.
- **How often do agents describe their task at the level of the general problem without being asked?** If they usually do, the request to state it adds little.

## Scope

- **Stores within one context window.** When the entire store fits alongside the task in one call, reading everything needs no lookup routes.
- **Low-reuse categories.** Categories consulted too rarely for lookup savings to repay filing lose on net cost even if they improve single-lookup recall.
- **Incomplete or selective filing.** A selective topic page can prevent a false conclusion of absence by leading the agent to the record. Its omissions make a miss weak evidence of absence.
- **Connections nobody has noticed.** An index by general problem helps only after someone has recognized the problem and filed a lesson under it. Discovering such connections is a separate difficulty, limited by our ability to [tell which candidates are worth pursuing](./automated-synthesis-is-missing-good-oracles.md).
- **Following links.** The conjecture covers routes that start a lookup; following a link starts from a record the agent has already reached.
- **Default ordering.** Pinned or frequently used records can reach the agent without any clue from the task. The conjecture concerns searches directed by the task, not the usefulness of a default reading list.
- **Automatic context injection.** When a system selects records using task words, file paths or workflow stage, it performs the lookup on the agent's behalf.
- **Guessing.** An agent can try words or categories the task did not supply. Count those attempts against the same budget as searches using explicit clues.
- **Finding is not keeping.** No search route recovers a record that was never captured or has already expired.

---

Relevant Notes:

- [Agents navigate by deciding what to read next](./agents-navigate-by-deciding-what-to-read-next.md) — extends: takes up the decision that follows a lookup, whether a returned pointer is worth opening
- [Link-following and search impose different metadata requirements](./link-following-and-search-impose-different-metadata-requirements.md) — contrasts: compares the context each navigation mode gives the reader; this note compares what the reader must bring
- [Flat memory predicts specific cross-contamination failures that are empirically testable](./flat-memory-predicts-specific-cross-contamination-failures-that-are.md) — contrasts: separates records by lifecycle to prevent contamination, not to match what a reader knows
- [Why directories despite their costs](./why-directories-despite-their-costs.md) — contrasts: weighs one way of marking groups for human navigation and local rules
- [Rules can support questions we have not yet thought to ask](./rules-can-support-questions-we-have-not-yet-thought-to-ask.md) — contrasts: prepares premises that can be reused across unknown questions; this note prepares routes for finding records
