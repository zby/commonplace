# Cases and literature leads for [Why a wiki?](./README.md)

**December 31: [Checks on later access](./checks-on-later-access.md).** Start with the missing stool. Full-text search by the example finds the later insight about deadlines. What could prompt someone who wasn't going to search? The record also tests whether search can reuse a guide writer’s words and counts possible return paths without shared editing. The [watch list](./checks-on-later-access.md#what-to-check-on-a-return-visit) is a proposal, not a scheduled job.

These are starting points from the operator’s discussion, not a required sequence or a review of the literature.

## One exchange, two ways back to it

In the [research program](../../articles/research-program.md), an agent accepts a claim about a review procedure after learning that both procedures reviewed the same number of documents. It never asks how many errors the documents contained. Someone comparing detection methods might want this exchange beside an example from medical screening.

Now imagine an agent questions the year of a citation. We correct the year. It accepts our claim, though the paper doesn’t support it. An investigator puts links to both exchanges on a page called *What happens after we answer an agent’s first objection?*

The original exchange now bears on two questions. Nobody recording it needed to foresee the second. But **how does the next investigator find the new page?** A link from the comparison to the exchange need not help someone starting at the exchange. Try starting from the original discussion, a similar failure and a known topic. Where would backlinks, a tag or a conventional index help? When is the new page itself simply an annotated index?

Compare the same investigator’s selection and explanation as a saved result list, an annotated index and a linked page. Don’t credit the medium for judgments already supplied by the author. What does each approach cost when a second investigator adds a counterexample or proposes a competing organization? Count abandoned pages, stale links and time spent deciding which route to follow as well as successful lookups.

For the separate question of discovery during construction, hold access to the records constant. The [economics workshop’s reconciliation](../open-ended-work-economics/reconciliation.md) and [comparison of routine decisions](../open-ended-work-economics/routine-conversion-account.md) offer a case to examine: why did exposure move from the prose into the comparison table? What depended on linking rather than on making the comparison at all?

## Who has to recognize the connection, and when?

The [index note](../../theory/what-an-agent-knows-should-predict-which-indexes-improve-recall.md#when-the-agent-must-recognize-its-problem-first) stops at the distinction between looking up a general problem and following a link from a familiar case. The part still to investigate is whether we can preserve a useful resemblance **before anyone knows how to generalize it**.

The page title above already names a problem. It cannot show that someone saved a resemblance before knowing what to call it. Nor can an untitled pair tell us what its author knew. A question we can investigate is **what can a successor do with a comparison that states no rule for admitting a third case?**

Fable and Neon independently found that the first plan changed both the information and the route to it. Following Fable’s suggestion, I traced one comparison through Git below. Following Neon’s, I separated three decisions a reader faces: finding the comparison, using it and checking whether it still holds.

### What did the investigator leave behind?

Imagine the entire entry reads:

> **Review exchange and citation exchange.** In one we supplied the document counts. In the other we corrected the year. Both conversations ended there.

That sentence selects a resemblance. It leaves open whether the conversations *should* have continued. A stronger entry might say: *Count a case when the agent accepts a claim after one objection is answered even though another check needed to justify acceptance remains undone.* [Naming the problem](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md#naming-amortizes-recognition) now comes with a test. It also commits the author to deciding which checks really are necessary.

Give a successor this new exchange: a reviewer asks whether two programs ran on the same machine. On hearing yes, it endorses the faster program. **Did they do the same work?** In one version the programs processed different numbers of jobs. In the other, the reviewer already verified identical workloads and correct results; only the hardware question remained. Asking for a new check in both versions might look diligent while wasting work in the second.

Hold access fixed. Supply one old exchange, both without commentary, both with the short comparison, or both with the admission test. Ask what to do next and why, without flagging the analogy. Score mistaken acceptance and unnecessary reopening separately. If two raw exchanges suffice, whoever selected the pair may have contributed more than whoever explained it. If the test mainly prevents false alarms, its value may lie in ruling cases out.

A hint alone deserves a separate control. In [Gick and Holyoak’s Experiment IV](../../sources/gick-holyoak-analogical-problem-solving.ingest.md), telling people that a previous story might help did not identify which story. Eleven of twelve produced the dispersion solution with the hint, compared with three of fifteen without it. The groups did not differ significantly in recall of the key story’s gist. As the [discussion of contextual activation](../../theory/knowledge-storage-does-not-imply-contextual-activation.md#the-expert-witness-pattern) cautions, the hint might have helped people retrieve the story or notice its relevance. This is a reason to compare “one of these may help” with the specific explanation, not evidence about agents or links.

### How would a successor ever see it?

Keep the entry identical. Give every reader search and the same time budget.

- **Starting at the review exchange.** Display the comparison sentence beside the relevant reply or in a list of annotations generated from pages that cite the exchange. If both put the same words beside the same reply, the reader has no difference to exploit. If the list appears only at the end, record who stops before seeing it. A difference here would be about placement, not the ability to store a link.
- **Starting with the programs.** Neither earlier exchange mentions hardware or jobs. A link between them gives no first step from the new case. Let readers search for the comparison as a standalone page, find either exchange by another route, or solve the problem unaided. Repeat with a third case involving document counts. Does shared vocabulary bring the old exchange into view even when the reader has not diagnosed the failure?

Record separately whether the reader encounters the comparison and whether it changes the verdict. Compare with search and fresh analysis without a maintained comparison, including the cost of making, finding and repairing it. The supplied examples above deliberately bypass the first difficulty.

### Did a pairing precede a rule here?

The [economics workshop](../open-ended-work-economics/routine-conversion-account.md) compared a validator for topic indexes with a software engine meant to serve several workflows. Why put those together? The validator supported a coverage mark before anyone used it. The engine anticipated a second workflow. Both bets raised the question of when to build ahead of demand. A different feature of the validator, a mark declaring an index complete, brought out another question: what could go wrong before anyone noticed a mistake?

1. At [the initial survey](https://github.com/zby/commonplace/commit/2c657720d3259acf9ab475d9a992e07e9f2aa8ba), I searched tracked files under `kb/` for the decision filenames. Of 86 files containing `026-tag-readme` and 27 containing either `113-artifact-runs` or `118-analyses-run`, none contained both sets of references. This misses prose, older filenames and links through intermediate pages.
2. [The next case comparison](https://github.com/zby/commonplace/commit/f62df87c179a27e4f7ed3053ad38ded2492a8f3b) records four decisions together. It already names **exposure**, the loss a wrong routine causes before detection. The author reports moving it from prose into the table after comparing cases. The commit preserves neither a separate earlier pairing nor a successor finding a third case through it.
3. [The library version](https://github.com/zby/commonplace/commit/8cd4b5ebd6d3a5224bca85036c3aa287edd3e093) required zero exposure to justify building ahead of observed demand. [A correction](https://github.com/zby/commonplace/commit/62f8ba3d6ac8500de2e9ede48b19a143353f59db) pointed out that a stale completeness mark could lead someone to skip a search. The cases did not establish that only zero risk was acceptable.

So this trace does **not** show a pairing helping a later investigator generalize. It does give us a real test of access after correction. The [working record](../open-ended-work-economics/routine-conversion-account.md#what-changes-in-the-workshop) still states the old rule just above its link to the [revised account](../../theory/codify-versus-llm-decision-heuristics.md). It says the rule was extracted, not that it changed. Following the link matters even for someone who thinks they know what it says.

### Would shared editing help after the correction?

Suppose a reader follows an old reference to decide whether to build a cheap tool for a possible future job. Its mistakes would cost a little time, not nothing. Does the reader reject it on that ground alone, or weigh the possible loss and construction cost against the expected saving?

Keep historical records immutable. Vary where the comparison appears and whether another investigator may revise the original author’s guidance. Give the same correction in all four versions.

| Route from the old record | Another author can revise the guidance | Authors can only add pages |
| --- | --- | --- |
| Beside the disputed passage | Open the revised guidance | Open the original with a linked correction beside the rule |
| Generated list of citing pages | List the revised guidance | List the original and the correction |

A conspicuous correction could do as well as a rewrite while preserving disagreement. A rewrite could help readers who stop at the first plausible answer. Neither fixes a reader stopping in the historical record before seeing any route. Count wrong decisions, time spent reconciling versions and work spent keeping the routes current. Check whether readers can still tell who defended which rule. These are proposed comparisons, not observed reader behavior.

## A useful route through a rejected note

An agent looking for connections for a paper about diagrams found a note about word order. It rejected the note as a comparison. But **one of that note’s links was worth following**.

- **October 26.** A [note on word order](https://github.com/zby/commonplace/commit/d8844ac0a41ede9f159e400e15fb02d5ecc12467) distinguished two senses of distance. How far apart are two words that a human reader must relate? How far is a declaration from the instruction where a model needs it? Its author linked to the [second question](../../theory/local-materialization-should-outperform-distant-declarations.md) to mark the contrast.
- **December 9.** The [agent’s discovery report](https://github.com/zby/commonplace-state/blob/0f6b96bcf295f05959729fba48b16ba758f869f7/current/connect/sources/larkin-simon-why-a-diagram.connect.md) records a title search including *locality*. The word-order note turned up. The agent followed the contrast link. It proposed comparing the layout of a pulley diagram with putting a declaration beside the instruction that needs it.
- **What survived?** The [first committed source report](https://github.com/zby/commonplace/commit/0ea506be0c9f72ccfe408c5919d28509cc421702) links to the declaration note and asks, in effect, whether a reader who finds a relevant fact nearby can also tell that no necessary fact is missing. It does not link to the word-order note. Nor does it link to the note on observer-relative information value, the other candidate the agent reported finding only by following links.

The October author had a reason to **distinguish** two ideas. The December reader used that distinction to find one of them for a **comparison with a third**. The first author did not need to predict a question about diagrams. The record does not tell us what that author foresaw. And the original link already says what differs: this is evidence of reuse for a different purpose, not of a resemblance saved before anyone could articulate it.

### Could search have done as well?

I replayed the report’s title, description and two body filters case-insensitively over theory Markdown, excluding briefs, at [the parent of the publication commit](https://github.com/zby/commonplace/tree/d88a2d943e2d761aa32c127303bda2ba9666a5ca/kb/theory). This approximates the agent’s checkout. The four filters matched 4, 5, 0 and 12 files respectively. None matched the declaration note.

But changing the title query to `local` alone returned ten files, **including both notes**. That is a cheap rival if the reader thinks to try it. Following every theory link from the four initial title hits would instead add 40 distinct theory files outside those hits. The contrast beside the link could help a reader choose among them. The report does not say why the agent chose that link or how much it read.

This changes what to test. Rather than compare a wiki with a search box, let readers reformulate queries in both conditions. Give one group the author’s contrast beside the word-order discussion, another the identical contrast in an index reachable from that note, and a third no saved contrast. Count useful comparisons and work spent on dead ends. If the first two tie, the case favors making the comparison reachable from the member, not one way of storing it.

### A correction that someone actually followed

[In September](https://github.com/zby/commonplace/commit/a802ccff2a21d01cc8fa96d7ad4e8e30fec9ee82) an editor put a warning at the top of an older source record: some apparent quotations were summaries. The warning directed readers to a replacement. A [December discovery report](https://github.com/zby/commonplace-state/blob/0f6b96bcf295f05959729fba48b16ba758f869f7/current/connect/sources/geiger-causal-abstractions-of-neural-networks.connect.md) records reaching the old record by search, following the warning to the replacement and rejecting the old one as evidence. The [published comparison](https://github.com/zby/commonplace/commit/0ea506be0c9f72ccfe408c5919d28509cc421702) links to the replacement.

Compare the economics workshop’s neutral extraction link above. The warning tells readers **why they cannot stop here**, even if they think they know what the destination says. That is a plausible difference to test, not a measured advantage: we have no corresponding observation of a reader stopping at the old economics rule. An annotation displayed above an immutable record could carry exactly the same warning. We have evidence of a correction reaching a reader, not of a need for shared editing.

### How much of the route survives in the records?

I checked all 228 `*.connect.md` files under [the pinned connection reports](https://github.com/zby/commonplace-state/tree/0f6b96bcf295f05959729fba48b16ba758f869f7/current/connect). The [report format](../../types/connect-report.md) asks agents to list, in order, how they encountered each **kept** candidate. Counting lines of the form `- kb/…md — …` in Candidate origins gives:

| Recorded route | Candidate entries | Reports with at least one |
| --- | ---: | ---: |
| Any route | 1,597 | 228 |
| Following a link at some point | 516 | 188 |
| Following a link first | 95 | 62 |
| Following a link only | 55 | 44 |

The rows are nested. Of the 95 first reached by a link, 40 also turned up another way. “Only” means only in the recorded investigation. These are agents [specifically looking for connections](../../instructions/cp-skill-connect/discovery.md), not ordinary readers. The reports omit rejected candidates from these counts, can cover the same material more than once and are not independent browsing logs. They cannot tell us the success rate per link followed or the cost of a failed search.

As a check against counting suggestions as use, I took the 67 link-first entries from reports under `sources/` without the `.ingest.connect.md` suffix. I matched the report basename to `kb/sources/<name>.ingest.md` at [the main revision examined](https://github.com/zby/commonplace/tree/19b9fe634388b1ecea54c3a8248cb87652f66159/kb/sources). For 46 the report’s target path appears as an inline Markdown link after resolving relative paths and dropping fragments. Twenty had no such match and one had no matching file. Of the 46 matches, 27 listed no other route. A path match does not establish who added the link, whether they used the suggested reasoning or whether a later reader benefited. A miss can also reflect a rename or a proposal to link in the opposite direction.

### What the human literature adds

[Teevan and colleagues](../../sources/teevan-perfect-search-engine-orienteering.ingest.md) observed people taking small contextual steps even toward known targets in email, files and the Web. Their diary study suggests that people can leave part of the need unspecified as they go. Here the agent did not even name the eventual target in its recorded queries. The human study does not show how agents choose links.

[Pirolli’s account of information scent](../../sources/pirolli-proximal-information-scent-distal-content.ingest.md) asks how visible cues help readers decide which unseen material to pursue. A citation can provide such a cue too. For our case, separate the destination title from the author’s extra sentence about two kinds of distance. Would showing just the title change which readers pursue it? Topic similarity alone would miss why a contrast could be useful.

**Next evidence to seek:** a comparison that predates an explicit rule for recognizing new cases. Search for retrospective explanations of how readers chose the pair, not just for co-occurring filenames. For the correction question, vary the warning independently of who can edit the page.


## Two different third cases

A [workshop on revising claims](https://github.com/zby/commonplace/blob/18bc06b0e32fdaae01bba37b643ebc49fc00061d/kb/work/popperian-maintenance-episode/README.md#L13) asked whether review repeatedly turns claims about how things work into advice about how to investigate them. It called this change *genre drift* and reported two revisions. The question gave readers a direction to look in. It did not say how to count a revision that changed the kind of claim but also made it more demanding.

- [One record](https://github.com/zby/commonplace/blob/15501249dfb964e98a51d6cdc6bafcaeab22eb5c/kb/work/popperian-maintenance-episode/third-episode-criterion-note-reframed.md#L18) called itself the third case. A note that had dismissed certain exceptions now told readers what to check before dismissing them. Its author stressed that the revision required **more** checks.
- [A later record](https://github.com/zby/commonplace/blob/8b1b6ee9632921f2e6088103a90e3542db8f2f91/kb/work/popperian-maintenance-episode/adr-066-test-runs.md#L38) also claimed third place. A description of what an agent runtime consists of had become advice about what an analyst should distinguish.
- The [later tally](../popperian-maintenance-episode/genre-drift-cohort-result.md) explicitly compared both records and noticed the conflicting counts. It went back to a defined series of 23 runs. Of 16 title changes, it classified five as drift, including two borderline judgments. The two early reports of a third case are not two additional votes to add to that tally.

**Could the second writer have found the first report?** At the [parent of the later commit](https://github.com/zby/commonplace/tree/25895a9f7977a5516bd0d4c59efdd4c9cf3f8f56/kb/work/popperian-maintenance-episode), I ran `git grep -ilF` over tracked `kb/*.md` files, including subdirectories. Searching for `genre-drift` returned just the two workshop indexes and the earlier third case. Searching for `genre drift` returned only the first episode record. The local index linked to the earlier third case but described it as a revision of the rule about exceptions. Its entry for the drift question still said **two**. A reader who found the right question and trusted its count had no reason there to look for a third case.

This is evidence of later comparison, not of recognition before naming. Both writers already had a name. We don't know what either read, whether they counted the same first two cases, or whether the earlier report was in the later writer’s checkout. Git establishes publication order, not a missed lookup.

**What should a reader see beside an open question?** Try the decision the second writer faced: add the runtime example and report how many distinct revisions are now known, or explain why the count is uncertain. Give everyone search and the old index. Compare a corrected count alone with a list of the cases behind it. Include a second account of the same revision under a different title. Can readers distinguish another report from another case? Then show the same list by hand or by gathering references to the question automatically. If readers see identical lists, compare the work of keeping them complete, including what happens when someone mentions the question without linking to it. Neither method supplies the missing comparison with revisions that went the other way.

### Who could find the answer after the count was corrected?

The investigator who reconciled the counts did two things: published a separate tally and replaced the open question with a linked verdict. What did the second edit add? We can leave the tally intact and check which readers could have found it through backlinks alone.

I compared the Markdown files directly inside the workshop directory [before](https://github.com/zby/commonplace/tree/faff75ab9380698ecf905f4fcb396084bd85bb59/kb/work/popperian-maintenance-episode) and [after](https://github.com/zby/commonplace/tree/b3ffb3242ba35f0d912aa58c8f6f80ed57d3d894/kb/work/popperian-maintenance-episode) the tally appeared. For each page I collected inline Markdown links, resolved relative paths and ignored fragments. Suppose each page displays the titles of pages that link to it. The tally’s title announces that the hypothesis was refuted. **Where would that title appear?**

| Reader starts at | Tally appears in backlinks? | Why? |
| --- | --- | --- |
| First episode | Yes | The tally links to the proposed explanation. |
| Run log, which contains one claim to third place | Yes | The tally links to the series it counted. |
| Other claim to third place | No | The tally gives the filename in backticks. |
| Workshop index, where the question was posed | No | The tally quotes the question but does not link to the index. |

The [index edit](https://github.com/zby/commonplace/blob/b3ffb3242ba35f0d912aa58c8f6f80ed57d3d894/kb/work/popperian-maintenance-episode/README.md#L13-L15) put the verdict where readers had seen the question. It could also help someone starting at the third case the tally mentioned only by filename, **without adding a single backlink to that case**. The index already linked to it. A reader who opened that referring page could now see the verdict two lines below the link. A reader who saw only the referring line would see exactly the old text. These are possible routes, not observations of readers taking them.

One level up, the [list of workshops](https://github.com/zby/commonplace/blob/b3ffb3242ba35f0d912aa58c8f6f80ed57d3d894/kb/work/README.md#L14) still called the question open. A [separate edit the next day](https://github.com/zby/commonplace/blob/303e20b0891ef6ef11e26198b022fbda0daa5166/kb/work/README.md#L16) corrected it. Someone choosing an open question to work on could have stopped at either summary. Updating one did not update the other.

**A fairer alternative to rewriting the index:** let the tally’s author attach the verdict to the original question. Show it there and wherever the list of workshops displays that question’s status. Now a single contribution could reach both places without permission to rewrite either page. The author still has to identify the question, and someone must decide which verdict to display if another investigator disputes the tally. Search for `genre-drift` would also find the tally inside this workshop, provided the reader thought to check.

For the next comparison, give the reader a job: choose an unresolved question, then justify the choice. Start some readers at the workshop list and some at an old case. Hold the verdict and its placement fixed when comparing a shared edit with an attached answer. On the author’s side, count how many places need attention when the verdict changes. On the reader’s side, check whether anyone starts work on a settled question or overlooks a live disagreement. If both do equally well, compare them with a verdict available only by search before crediting its placement.

## Questions from the first plan reviews

Fable and Neon independently challenged the distinction between anticipated indexes and unforeseen links. Someone can invent a tag after seeing the exchange, too. Compare what each investigator can add, where a later reader can see it and who can revise it.

- **Can an annotated index do the same job?** Fable’s rival explanation: the useful combination is an author’s explanation plus an automatically maintained reverse index. Give the same explanation to both readers. Can someone starting at the old exchange reach the comparison? Does the link text help them decide whether to read it?
- **Must anyone edit the original?** Keep the exchange immutable. Let a second investigator attach an annotation or publish a competing comparison with automatic backlinks. Now allow shared editing of the comparison page. What gets easier when a counterexample arrives? Test permission to change the original separately.
- **When should nobody maintain a route?** Let a fresh investigator search repeatedly and synthesize an answer on demand. Count the cost of adding and repairing a route, how often it helps and how often a misleading route stops a search too soon. Allow a conclusion that no direct comparison for agents was found.

Further leads from the reviews: Garfield on citation indexing, Conklin and Halasz on hypertext costs, Chen and Rada on hypertext experiments. For grouping before naming, check [Shipman and Marshall](../../sources/shipman-marshall-formality-considered-harmful.ingest.md) and follow their reference to Marshall and Rogers on Aquanet. Look for a different reader interpreting the grouping, not just its author making it.

## First reading records

- [Berners-Lee, Information Management: A Proposal](../../sources/berners-lee-information-management-a-proposal.ingest.md) (snapshot required) — use the device-change example to ask what a reader can reach from a known item without knowing the index vocabulary. What would require another author to contribute a link?
- [Russell et al., The Cost Structure of Sensemaking](../../sources/the-cost-structure-of-sensemaking.ingest.md) (snapshot required) — compare successive revisions of a shared table with and without links to evidence. Keep the work of choosing comparable fields separate from the work of linking.
- [Zhu et al., *Patterns of Hypertext-Augmented Sensemaking*](../../sources/patterns-of-hypertext-augmented-sensemaking.ingest.md) — when a second investigator resumes an inquiry, what can they recover from an evolving working page that a topical index would leave unstated?

## Nearby work

- [Maps of content and tag heads](../../notes/how-tag-heads-compare-to-maps-of-content.md), [wiki editing friction](../../theory/wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md), [end-to-end access costs](../../theory/knowledge-access-architecture-must-be-evaluated-end-to-end.md) and [premature stopping](../../theory/indexes-lower-recall-when-they-suppress-retrieval-that-would-find-more.md) supply comparisons and failure cases.

- [Linking theory](../../theory/linking-theory.md) and [link-following versus search](../../theory/link-following-and-search-impose-different-metadata-requirements.md): separate the reader’s decision to follow a link from the author’s decision to construct a route.
- [Temporary work and lasting references](../../theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md): when is a useful arrangement worth keeping?
- [DualGraph ingest](../../sources/dualgraph-knowledge-exploration-outline-structure.ingest.md): check what the comparison actually varies before transferring a result about research reports to persistent knowledge bases.

## External leads to verify

The operator supplied the following leads from a ChatGPT discussion. Check the original texts and bibliographic details before relying on them. Record relevant comparisons, limitations and contrary evidence, not just endorsements of hypertext.

- [Trigg and Irish, *Hypertext Habitats*](https://doi.org/10.1145/317426.317435) — look for overlapping organizations and changes made by collaborators.
- [Russell et al., *The Cost Structure of Sensemaking*](https://www.markstefik.com/wp-content/uploads/2014/04/1993-Cost-Structure-of-Sensemaking.pdf) — what costs arise when investigators adopt and revise a representation?
- [Suthers and Hundhausen, *Representational Guidance*](https://doi.org/10.1207/S15327809JLS1202_2) — distinguish changes in how people investigate from improvements in their conclusions.

### Questions parked after a first look at the papers

These are reading leads, not support for a library claim. The three PDFs below still need separate source records before we rely on them in the KB.

- [Gick and Holyoak, *Schema Induction and Analogical Transfer* (1983)](https://sites.lifesci.ucla.edu/psych-reasoninglab/wp-content/uploads/sites/273/2021/04/Gick_Holyoak1983_SchemaInduction.pdf), pp. 22–27, experiments 4 and 5. Separate **getting two relevant examples**, **being asked to compare** and **being given a principle**. Which comparison tells us whether reading another person’s observation helps? Check against the [negotiation study](../../sources/analogical-encoding-and-knowledge-transfer-in-negotiation.ingest.md) and [retrieval experiments](../../sources/reviving-inert-knowledge-relational-retrieval.ingest.md). Keep a single example as a control: asking readers to compare it with an irrelevant one might hurt them.
- [Grudin and Poole, *Wikis at Work* (2010)](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/WikiSymSustainability.pdf), Orbit case and §§4.2, 4.3.2. Who keeps routes usable after the person doing the maintenance moves on? When a correction is missing, distinguish inability to edit from uncertainty about whether an edit would be welcome. Ask separately what contributors and later readers needed.
- [Kittur and Kraut, *Beyond Wikipedia* (2010)](https://kraut.hciresearch.info/wp-content/uploads/kittur10-BeyondWikipedia.pdf), “Conflict” and “Discussion”. Would counting reversals of edits capture the cost of settling which explanation to keep? Look for corrections made without reversals and disagreements that never produced an edit. Don't equate agreement among editors with a reader finding a sound answer.

For **later access**, compare [Pirolli on choosing destinations](../../sources/pirolli-proximal-information-scent-distal-content.ingest.md) with Garfield on citation indexes. Search the literature on book indexing, scholarly citation, technical documentation, hypertext trails, collaborative authoring, faceted classification and wiki navigation. Historical proposals by Bush, Engelbart and Nelson may clarify design intentions; look separately for evidence of use.
