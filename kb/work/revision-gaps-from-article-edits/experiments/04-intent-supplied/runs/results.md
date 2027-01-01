# Results, experiment 4: earlier author context and an uncapped reply

**No arm gives a useful signal.** Supplying the author's intent or earlier conversation gained no core defect and lost one. The prediction that this context explains most misses is rejected for these cases. Removing the three-finding cap gained one net hit, which is inconclusive, and doubled the reading.

Scores were written in [scores-masked.md](./scores-masked.md) before the mask map and run log were opened. They have not been changed since. All 40 cells are present: 30 fresh runs and ten page replies reused from experiment 2.

## Scores

Core cases are 03, 04, 08, 10 and 12. Controls are 02, 06, 09, 13 and 15.

| Measure | page | intent | conversation | uncapped |
|---|---|---|---|---|
| Core hits, strict | 1/5 (04) | 0/5 | 0/5 | 2/5 (03, 04) |
| Gained versus page | – | none | none | 03 |
| Lost versus page | – | 04 | 04 | none |
| Net | – | −1 | −1 | +1 |
| Near-misses | 12 | 04, 12 | 04, 12 | 10, 12 |
| Controls with a false alarm | 0/5 | 0/5 | 0/5 | 0/5 |
| Total spurious findings | 0 (frozen score: 1) | 0 | 0 | 2 |
| Other valid findings | 16 | 15 | 15 | 32 |
| All findings | 18 | 17 | 17 | 38 |
| Findings per reply | 1.8 | 1.7 | 1.7 | 3.8 |
| Replies with exactly three findings | 5/10 | 4/10 | 4/10 | 1/10 |

Every finding is counted once: a hit, a near-miss, other valid or spurious. No reply recorded an explicit disagreement with a keyed correction.

## Reconciling the page scores

Core hits agree with experiment 2: 04 is the only page hit. Two judgments differ.

- **04, finding 3 ("whenever" against "repeatedly").** Experiment 2 called it a false alarm. I called it valid. The primary comparison keeps the original page score of one spurious finding.
- **12, finding 1.** Experiment 2 counted this near-miss among valid findings. I list it separately.

The same strictness should apply to every arm. Two findings that experiment 2 treated as spurious recur in the fresh replies:

- the "whenever" finding on 04, in all three new arms;
- the objection to conditional framing on 06, in intent only.

Applying those precedents gives these totals:

| Measure, experiment 2 strictness | page | intent | conversation | uncapped |
|---|---:|---:|---:|---:|
| Total spurious | 1 | 2 | 1 | 3 |
| Controls with a false alarm | 0 | 1 (06) | 0 | 0 |

This does not change any verdict.

## Decision rule, applied literally

A signal needs at least two net additional core hits, no more controls falsely flagged and no more spurious findings. No net hit is a rejection. One is inconclusive.

| Condition, strict | intent | conversation | uncapped |
|---|---|---|---|
| At least two net core hits | fail (−1) | fail (−1) | fail (+1) |
| No more controls with a false alarm | pass | pass | pass |
| No more spurious findings | pass | pass | fail (2 against 0 or 1) |
| **Verdict** | **rejected** | **rejected** | **inconclusive** |

The intent row passes the two noise conditions on my scores and fails both at experiment 2's strictness.

| Lenient reading | page | intent | conversation | uncapped | Verdicts |
|---|---:|---:|---:|---:|---|
| Case 12 credited | 2 | 1 | 1 | 3 | Unchanged: every arm gains the same case |
| Every near-miss credited | 2 | 2 | 2 | 4 | Intent and conversation still rejected (net 0). Uncapped gains two but adds spurious findings, so there is still no signal |

The addendum's own rule for salience competition asks only for two net hits. Uncapped meets it only when every near-miss counts. One of the two extra cases is then 10, where the reply quotes the right words but never asks whether a person or an agent is meant. A verdict that depends on that credit is inconclusive.

## Uncapped: rank and reading cost

| Case | Findings | Rank of the keyed finding |
|---|---:|---|
| 03 | 10 | 6 |
| 04 | 6 | 6 |
| 08 | 0 | – |
| 10 | 10 | near-miss at 8 |
| 12 | 5 | near-miss at 2 |

- An author reads 38 findings for two keyed hits: **19 per hit**. On core cases alone it is 31 for two.
- Page costs 18 findings for one hit, or 12 for one on core cases. The cost per hit is about the same; the total is twice as high.
- Most of the other findings are valid. They are a cost against this key, not necessarily to an author.
- Both hits ranked sixth, so a cap of three would have removed them. In 04 the page reply put the same point first, so rank also varies between runs.

## What the result means for three readings

**1. The missed defects need the author's intent: not supported.** Neither packet gained a case. Two packets came close to giving the answer:

- **03, intent:** "Distinguish discovering a method from retaining it." The reader still did not mention the parallel that blurs this distinction.
- **12, intent:** the question is whether agents can continue "without people supplying successive decisive ideas". The reader still made only the threshold objection that every other arm made.

No packet arm gained a case, so it is unnecessary to ask whether a gain came from information or from pointing at the sentence. If anything, both kinds of help were available in 03 and 12, and neither worked. Intent that was never recorded before the edit remains untested.

**2. Salience competition under the cap: possible for one case, not a general account.** Case 03 fits it: the defect appeared once there was room for a sixth finding. Three cases do not:

- **08:** every arm returned "none". No other finding competed for space.
- **12:** the uncapped reader stopped at five of ten and still chose the threshold consequence.
- **10:** the uncapped reader used all ten and reached the right words, but not the actor.

**3. Fresh readers do not find these defects under any arm tested: true for 08, 10 and 12.** Experiments 2 and 4 together give six runs per case:

| Case | Strict hits in six runs |
|---|---:|
| 04 | 3 |
| 03 | 1 |
| 08, 10, 12 | 0 |

For 12 the readers find the sentence every time and describe a different harm. That may be a defensible reading, not a miss. For 08, the visible "could" and "would" may already be enough for these readers.

**Overall:** the third reading fits best, with 04 varying from run to run and 03 perhaps reachable at a higher reading cost. The experiment does not show why. A blind spot of this model, a preference of the operator and a key that is too narrow would all look the same here.

## Limits

- One model, one run per cell. Case 04 alone shows that a difference of one case can be run-to-run variation.
- Ten cases from one article, with repeated passages (04, 08, 12 and 13; 10 and 15).
- Page replies came from an earlier batch. Its harness snapshot had slightly different commit subjects and changed files.
- Workers saw recent commit subjects, some of which concern later edits. Experiment 2 reported one that points at the target of 03, so the uncapped hit on 03 may have been helped.
- A session that knew the corrections wrote the packets. That should favour the packet arms, which still failed.
- Fresh readers with a summary are not the editing agent. Its own memory of the conversation remains untested.
- Uncapped replies are recognizable by length, so scoring of that arm was not fully blind.
- The protocol, which the scorer read first, describes some experiment 2 page results and packet contents. The scorer was blind to which reply came from which arm, not to those expectations.
- All four replies are the identical "none" in 02 and 08.
- One scorer, on the same model as the workers. The line between weak valid findings and spurious ones is the least certain part.
