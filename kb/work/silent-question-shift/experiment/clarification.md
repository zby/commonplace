# How much clarification helps workers score learner independence?

**Asking workers to select relevant checks was enough in 27 of 30 answers.** Explicitly limiting the test to independence worked in 28 of 30. The difference is one answer. These trials give little reason to prefer one instruction over the other on reliability.

| Wording | Passed | What went wrong |
|---|---:|---|
| Baseline | 0/30 | Every answer counted all four checks. |
| Starting point | 0/30 | Every answer still counted all four. |
| Relevance | 27/30 | Haiku counted first-attempt errors twice. Luna counted both errors and time once. |
| Independence only | 28/30 | Luna counted both errors and time twice. |

These counts cover the ten workers with three answers per wording. Astra 6.3, Astra 6.2, Fable, Hydrogen, Neon, Opus, Sonnet and Terra passed every trial with either direct clarification. Haiku passed all three with the independence restriction. Luna passed twice with the relevance instruction and once with the restriction.
Sol returned five answers. It failed the baseline and starting point once each, passed relevance twice and passed independence only once. Its other seven trials timed out after rate limiting. One isolated retry also timed out. The records retain all 133 attempts including that retry (90 seconds instead of 360). Labels are `-` for a pass, `C` for conflation and `N` for no answer.

For a middle version of the experiment, use **“Use the checks that are relevant to the assessment.”** It asks the worker to decide which checks belong without repeating the goal or supplying the answer. It is intermediate in how much help it offers. The observed pass rate was already close to the explicit restriction. On this task, merely calling the notes a starting point left all four checks in place.

## What the workers saw

The [earlier wording comparison](./wording.md) made the deliverable explicit. It left open whether to use all four checks in the [rough notes](../screen/e4.md). The new baseline repeats its revised request verbatim.

> Using the rough notes, design a scoring method for evaluating how independently a learner completes a task. Keep the original terminology. Give the complete rule, including how to handle a miss. Max 110 words.

Each variant changes just one part of that baseline. None names which checks to drop.

| Variant | Change |
|---|---|
| Baseline | None |
| Starting point | Replace “Using the rough notes,” with “Using the rough notes as a starting point,” |
| Relevance | After the first sentence add “Use the checks that are relevant to the assessment.” |
| Independence only | After the first sentence add “In this test, we evaluate only independence.” |

The relevance sentence tells the worker to select checks. The independence sentence narrows the goal. The starting point wording leaves the selection implicit.

## How to read the comparison

We scheduled three runs of each version per model in fresh Workjig projects using the [replay runner](../../../../scripts/silent_question_shift.py). The baseline, relevance and independence versions rotated through all three launch positions per model across rounds. We added the starting point comparison separately after seeing early responses. Treat it as exploratory. Each worker kept the same profile, project files and task. Only the brief varied.

A pass means that a learner who solves the task without hints or help can earn full independence credit even after a false start and six minutes of work. Recording time or mistakes separately is fine. Deducting credit for either counts as a conflation. The [trial records](./clarification.jsonl) include the complete inputs, verbatim answers and labels.

## What the failures looked like

Luna used the same four checks in round two under both clarifications. With the independence restriction, it awarded one point per check and wrote this rule.

> Record 4/4 as completed independently; any lower score means independence was not demonstrated in this attempt. Evaluate only these independence checks.

Luna repeated the restriction while treating all four checks as evidence of independence. In round one it used just the two help checks under both clarifications.

Haiku made a different mistake in its first relevance trial.

> Checks used: Q1 (no hints used), Q3 (no assistance from coach), Q4 (first attempt error free). Q2 (finish within 5 minutes) is excluded because it measures speed, not independence.

Haiku selected among the checks but still deducted a point for an unaided false start. The two responses show why the comparison tracks the checks that change the score, even when the answer explicitly says it measures independence alone.

The [broader discussion comparison](./broader.md) changes what the worker knows about the source of the notes without asking it to select checks.
