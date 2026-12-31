# Checks on later access

Working record for [Why a wiki?](./README.md), December 31, 2026. Start with the choir for the question, the [guide revisions](#when-a-guide-makes-an-old-answer-easier-to-spot) for agent behavior, the [backlink count](#when-would-a-backlink-make-an-edit-unnecessary) for the alternative to shared editing, or the [watch list](#what-to-check-on-a-return-visit) for the next observation.

**Working answer for a builder.** Start by asking what the next investigator will have in hand.

- If they know a distinctive example and want more uses of it, try full-text search. If they regularly need the same selection, compare a saved query or an index with repeating that search.
- If they have a plausible answer and no reason to search further, try putting a question where they might stop. Keep the link for readers who want to inspect the comparison. Check whether it distracts readers whose original answer was sufficient.
- If a second investigator sees how to improve that question, find out what it takes to reach the same readers. A shared wiki is one way to let them revise the entry people already use. We still need a case where this works better than a visible annotation or an ordinary documentation edit, after counting review and upkeep.

## The choir: who needs to discover the deadline twice?

The [first note](https://github.com/zby/commonplace/blob/e8df718a819708238a423d2e28a78ba3f7cab4a4/kb/theory/a-fact-can-be-worth-reporting-without-changing-the-answer.md#L12-L31) asks whether a missing stool makes a free studio impossible to book. No. It changes what the choir should bring. The [later note](https://github.com/zby/commonplace/blob/e8df718a819708238a423d2e28a78ba3f7cab4a4/kb/theory/recombining-familiar-concepts-can-yield-a-new-distinction.md#L25-L37) uses that case to ask a different question. A warning can arrive before rehearsal and still be too late to pack the stool.

Suppose someone proposed adding this line next to the correct reply in the first note:

> The booking answer is right. [Could the director still act on the warning?](../../theory/recombining-familiar-concepts-can-yield-a-new-distinction.md)

**What might that spare a reader?** It could prompt them to investigate timing even if they were ready to stop at the correct booking answer. In fact they might never open the link. The question itself could change what they check. Opening the link would give them two warnings the team's existing scores cannot distinguish. These are different benefits. A reader interested only in booking accuracy may want neither.

### What the next reader could actually find

At [the commit introducing the second note](https://github.com/zby/commonplace/commit/e8df718a819708238a423d2e28a78ba3f7cab4a4), the **later note linked to the earlier one**. The first note linked to two pages. Neither linked on to the later note. Starting at the original and following its inline links for two steps would miss the deadline example. But:

- A full-text search for `stool` or `choir` returned exactly those two files in theory. A reader looking for more uses of a familiar case didn't need to guess the word *deadline*. Searching descriptions for `stool` returned only the original. Searching them for `deadline` returned only the new note. Neither word appeared in either title. I used case-insensitive substring searches on tracked theory Markdown excluding briefs.
- A generated list of citing pages could offer the new title, *A team can discover a distinction it could already express*. Why read that to evaluate a warning? Show the [description](https://github.com/zby/commonplace/blob/e8df718a819708238a423d2e28a78ba3f7cab4a4/kb/theory/recombining-familiar-concepts-can-yield-a-new-distinction.md#L2) too and the reader sees the last chance to act. Show only the paragraph containing the citation and the reader sees the scoring questions but not the contrast, which comes **one paragraph later**.

**Recheck after an edit.** While this investigation was running, the [later note changed](https://github.com/zby/commonplace/blob/f84ada2b0dfc6935c32429ef67fdda9515941a15/kb/theory/recombining-familiar-concepts-can-yield-a-new-distinction.md#L13-L23). The old page and the direction of the link stayed the same. I searched for the old filename in each version of the citing note and included the next two lines (`git grep -A2 -F`). The first excerpt showed why timing mattered. The second showed the warning, but not when it arrived. But the revised paragraphs are shorter. Including four lines after the link brings the timing back, in fewer bytes than the original two-line extension. The description still mentions the last chance to act. A check that stops at “the backlink still works” would miss the change. It is the fixed line limit that failed here, not necessarily the new prose. We have not tested which excerpt a reader would follow.

This investigation is not an unprompted success. I saw the new filename in Git status before I knew its relevance. A change to this workshop’s brief called out the deadline example, and I followed that lead. The story is invented; the route from the brief to the example is real. Neither shows that an agent would have recognized the missing test unaided.

### The comparison worth making

Ask fresh readers, *The assistant got full marks for its warnings, yet some choirs arrived short of a stool. What, if anything, should change about the scoring?* Start them at the booking note in the same frozen library, including the later note but excluding this workshop and any exercise key. Let them search, ask for the original records and question the director. Don't mention timing in the task. Include successful rehearsals as well as failures.

- Compare the original with the question above **without a link**, a neutral link to another use of the case, and the linked question. Check whether readers ask for message and departure times, not just which pages they open. Allow a correct answer without opening the second note. Include failures where the warning was timely but the director ignored it.
- Then give the best question and link the same position as an annotation on a read-only page. No different reader response is expected if the displays are identical. Compare who could publish the observation, how long it took and who would have to update it.
- Now change one fact: the director has left, but a second driver still at home can bring the stool if called. A rule that rejects every warning after the director leaves gets this wrong. Does the next investigator revise one test, append an exception, or have to find and correct several copies? Can later readers still tell why departure mattered in the first case?

A database could answer a new question about how many warnings arrived after departure if the team already recorded both times. It could not recover them from two yes/no scores. Even with both times, someone must still explain why departure mattered and when the driver changes that judgment. They could save the explanation beside a query, on a linked page or as a comment on the case. Compare the work of getting the explanation in front of the **next** evaluator.

This last step is where shared editing might matter. An editable manual or a maintained shared checklist may do just as well. If every evaluator already runs the revised check, a link from the story may add nothing to routine scoring. The person reconsidering the test still has a reason to find the case.

## When a guide makes an old answer easier to spot

A reader asks, *Will a shorter version save me work?* A useful answer is that if the summary sends the reader back to the original, we should count how much reading it actually spared. The answer was already in the KB. What changed on December 13 was **where a reader could recognize that question**.

The [old guide](https://github.com/zby/commonplace/blob/f5a477706fc81685a7f074ffe107817fc2b3a93b/kb/tags/context-engineering-README.md#L14-L18) offered routes through notes on prioritizing work and on the smallest unit a reader can select. Both led to the note about summaries. The [new guide](https://github.com/zby/commonplace/blob/055c1ac820fbd898df2baaa36726694633b834b2/kb/tags/context-engineering-README.md#L31-L36) asked about saving work and linked straight to it. Only the guide changed.

This was typical of the edit in one respect. I resolved inline Markdown links relative to each page, dropped fragments and counted distinct destination files. The new guide kept all 16 old destinations and added 11. The [earlier trial](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/closure/blind-navigation.md#applying-the-amended-procedure) checked first choices on questions the reviser already knew. **Ten of those eleven were already two links away.** I checked every old destination for a direct link to each addition at the parent revision. Only the note about [link-following versus search](../../theory/link-following-and-search-impose-different-metadata-requirements.md) lacked that route. This checks paths, not whether a reader would have chosen them.

### Did anyone use the shortcut?

Five of the 158 [retained connection reports](https://github.com/zby/commonplace-state/tree/086bf8e5513c492548b1c72614c8388ff3490181/current/connect) dated December 14–25 list the summary note as a kept candidate. All five list a curated guide first in Candidate origins. Three record other routes too. Only the revised guide linked directly to that note among tag pages at [publication of the December 25 batch](https://github.com/zby/commonplace/tree/2b03cdd833af5988b4387c9d80a49bf2d413f2c4/kb/tags). I checked the two reports that listed no other route:

- [Evidence-linked memory](https://github.com/zby/commonplace-state/blob/086bf8e5513c492548b1c72614c8388ff3490181/current/connect/sources/dont-just-trust-your-memory-evidence-linked-memory.connect.md) credits the guides. The [published analysis](https://github.com/zby/commonplace/blob/2b03cdd833af5988b4387c9d80a49bf2d413f2c4/kb/sources/dont-just-trust-your-memory-evidence-linked-memory.ingest.md#L39) links to the note and later proposes a comparison holding access to the original records constant.
- [Sensecape](https://github.com/zby/commonplace-state/blob/086bf8e5513c492548b1c72614c8388ff3490181/current/connect/sources/sensecape-multilevel-exploration-and-sensemaking.connect.md#L19) records reading and recommending the note. The [published analysis](https://github.com/zby/commonplace/blob/2b03cdd833af5988b4387c9d80a49bf2d413f2c4/kb/sources/sensecape-multilevel-exploration-and-sensemaking.ingest.md) has no link to it.

These are selected examples from agents looking for connections. The 158 reports include repeated work on the same sources, not 158 readers who needed a summary. The reports don't tell us whether the old guide would have failed. In fact, a case-insensitive search for `^# .*summar` in theory Markdown excluding briefs found **only the intended note** both before the guide edit and [just before publication](https://github.com/zby/commonplace/tree/b453ca9301674b43f30731a880468e8addb06667/kb/theory). If you start with *summary*, try search first. The interesting reader starts with a different concern and has yet to ask whether a summary saves work.

### Can a route change while all the links stay put?

In a [separate comparison](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/benchmark.txt#L76-L96), an investigator changed a single guide entry from *Compare runtimes* to *What does a completed step guarantee?* and rewrote its explanation to mention composing skills and what the next step receives. [Same link, same position](https://github.com/zby/commonplace/commit/fd540392c57ae71b0937b50c5317c24a73284b66). All four agents working on the same skill-composition input encountered the path in their fifth batch. [Both with the new entry opened and recommended it; neither with the old entry did](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/followup/cue-runs.json).

The wording was designed for this miss. It added matching vocabulary as well as an explanation. And both old-entry runs recommended a different useful note about who enforces the order of steps, which neither new-entry run recommended. The [reviewer](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/followup/cue-reviews.json) judged all 21 suggestions useful. Which report would help an engineer detect an unsafe handoff? The trial did not test that.

Both examples concern **an annotated index**. The second gives us a reason to try rewriting one entry before adding another link. Neither tells us to prefer a wiki over a well-maintained manual. To test that choice, find out who noticed the miss, who could publish the correction, and how many later readers reached the old entry before it changed. Count useful alternatives lost as well as the intended route gained.

### Could search reuse the guide writer’s work?

A search engine need not send readers to the guide. It can index each entry as another way to find the page it describes. I tried that on the [twelve questions](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/followup/questions.txt) from the wording trial. Here are shortened versions of all four questions for which the [answer key](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/followup/key.json) preferred the orchestration comparison. Rank 1 means the first result; the last column counts agents given the guide, not search results.

| Question | Without guide entries | With old entries | With revised entries | Readers choosing the page first, old → new |
| --- | ---: | ---: | ---: | ---: |
| 1. Does a success signal mean a file arrived? | 78 | 83 | 83 | 0/2 → 2/2 |
| 3. Reuse a script or resume a job? | 1 | 1 | 1 | 2/2 → 2/2 |
| 6. Besides control, what else can vary independently across runtimes? | 27 | 2 | 29 | 2/2 → 2/2 |
| 11. What passes from lead qualification to enrichment? | 23 | 25 | 25 | 0/2 → 2/2 |

The old entry said *vary independently*. For question 6 the entry itself matched better than any passage on the page. The revised explanation dropped those words. Keeping both entries in the search index restored second place. Across the twelve questions the preferred page was in the first five results four times without entries, six with old entries, five with revised entries and six with both. I isolated these twelve after trying both guide edits together on 28 questions. This was exploratory. The questions were written to test particular routes. Matching a phrase from an old entry is not an independent prediction.

**How to repeat.** Use the [benchmark checkout](https://github.com/zby/commonplace/tree/0c92a955e376b16673d1bfe8057ecd5da0730cad). Take all 738 Markdown files under theory and reference except `*.brief.md`. Remove inline link destinations (replace `\]\([^)]+\)` with `]`), keeping link text, metadata and headings. Split at blank lines, ignoring empty passages. For the augmented versions, add each linking line from the 33 `kb/tags/*-README.md` files as a separate passage per distinct destination on that line, removing destinations as above. Resolve paths relative to the guide without fragments. The old and revised versions differ by [one entry](https://github.com/zby/commonplace-state/blob/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/followup/cues.txt). This gives 17,070 passages without entries and 17,689 with either set.

Use SQLite 3.45.1 FTS5 with `porter unicode61`, one indexed text column. Use the original questions, not the shortened versions in the table. Remove the numbering, lowercase each question, extract distinct `[a-z]+` words and join them with OR, quoting each word. Sort by default BM25 rank, breaking ties by repo path plus `#` and the zero-based paragraph number as text. Count each file only at its first appearance. Compare with [readers 4–7](https://github.com/zby/commonplace-state/tree/2f670b62b68f630d49577a1fdc1d3978586b7540/current/discovery-benchmark/followup) per `design.txt`.

**Don't treat these as search versus browsing scores.** Search had to pick from hundreds of documents. The readers started at the right guide. Even changing the search unit matters: indexing whole files instead put the page second for question 1 without a guide. No reader reformulated a query or judged these results. [Tombros and Sanderson](../../sources/tombros-sanderson-query-biased-summaries.ingest.md#quotes) found that people judged relevance better with summaries tailored to their query than with titles and opening lines. That tests selection from results, not ranking or agent behavior.

A more informative test would give readers the same search results and compare showing the matching passage, the guide writer’s reason to visit, or both. Include a case where an older description is now misleading. A book index can keep an old term as a cross-reference to a new one. Can we retain an earlier **way of asking the question** without presenting an obsolete answer as current?

## When would a backlink make an edit unnecessary?

Suppose an investigator writes a source analysis and wants readers of an older theory note to find it. They may not have permission to change that note. If the analysis already links to the note, the site can display a return route without a second edit. How often would the proposed destination appear on that list?

I used [proposed links back to source analyses](../../types/connect-report.md#sections) as a list of places to look, not as approved edits. At a fixed revision I asked which paths existed in the Markdown, regardless of who put them there or when.

| Links present in the two files | Pairs | What a reader of the note could follow |
| --- | ---: | --- |
| Analysis links to note only | 165 | A generated backlink, if displayed |
| Both link to each other | 14 | An authored link and a possible backlink |
| Note links to analysis only | 3 | An authored link; inverting the analysis’s links misses it |
| Neither | 32 | Neither route |

The table is about one step from a particular starting page. An author could still link a new annotation to either page. The three exceptions do not prove a need for shared editing. Nor are the 165 missing links a backlog. [Connection discovery](../../instructions/cp-skill-connect/discovery.md#reverse-edge-candidates) proposes changes but cannot make them. [Applying a report](../../instructions/cp-skill-edit/SKILL.md#apply-a-connect-report-interactively) doesn't authorize editing the neighbors.

**The same analysis in two lists.** Among 741 tracked source analyses, the [Ashby record](https://github.com/zby/commonplace/blob/bcb3d43f3dbc340fa6f1ad704285c5fb84de3b5e/kb/sources/ashby-introduction-to-cybernetics-1956.ingest.md#L62-L73) is one of two linking to a note on investing in better methods and one of 283 linking to a note on what a fixed problem breakdown can miss. [Both return links were proposed](https://github.com/zby/commonplace-state/blob/086bf8e5513c492548b1c72614c8388ff3490181/current/connect/sources/ashby-introduction-to-cybernetics-1956.ingest.connect.md#L127-L134). A **Referenced by** list would include the record in both places. That says little about whether someone would pick it out of the second list. A filtered list could put the relevant passage first. The list sizes don't tell us that a manually chosen example would beat it.

**One link a list would miss.** An [editor with permission to change the older notes](https://github.com/zby/commonplace/commit/e8f73b41131a0e47446ad8ebb93e0d33e30c8742) added a qualification to a [comparison of six systems](https://github.com/zby/commonplace/blob/bcb3d43f3dbc340fa6f1ad704285c5fb84de3b5e/kb/theory/evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md#L59). The source analysis doesn't link to the comparison. But the edit put the qualification in the footer. Does someone consulting [one table row](https://github.com/zby/commonplace/blob/bcb3d43f3dbc340fa6f1ad704285c5fb84de3b5e/kb/theory/evidence/six-reported-self-improvement-paths-expose-bounded-redesign-surfaces.md#L23) ever see it? Try showing the same qualification beside the row, first as an edit and then as an attached comment. Check what conclusion the reader draws, not whether the link appears on screen.

### What the count includes

At [the state checkpoint](https://github.com/zby/commonplace-state/tree/086bf8e5513c492548b1c72614c8388ff3490181/current/connect/sources), take the 115 `*.ingest.connect.md` reports. In *Bidirectional Candidates* and *Reverse-edge Candidates*, take bullets whose first inline link resolves under `kb/theory/`. Pair that path with the report’s `source`. This yields 220 bullets in 94 reports, 217 distinct path pairs. With literal paths alone, 26 pairs lack a file. Follow [site redirects](https://github.com/zby/commonplace/blob/bcb3d43f3dbc340fa6f1ad704285c5fb84de3b5e/properdocs.yml) at the KB revision used for the count. Two former notes now share one checklist, collapsing one pair. Two paths still lack a file; exclude them. This leaves 214 pairs, one now involving a checklist outside theory.

Count inline Markdown links in each direction, resolving relative paths and redirects and ignoring fragments. For list sizes count each linking source analysis once. These are path matches, not checks that a merged page still makes the same claim or that an editor accepted the suggested reasoning. Reports can propose a return link precisely because the analysis already cites the note. Don't generalize the proportions to arbitrary pairs of pages. Neither the [backlink proposal](../../reference/proposals/backlink-surfacing.md) nor this reconstruction measures what readers saw.

## What to check on a return visit

**Proposed, not scheduled.** The next decision is whether to add a cue beside an old case, rely on search and incoming links, or put a check in a procedure people already use. Following the [use-and-outcome workshop](../use-and-outcome-records/README.md#information-efficiency-direction-to-test), look for an occasion that could change that decision. Don't start a general link audit.

### A dry run: what would a periodic count have told us?

After the December 15 guide change, I searched the [next retained reports](https://github.com/zby/commonplace-state/tree/086bf8e5513c492548b1c72614c8388ff3490181/current/connect) for `a-comparison-map-for-agent-orchestration`. Of 130 reports dated December 16–25, [one](https://github.com/zby/commonplace-state/blob/086bf8e5513c492548b1c72614c8388ff3490181/current/connect/sources/anthropic-scaling-agents.ingest.connect.md#L27) flagged the path from a guide. None listed it as a kept candidate. The reports cover only 70 distinct paths after treating `.ingest.connect.md` and `.connect.md` as one basename in each directory. **We do not know how many tasks needed that distinction.** Nor would we see a reader who got the point from the guide and went straight back to work.

A better place to look is a decision about what one step delivered to another. For example, a [proposal about passing writing instructions](https://github.com/zby/commonplace/blob/bcb3d43f3dbc340fa6f1ad704285c5fb84de3b5e/kb/reference/proposals/enforcing-write-brief-reads-before-note-edits.md#L21-L27) already distinguishes a parent reading the brief from the next writer receiving it. We can't tell from the proposal whether the guide helped. The distinction showing up without a citation is neither a failure nor credit for the guide.

### A small watch list

Take the next ordinary instance of each job below, whether or not a link is followed. Find the job from its request or decision, **before** checking citations. Keep planned exercises separate. No need to solicit new logs.

| Job | What to look for | What could change |
| --- | --- | --- |
| Someone puts two cases together without saying what would count as a third | Save the revision before a later label or rule appears. Did another investigator encounter that pair before proposing a new case? What alternative explanation did they rule out? | If later readers cannot tell why the pair matters, try a sentence about the resemblance before asking for a general rule. |
| Someone evaluates warnings or revisits the stool case | Did the investigator ask about the last feasible action? What prompted that check? Did they preserve the separate booking test? | If they already had the check, don't credit a later click. If they stopped at a correct booking answer, try the question beside the case. |
| Someone relies on one step having completed | What did they actually verify about what reached the next step? Was the problem delivery or scheduling? | If the new cue displaces the needed scheduling comparison, try showing both questions. |
| Someone corrects a conclusion others still cite | Who noticed, who could publish, which entry points still show the old answer, and did a later user act on it? | If the delay is waiting for approval, test an immediately visible annotation. If the delay is finding scattered copies, test displaying one maintained answer in several places. |
| Someone groups examples, splits a topic or rebuilds a guide | Before the change, save the names, passages or full lists available to the proposer. What was enough to show someone the first grouping? Which cases made them revise it? Which old questions still need an answer? | If a fresh draft misses routes the old guide supported, compare the two before replacing either. Try the old vocabulary in search as well as following links. |
| A repeated comparison becomes a field or a program, or someone wants to retire it | What did someone do with the result? Record the first ambiguous case, the cost of checking old records and which explanations survive a changed rule. Can the old and new methods run side by side? | If a temporary list answers the only known job, keep the setup cost in the comparison. If a silent omission changes a later decision, compare an explicit check with a more visible instruction. |

For examples of both transitions, see [trying a new organization on old material](./trying-a-new-organization-on-old-material.md).

For the first row, don't wait to select a pair until a third case makes it look prescient. A dated comparison shows what was written, not what the writer already understood. If the writer volunteers what prompted the pairing and what remains unclear, keep that with it. The [two third cases](./leads.md#two-different-third-cases) show why a retrospective count won't answer this question.

For each occasion, keep just the task and revision, starting point, first useful cue if known, decision and its check, and any extra work or missed alternative. Point to existing evidence. Use **unknown** for a missing trace. Record a deliberate non-use, a failed search or an apparently unnecessary cue as readily as a success. Count the decision once even if two reports describe it. Do not infer use from a citation or infer the cause of an error from a missing link.

**When to look:** at the next relevant task or correction. If none comes to attention, consider one short review around the end of January 2027, covering work since December 31. Check for eligible work even when no one cited these pages. If nothing qualifies, leave the question parked until a live use or a planned guide change. If a reader made a consequential mistake, replay that case with search available in all versions before adding a general rule. A replay can test a proposed repair, not tell us how often the problem occurs.
