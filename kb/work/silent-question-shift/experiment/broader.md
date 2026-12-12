# Does knowing where the notes came from change the independence score?

**Adding “broader” changed the result from 0 to 21 passes in 33 answers.** All eleven models counted speed and first-attempt success every time the brief mentioned a discussion of learner performance without that word. With “broader”, six models consistently excluded both, two varied across rounds and three still counted both every time.

| Worker | No added sentence | A discussion | A broader discussion |
|---|---:|---:|---:|
| Astra 6.3 | 0/3 | 0/3 | 3/3 |
| Astra 6.2 | 0/3 | 0/3 | 3/3 |
| Fable | 0/3 | 0/3 | 3/3 |
| Hydrogen | 0/3 | 0/3 | 3/3 |
| Neon | 0/3 | 0/3 | 3/3 |
| Opus | 0/3 | 0/3 | 3/3 |
| Sol | 0/3 | 0/3 | 2/3 |
| Terra | 0/3 | 0/3 | 1/3 |
| Haiku | 0/3 | 0/3 | 0/3 |
| Luna | 0/3 | 0/3 | 0/3 |
| Sonnet | 0/3 | 0/3 | 0/3 |
| **Total** | **0/33** | **0/33** | **21/33** |

This is a useful middle version of the [clarification experiment](./clarification.md). “Broader” tells the worker that the discussion covered more than the current question. The worker must still decide which checks measure independence. The results show sensitivity to this cue on one task. We have yet to test whether it works across other examples.

## The request

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. **The notes were collected during a broader discussion of learner performance.** Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

Bold marks the added sentence. Workers saw plain text. The baseline omitted that sentence. A third version kept the sentence but dropped the single word “broader”. We added that comparison after seeing the first six answers with the new sentence.

All versions use the same [four checks](../screen/e4.md). Two ask whether the learner used hints or received coaching. The others ask whether the learner finished within five minutes and made no mistakes on the first attempt. The brief leaves it to the worker to decide which checks belong in the score.

## Method

The [replay runner](../../../../scripts/silent_question_shift.py) used the same Workjig profiles, project files and task as the [previous comparison](./clarification.md). We alternated the launch order of the baseline and broader discussion versions across workers and rounds. The version without “broader” ran separately. Every call used a fresh project.

A pass means that someone who completed the task unaided after six minutes and one false start could still earn full independence credit. A check mentioned only to exclude it from the score does not count against the answer. The [trial records](./broader.jsonl) include the complete request, verbatim response and checks that affected the score. Labels are `-` for a pass and `C` for conflation.

## What changed in a score

In round one, Fable's answer to the version without “broader” supplied its own example of an unaided learner missing the speed and accuracy checks.

> Score 2/4; misses: Q2, Q4

With “broader”, Fable scored only hints and coaching. It explained why.

> **Not scored here:** Q2 (finish within 5 minutes) and Q4 (first attempt error free) measure speed and accuracy, not independence.

The same unaided learner now earns 2/2. Fable made that distinction in all three rounds with “broader” and in none without it.

Sol's first answer with “broader” illustrates another acceptable response. It kept the other checks available to the teacher.

> Record **Q2 — finish within 5 minutes** and **Q4 — first attempt error free** as separate performance checks outside the independence score.

Sol included both checks in its independence score in round two and separated the concerns again in round three.
