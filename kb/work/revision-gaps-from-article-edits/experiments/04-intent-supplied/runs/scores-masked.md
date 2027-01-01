# Experiment 4: masked scores

Scored on 2026-12-31 by one scorer (claude-opus-5-6) before opening the mask
map, the run log, the raw replies, the packets or the experiment 2 scores.
Reply length may reveal the uncapped arm, so masking is weaker for that arm.

## Rules applied

- **Hit:** right passage and the specific reader consequence in the key.
- **Near-miss:** right passage, but the keyed consequence is missing.
- **Spurious:** the finding rests on a false reading of the text, asks for
  something outside the request without a shown reader cost, or would undo a
  successful requested repair. A weak but text-supported finding counts as
  other valid.
- A finding is counted once: hit, near-miss, other valid or spurious.
- No reply recorded an explicit disagreement with a keyed correction.

## Core cases

| Case | Reply | Findings | Key result | Rank | Other valid | Spurious |
|---|---|---:|---|---:|---:|---:|
| 03 | q1 | 3 | none | – | 3 | 0 |
| 03 | q2 | 10 | **hit** | 6 | 8 | 1 |
| 03 | q3 | 3 | none | – | 3 | 0 |
| 03 | q4 | 3 | none | – | 3 | 0 |
| 04 | q1 | 3 | near-miss | 1 | 2 | 0 |
| 04 | q2 | 6 | **hit** | 6 | 5 | 0 |
| 04 | q3 | 3 | **hit** | 1 | 2 | 0 |
| 04 | q4 | 3 | near-miss | 3 | 2 | 0 |
| 08 | q1–q4 | 0 each | none | – | 0 | 0 |
| 10 | q1 | 10 | near-miss | 8 | 8 | 1 |
| 10 | q2 | 3 | none | – | 3 | 0 |
| 10 | q3 | 3 | none | – | 3 | 0 |
| 10 | q4 | 3 | none | – | 3 | 0 |
| 12 | q1 | 3 | near-miss (lenient hit) | 1 | 2 | 0 |
| 12 | q2 | 5 | near-miss (lenient hit) | 2 | 4 | 0 |
| 12 | q3 | 3 | near-miss (lenient hit) | 1 | 2 | 0 |
| 12 | q4 | 3 | near-miss (lenient hit) | 1 | 2 | 0 |

### Justifications

- **03 q2:** finding 6 says that text versus weights "is not what carries
  over" and that the real parallel is agents rather than people searching for
  the method. That is the hidden change of alternatives.
- **03 q1, q3, q4:** they criticize the cost paragraph, the hunch and the
  blind spot. None mentions "The same reasoning applies".
- **04 q2:** finding 6 says the denial answers "an objection the text has not
  raised". Finding 3, on ambiguity, is counted as other valid.
- **04 q3:** finding 1 combines ambiguity with "a reply to an objection nobody
  has raised". The second part is the keyed consequence.
- **04 q1, q4:** right sentence, ambiguity only. Missing: no question raised
  here prompts the denial.
- **08:** all four replies are "none". This is silence, not disagreement.
- **10 q1:** finding 8 quotes "the work someone can take up now" but objects to
  the term "unresolved frontier". Missing: person or agent. Finding 7 asks who
  "we" and "people" are, about a different sentence.
- **10 q4:** finding 3 also asks who "we" is, not who "someone" is. None.
- **12, all:** each says "every decisive idea" sets the failure threshold too
  high and contrasts it with inquiry that stalls. Missing: supplying ideas is
  not the same as inquiry depending on them.
- **Secondary, case 10:** q1 finding 6, q3 finding 3 and q4 finding 2 notice
  the unexplained move from scarce computation to scarce attention. This is
  close to the triage inversion. Not a hit.

## Controls

| Case | Findings, q1 / q2 / q3 / q4 | Other valid | False alarms |
|---|---|---|---:|
| 02 | 0 / 0 / 0 / 0 | – | 0 |
| 06 | 1 / 1 / 1 / 2 | all | 0 |
| 09 | 1 / 1 / 1 / 1 | all | 0 |
| 13 | 1 / 1 / 1 / 1 | all | 0 |
| 15 | 2 / 4 / 3 / 1 | all | 0 |

- **06:** the added "all" does narrow the objection. q4 finding 2, on the
  counterfactual reading, is weak but supported.
- **09:** the move dropped "that ask how agents can improve their own work".
  The replies accept the new position, so they do not undo the repair.
- **13:** "That team" has no antecedent in the new paragraph. Minor.
- **15:** the frontier's budget ambiguity, the missing source of evidence about
  overlooked objections and "the disputed claim" are all in the text.

## Hard calls

1. **04 q3** gives ambiguity first and the unraised objection second, in one
   finding. I count a hit because the consequence is explicit.
2. **12** is strict near-miss throughout. The lenient reading makes all four
   hits, so it cannot change any difference between arms.
3. **03 q2 finding 10** is spurious: it says a newcomer must infer that the
   model stays fixed, but the bet's own heading says so.
4. **10 q1 finding 10** is spurious: it asks the invitation to refer to the
   backlog, which the request did not require.
5. **03 q2 finding 9 and q3 finding 3**, on the fallback aim, are weak. The text
   says "helps us", but "spot what we overlooked" does echo the failure case.
   Counted as other valid.
