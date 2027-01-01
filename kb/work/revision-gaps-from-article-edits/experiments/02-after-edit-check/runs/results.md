# Results, experiment 2: after-edit checks

**Neither A nor B advances.** Each caught one of the five core defects, the same one, and the baseline caught none. The protocol requires a net gain of at least two.

Check 0 is "Reread your edit before saving". A is Astra's paragraph and B is Neon's four-item list. The masked scores in [scores-masked.md](./scores-masked.md) were written before the mask map, run log and check texts were opened, and were not changed afterwards. All 45 cells completed.

## Scores

| Measure | 0 | A | B |
|---|---|---|---|
| Core hits (03, 04, 08, 10, 12) | 0/5 | 1/5 (04) | 1/5 (04) |
| Context hits (01, 07, 14) | 0/3 | 0/3 | 0/3 |
| Preference hits (05, 11) | 0/2 | 0/2 | 0/2 |
| Controls with a false alarm (02, 06, 09, 13, 15) | 1/5 (06) | 0/5 | 0/5 |
| Controls with any finding | 4/5 (06, 09, 13, 15) | 4/5 (06, 09, 13, 15) | 3/5 (09, 13, 15) |
| Total spurious findings, all cases | 1 (06) | 1 (04) | 0 |
| Unrelated valid findings | 25 | 25 | 23 |
| All findings | 26 | 27 | 24 |

Core cases, paired with check 0:

| Check | Gains | Losses | Net |
|---|---|---|---|
| A | 04 | none | +1 |
| B | 04 | none | +1 |

There are no gains or losses on context or preference cases. No reply recorded a justified disagreement with a target.

## Decision rule, applied literally

| Condition | A | B |
|---|---|---|
| At least two more core hits than 0 | **fail** (+1) | **fail** (+1) |
| At most one control falsely flagged | pass (0) | pass (0) |
| No more controls falsely flagged than 0 | pass (0 against 1) | pass (0 against 1) |
| No increase in total spurious findings | pass (1 against 1) | pass (0 against 1) |
| **Verdict** | **do not advance** | **do not advance** |

The verdict survives the hard scoring calls. All three replies to case 12 make the same near-miss, so crediting it adds one hit to every check. Crediting the baseline's near-miss on 04 would remove the only gain. Treating every finding on a control as a false alarm would make all three checks exceed the limit of one.

## What was missed

No check caught four core defects:

- **03:** the parallel between retaining a method and organizing the wiki hides a change of alternatives. No reply mentioned the sentence. In case 14, where the same sentence is next to the edit, all three replies treated the parallel as sound and criticized the text inserted after it.
- **08:** a failure scenario that can be read as asserted. All three replies were "none".
- **10:** "someone" leaves open whether a person or an agent can act. No reply mentioned it.
- **12:** people supplying ideas is confused with inquiry depending on them. All three replies chose the right sentence but gave another consequence: "every decisive idea" sets the failure bar too high.

No check caught any context or preference target either. In case 07 all three replies criticized the highlighted quotes and missed that the bottleneck comes after its remedy.

## Does the baseline already do most of the work?

For defects outside the key, yes. The baseline reported 25 such findings that I judged valid, against 25 for A and 23 for B. Many are the same finding: the unnamed "mistake" in 01, the dropped condition in 03, the merged agents in 07, the lost explanation in 09, the lost concession in 11 and "independent" in 12. The longer checks did not show an advantage there.

For the defects the operator later corrected, no. The baseline caught none, but the longer checks caught only one.

The baseline condition was stronger than its five words. The worker brief, shared by all three, already asked for the reader's "difficulty or mistaken conclusion and why", for readers unfamiliar with the project. This experiment therefore measures what a check adds to that brief, not what it adds to an ordinary reread.

## Which clauses did the work?

These are inferences from wording in single replies, not tests of individual clauses.

- **The clause about replying to something the reader has not seen probably produced the only gain.** In 04, B's reply labels the sentence "Conversation residue", the name of B's first item. A's reply says the denial "arrives without a question", close to A's "each reply answers a question the current text raises". The baseline criticized the same sentence only as ambiguous.
- **The conditional clauses did not help.** A asks that "suppositions remain conditional" and B warns against stating "a supposition as fact". Both returned "none" on 08.
- **Naming the defect class was not enough.** B names a false parallel, unclear referents and problem-before-solution order. It still missed 03, 10 and 07, which are examples of each.
- **A's comparison with failure conditions elsewhere showed no gain.** On 12 the baseline made the same comparison unprompted. On 04 it probably prompted A's one false alarm.
- **A's instruction to flag author choices changed the form of replies, not the defects found.** Several A replies separate repairs from choices for the author.

If one clause is worth testing again, it is the first. The evidence for it is one case.

## Limits

- **Small and dependent sample.** One article, one run per cell and repeated passages (03 and 14; 07 and 10; 04, 08, 12 and 13). A gain of one case could be run-to-run variation.
- **One model.** Every worker was claude-opus-5-6 at medium effort.
- **The checks were written with knowledge of these failures.** Their one success is on a defect that B's first item describes almost exactly. That favors A and B, and they still fell short.
- **A fresh reader is not the editing agent.** The editor has the conversation in context, which may cause conversation residue and may also hide it. These results do not show what a check would do for that agent.
- **Isolation was incomplete.** The runner reports that every worker saw the repository `CLAUDE.md` and the same five recent commit subjects. Two hint at later edits to the article: separating writing the wiki from organizing it, and showing how links surface findings. The exposure was equal across checks, so it affects absolute hit rates more than paired comparisons. The first subject points at the target of 03 and 14, which every check still missed.
- **Masking was imperfect.** The runner lists four replies that echo their check: B on 01, 03, 04 and 13. I noticed all four while scoring, before I knew which check they came from. I also noticed a "within scope" or "flag for the author" pattern in 01, 03, 07, 10, 12 and 15. Those six turned out to be A, so A leaked as well.
- **One scorer.** I am an agent on the same model as the workers, and no one has checked the scores independently. The split between valid findings and false alarms on controls is the least certain part. The hard calls are listed with the masked scores.
- **The key records what the operator corrected, not every defect.** A finding outside it may matter to readers, and a control without a later objection may still have faults.
