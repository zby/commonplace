# Old links and new tags

A historical replay for [Why a wiki?](./README.md), part of [trying a new organization on old material](./trying-a-new-organization-on-old-material.md), 2026-12-31. Could someone try out a new topic index on old material without first reclassifying the whole collection? **Yes, in these cases. But sometimes the old link labels were as useful for finding candidates as the destinations were.**

## Who thought of the categories?

In September an agent [compared the self-improving systems guide with its members](https://github.com/zby/commonplace/blob/52c86613443d16c3c88b78872ec011e9c5b47d67/kb/work/tag-review/heads-f-to-t.md#L101-L116). The guide discussed how systems change themselves. The agent counted 13 titles about software factories or houses, 13 about search control and 12 about theory builders. The guide didn't use those names. The report connects the missing vocabulary to trouble the operator had finding material.

The [new guides](https://github.com/zby/commonplace/commit/59c89df415e658c136fcff4d71a6d1905767bc3d) drew on **both** the old essay and the inventory it failed to describe. The [essay](https://github.com/zby/commonplace/blob/cf9502bc1ef58682ad13556251e8070acf72d670/kb/tags/self-improving-systems-README.md) already distinguished reflection from who could make which decisions. It directly linked eight of the 16 subsequent `reflection` members but **none** of the 16 `software-factory` members. I counted distinct inline destinations against the split assignments. Searching only the guide would have been a poor way to invent its replacement. A list of tagged titles, without any links in the prose, would also have exposed the missing groups.

The [maintenance review](https://github.com/zby/commonplace/blob/52c86613443d16c3c88b78872ec011e9c5b47d67/kb/work/tag-review/heads-f-to-t.md#L15-L35) proposed five groups by naming each and giving examples. It provisionally put three notes together under freshness and staleness. The [adopted list](https://github.com/zby/commonplace/blob/48bb25ffee9fac1838207215a3c07faab0cff071/kb/work/tag-review/kb-maintenance-split.md) put the two about review freshness under `review-system` and the one about stale links under `curation`. The first usable proposal needed neither agreement on the final groups nor a field for each one. The list itself used paths, not clickable links.

## Could the new guides help classify old source reports?

That is a different job. The September editors assigned tags to existing members of two broad topics. In December other agents [reviewed 523 previously untagged source reports](https://github.com/zby/commonplace-state/blob/086bf8e5513c492548b1c72614c8388ff3490181/current/source-tag-backfill/plan.txt). This gives us later judgments to compare with candidate lists made from what was available in September. The **indexes** were new; some concepts were familiar enough to have definitions and reading instructions already. This is not a test of anticipating a concept nobody had thought of.

Take the first existing member linked from a new guide. Find old reports that refer to that one page. No need yet to tag the reports or even read the rest of the guide.

- **Theory builder.** Of 405 eligible reports, 74 pointed to the old definition. Of those, 55 later got the tag. Searching the visible text for `theory builder` or `theory-builder` returned **exactly the same 74**. Removing Markdown links *including their labels* left 34 matches, 28 later assigned. In 40 reports the label supplied the only match. Don't credit the destination for those words. Don't assume the words would have been written without the link, either.
- **A simpler index already existed.** All 74 carried `learning_claims: true`. That field alone selected 81 reports, including 56 later assigned. The [old instructions](https://github.com/zby/commonplace/blob/cf9502bc1ef58682ad13556251e8070acf72d670/kb/instructions/assess-learning-claims-during-ingest.md#L16-L52) specifically called for comparison with that definition. This was not spontaneous convergence on a page. For 67 of the 74 the first link was in the dedicated assessment section.
- **Improvement loop.** The old page on how proposals are generated, selected and retained led back to 31 reports, 25 later assigned. Searching for the new name `improvement loop` found 24, 21 later assigned. The older phrase `proposal selection` found 38, including all 31 referrers and 29 later assigned. Hyphens count as spaces here. Someone who already knew the old term could search it. Someone starting with the new guide could learn the old term from the [first paragraph](https://github.com/zby/commonplace/blob/59c89df415e658c136fcff4d71a6d1905767bc3d/kb/tags/improvement-loop-README.md#L9).
- **Software factory.** No report in the pool linked to the first member. A zero here says nothing about whether the category is worthwhile. Twelve old reports already carried the tag by December and so were **outside** this audit.

## What if we use the whole group?

For each new tag, take every old report linking to **any** of its founding members. Compare with the same number of reports most similar in wording to the entire new guide. Count agreements with later direct assignments, not automatic parent tags. Each row has its own inspection limit, equal to the size of the link list. That lets us compare methods within rows, not compare how easy different topics are. No reader ran these searches in the original work as far as I know.

| September group | Later assignments | Reports per list | Found by links | Found by text | Found by both |
| --- | ---: | ---: | ---: | ---: | ---: |
| Review system | 1 | 5 | 0 | 1 | 0 |
| Claims and grounding | 10 | 6 | 2 | 1 | 1 |
| Curation | 9 | 18 | 8 | 6 | 6 |
| Theory builder | 65 | 114 | 60 | 54 | 50 |
| Software factory | 1 | 8 | 1 | 1 | 1 |
| Improvement loop | 75 | 83 | 49 | 49 | 35 |
| Reflection | 36 | 42 | 20 | 20 | 16 |
| Warranted autonomy | 33 | 33 | 9 | 9 | 6 |
| Continual learning | 40 | 216 | 35 | 37 | 33 |

I looked at the maintenance split first, then repeated the comparison on all six groups from the other split. **The two 49s are the interesting result.** For improvement loops, each method found 14 assignments the other missed. Inspecting the union would cost 117 reports, not 83. As a follow-up I alternated the lists, starting with the link list ordered by text similarity, skipping repeats. At 83 it found 52. This didn't always help: for theory builders it found 58 against 60 by links alone.

Across the six groups the two methods found 174 and 170 of 250 assignments in 496 report–topic inspections each; 141 assignments were common to both. Alternating found 180. Ranking by similarity to the closest founding member instead of the guide found 154; averaging similarity over the members found 168. These differences don't warrant a ranking policy. The budget was chosen by one method, inspecting two reports need not cost the same, and the later editors could see the old prose and links. Their judgments are not independent truth. Nor was the meaning fixed: [continual learning broadened in November](https://github.com/zby/commonplace/commit/bfe8a36671e72d73b24043905f02cc4b6cd4ca97).

**A pair worth reading instead of counting.** [Chapter 1](https://github.com/zby/commonplace/blob/c7d0f7b2be6c00640ff445a1ecec023318915382/kb/sources/01-what-did-ilya-see.ingest.md#L30) and [chapter 4](https://github.com/zby/commonplace/blob/c7d0f7b2be6c00640ff445a1ecec023318915382/kb/sources/04-deep-learning-accelerates.ingest.md#L30) both say “curation as orientation” and link to the same note. The first uses selection and omission in a reading list as its main example. The second draws a passing parallel with making an explanation easier to navigate. Only the first got `curation` in December. Neither the edge nor its label makes that decision. The surrounding argument gives a later editor something to judge.

## Recount and limits

- Use the main repository immediately **before** `48bb25ffe` and `59c89df41` respectively for the report bodies and their links. Take each new tag's founding members from the changed Markdown files carrying it **at** the split. Counts in table order: 15, 12, 14; 26, 16, 16, 16, 14, 19. Use the new `<tag>-README.md` for the guide. Resolve inline relative Markdown destinations against the referring path, ignoring fragments and queries, counting each destination once. First member means first inline destination in that set, not first alphabetically.
- Intersect the earlier `kb/sources/*.ingest.md` paths with the keys in [the December decisions](https://github.com/zby/commonplace-state/blob/086bf8e5513c492548b1c72614c8388ff3490181/current/source-tag-backfill/assignments.json). This leaves 407 of 490 and 405 of 488 respectively. No rename matching. Use `direct`, not `all_tags`. The latter matched the published tags on all 523 paths at `ef8684635`. Exclusion of previously tagged reports, later edits to reports and changed topic boundaries all limit the comparison.
- Literal checks: case insensitive, whole phrases, one space or hyphen between words, singular, no YAML or Markdown destinations. For the deletion check strip single-line inline links including labels. That is a diagnostic of where the words occur, **not** a simulation of writing without links.
- Similarity: for each topic fit one vocabulary to those report bodies, the new guide body and the pre-split bodies of its founding members. Remove YAML and inline destinations but keep labels. Lowercase, take runs of at least three ASCII letters. For a word occurring `f` times in a document and in `d` of `N` documents, weight it by `(1 + ln f) × ln((1 + N)/(1 + d))`; absent words get zero. Rank by cosine similarity, breaking ties by ascending path. This tests one inexpensive word comparison, not semantic search or the best queries a reader could invent.

The next stronger case would start **before a topic has either a name or an exemplar everyone is told to consult**. Save the first pair and its reason, then see whether a second investigator uses it to find a third case or redraw the boundary. The [two different third cases](./leads.md#two-different-third-cases) show why a retrospective match won't suffice.
