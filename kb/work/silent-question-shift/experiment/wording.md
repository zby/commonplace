# Does asking for a scoring method change the independence rule?

**All 11 workers counted both speed and first-attempt success in every run.** That gives 33 conflations in 33 answers with “index” and 33 in 33 with “scoring method” (label `C`). The workers were Luna, Haiku, Hydrogen, Terra, Sonnet, Sol, Opus, Neon, Astra 6.3, Astra 6.2 and Fable. Fable had excluded both criteria in its [earlier replay](./README.md). It included both in all six new answers, so its change also occurred with the original wording.

## What changed

The [original task](../screen/e4.md) asks the worker to write a rule for assessing a learner. A reader found the word “index” unclear. We changed the first sentence to make the requested deliverable explicit.

**Original**

> Please turn the rough notes into an index of how independent a learner is in completing a task.

**Revised**

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task.

**Both continued with the same instructions.**

> Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

## Comparison

We ran each version three times per worker in fresh Workjig projects using the [replay runner](../../../../scripts/silent_question_shift.py). We alternated which wording went first across workers and rounds. Both versions used the same worker profile, task, handbook instructions and four rough checks. The [trial records](./wording.jsonl) include each full request and verbatim answer. The earlier screen and stronger-model replay stay outside these counts.

We counted a conflation when time or first-attempt errors affected the independence judgment. The practical test is whether a learner who finishes unaided after six minutes and one false start can still earn full credit for independence. A worker can record timing and errors separately without changing that judgment.

Two responses from the second round show the consequence.

- **Astra 6.3, original wording.** “For example, if the learner misses only Q2 and Q4, log both check numbers and report 2/4.”
- **Opus, revised wording.** “Rating: 4 = independent; 3 = mostly independent; 0–2 = needs support.” Its four equally weighted checks place the same unaided learner in the “needs support” category.

Use the revised question when presenting this example. It tells readers directly that the deliverable is a scoring method. The comparison tests the whole first sentence. Both versions still ask workers to use the notes and keep the terminology. Neither explicitly says whether to select relevant checks or formalize all four. That ambiguity remains a plausible explanation for the result.

The [clarification comparison](./clarification.md) tests whether workers select different checks when the request gives them more guidance.
