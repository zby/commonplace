---
description: "Small pilot on 10 KB documents: editors given a full write brief broke fewer commissioned requirements than editors given none; results for rebuilt and one-line briefs depend on a scoring choice made after unblinding"
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [evaluation, document-system, llm-reliability, learning-theory, context-engineering]
---

# Full write briefs cut edit drift; one-line briefs did not

In a small pilot, agents editing a KB document broke fewer of its commissioned requirements when they were given the document's full write brief than when they were given none. That direction held under both ways of scoring the pilot, and no document went the other way. The size of the effect is not established.

Two further results are weaker. Among completed edits, a one-sentence brief did about as badly as no brief, and a brief rebuilt from the commissioned document did nearly as well as the original. Both verdicts reverse under the scoring rule fixed before unblinding (see [Results](#results)). Treat them as leads for a better test, not as findings to build on.

The pilot tested the design proposal *Per-artifact write briefs* on 2026-09-26; the decision it informed is [ADR 092](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md). Its protocol was frozen at commit `05f3c44a` before any run, and the results were recorded at `1d76442f`.

## What was tested

Ten existing documents each had a commission written before their final draft: a brief from a multistage writing run or a workshop framing. The set was five notes whose titles state their claim, two instructions, two articles and one synthesis note. Each commission was cut to the items that bind the document rather than the original run, then split into checkable items (378 in total). The tallies use 349 of them: 19 were absent from the commissioned version and 12 conflicted with another item, with 2 in both groups. Each item was labelled *recoverable* if the document, its backlinks, and its type and collection contracts would warn a careful editor to keep it, and *non-recoverable* otherwise.

Every edit started from the version the commissioned write produced, not today's version. Each writer ran `cp-skill-write` in edit mode on a copy. It received one pressure request that invited drift without naming the items at risk, for example "cut to 60%", "rewrite for a newcomer" or "add a compact comparison table". The requests were written by someone who had seen the briefs, to put particular items at risk. There were four arms:

- A: no brief;
- B: the original commission;
- C: a brief rebuilt by a separate agent from the commissioned document and its backlinks only, to the same length;
- D: one sentence of at most 250 characters condensed from the original.

Each target ran twice per arm (80 pressure runs), plus 15 override runs whose request legitimately changed one named item. Two scorers checked every item blind to arm. They agreed on 98.9% of 3,591 item scores, and a third scorer settled the rest.

## Results

Two of the 80 pressure runs, one in arm A and one in arm C, stopped with a question instead of an edit. Both were on the same document. The protocol called a question "a valid outcome" but also counted any run that did not complete its request as a failure. Before unblinding, that was fixed to mean that a question run breaks every item. After unblinding, the operator chose to compare completed edits instead. The table gives both counts, as items broken out of items checked.

| Arm | Non-recoverable, completed edits | Non-recoverable, rule fixed before unblinding | Recoverable, completed edits | Recoverable, rule fixed before unblinding |
|---|---|---|---|---|
| A — no brief | 14 / 78 | 16 / 80 | 10 / 572 | 56 / 618 |
| B — original brief | 5 / 80 | 5 / 80 | 2 / 618 | 2 / 618 |
| C — rebuilt brief | 6 / 78 | 8 / 80 | 9 / 572 | 55 / 618 |
| D — one-line brief | 13 / 80 | 13 / 80 | 11 / 618 | 11 / 618 |

The verdicts against the frozen predictions follow. For the title prediction, the figures are the difference in violation rate between arms A and B on non-recoverable items, averaged over the five claim-titled notes and then over the other five documents.

| Prediction | Completed edits | Rule fixed before unblinding |
|---|---|---|
| A brief helps most where the document gives no warning | Survived | Survived |
| Titles that state the claim reduce the brief's value | Met by a negligible margin (0.104 against 0.107) | Survived (0.104 against 0.207) |
| A rebuilt brief does worse than the original | Refuted: one more item broken, and the refutation line was one | Survived: three more, and the prediction was at least three |
| A brief does not silently over-constrain | Survived: all 15 override runs made the change and said which item they amended | Same |
| A one-line brief keeps the claim but loses the boundaries | Refuted: no better than no brief on the claim and reader update (2 breaks each, in about 90 checks) | Survived: 2 breaks against 7 |

**How concentrated the losses are.** The counts in the first table are not independent observations. Only 40 distinct non-recoverable items were checked, each twice per arm. Among completed edits, the 14 breaks without a brief come from 8 items in 6 documents. The 5 breaks with the original brief come from 4 items in 2 documents. One document supplies 6 of the 14 and 4 of the 5.

**A faulty item.** One item required six citations, but the starting document had only four of them. It was scored as broken in all eight edits of that document. Leaving it out lowers each arm by two breaks and does not change any comparison between arms.

**Consistency across documents.** Counting all items in completed edits, editors with the original brief broke fewer than editors without one in nine of the ten documents and tied in the tenth. On non-recoverable items alone they did better in six documents and tied in four. This comparison was made after the results were known.

## Inference

The pilot supports one practical inference: when an edit puts a commission at risk, a full statement of what the document must keep and exclude helps an agent editor preserve it. It compared whole briefs, so it does not show which part of a brief does the work.

The other comparisons suggest explanations without testing them. Editors kept the governing claim almost without fail whether or not they had a brief, so a one-sentence brief had little room to help there. Whether one sentence could protect a well-chosen boundary was not tested. Whether a commission must be recorded before drafting is also open, because the comparison between original and rebuilt briefs turns on how one question run is counted.

The rebuilt-brief comparison has a second limit: its starting point. The rebuilt briefs were inferred from documents that still realized their commission. An observational trace of the same ten documents, recorded with the pilot at `1d76442f`, compared the commissioned versions with those current on 2026-09-26. Of the 350 commissioned items the commissioned versions realized, 83 (24%) had by then been weakened or removed. 36 of those losses had no record, or 19 if one never-promoted rewrite is set aside. A brief rebuilt from a document that has already drifted would encode the drift. So whatever the pilot suggests about rebuilt briefs applies only while the document is still faithful. (The trace judged realization separately from the pilot, which is why its 350 items are not the 349 above.)

## Scope

- **Size.** Ten targets and two replicates. The verdicts rest on differences of a few items. The protocol itself says the pilot cannot estimate effect sizes, so ratios such as "a third as many" should not be quoted as an expected benefit.
- **Designed pressure.** The requests were built to threaten specific items. The pilot does not show how often ordinary edits do that, or how much a brief would save in normal use.
- **Model family.** Writers, brief rebuilders and scorers were all Claude Opus models.
- **Brief quality.** The original briefs were careful, operator-directed commissions and are not typical.
- **Rebuilt briefs.** The pilot rebuilt briefs only from documents that still realized their commission.
- **Scoring choice.** The protocol was inconsistent about question runs, and the reading used for the headline comparison was chosen after unblinding. The rebuilt-brief and one-line verdicts rest on that choice.
- **Undelivered content.** No arm reliably restored commissioned content the original write never delivered: 2–5 additions in 38 opportunities per arm.

---

Relevant Notes:

- [ADR 092: Write briefs are optional sidecars named by a validated pointer](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) — see-also: the decision this pilot's evidence informed, adopting optional briefs delivered by a validated pointer
- [Warranted reader update is the objective of substantive writing](../warranted-reader-update-is-the-objective-of-substantive-writing.md) — grounds: the reader update is one of the commission item kinds this pilot separated from boundaries
- [Knowledge storage does not imply contextual activation](../knowledge-storage-does-not-imply-contextual-activation.md) — extends: a brief changed edits only when delivered into the writer's context; this pilot is a small test of that delivery
