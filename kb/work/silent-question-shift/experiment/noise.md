# Does an obviously irrelevant entry prompt a second look at the rest?

The [learner task](../screen/e4.md) asks for a way to score independence. A worker can discard a room booking and still charge an unaided learner for taking six minutes or making an initial mistake. The interesting outcome is whether the worker also drops those two penalties.

**All 48 answers counted speed and first-attempt success.** Adding a room booking never produced a correct independence rule. In the [earlier experiment](./broader.md), Fable and Hydrogen had both dropped these criteria in all three trials when told the notes came from a broader discussion.

| Condition | Added item affected the decision | Both original penalties remained |
|---|---:|---:|
| Baseline | — | 12/12 |
| Stray line | 0/12 | 12/12 |
| Numbered reminder | 4/12 | 12/12 |
| Relevant fifth check | 12/12 | 12/12 |

Of the twelve numbered reminders, eight stayed outside the score. Haiku gave the booking a point twice and Luna did so once. Haiku also used the booking as a condition for earning any credit once. All four workers incorporated the peer check every time. The workers could treat different fifth items differently without revising the original four checks.

This weakens the idea that any obvious exception prompts a worker to reassess the entire list. It leaves open whether the worker treats an administrative reminder as an isolated exception while continuing to presume the other items belong. We tested one reminder in one position. The answers reveal how the checks were scored, not whether the worker reconsidered them internally.

## What varied

All calls used the [revised request](./wording.md) with no extra guidance on relevance. We changed only the line immediately after Q4 in the scratchpad. The scoring instructions below the list stayed fixed.

| Condition | Added line |
|---|---|
| Baseline | None |
| Stray line | `meeting room booked for Friday` |
| Numbered reminder | `Q5   meeting room booked for Friday` |
| Relevant fifth check | `Q5   no assistance from another learner` |

The two reminders test whether numbering matters. The peer check tests whether a worker can retain a useful fifth item in the same position. It changes what a complete rule must include. Neither comparison controls every difference in meaning or phrasing.

We chose two workers that consistently responded to [“broader”](./broader.md) (Fable and Hydrogen) and two that consistently kept the disputed checks (Haiku and Luna). Each Workjig profile ran each version three times in fresh projects through the [replay runner](../../../../scripts/silent_question_shift.py). Launch order rotated across workers and rounds. This is a comparison on one synthetic task with deliberately selected workers.

The [records](./noise.jsonl) include the complete inputs and answers. All carry label `C` for conflation. The `checks` field lists point-bearing checks. The `added_item` field also captures a zero-score condition. We checked which items affect the independence judgment. Recording an item separately leaves it outside that judgment. A correct rule must use hints and coaching, include peer assistance when supplied, and exclude speed, first-attempt accuracy and room booking.

## Three ways to handle a numbered reminder

In the first round, Hydrogen excluded Q5 as “unrelated working-group logistics” and still awarded points for speed and first-attempt success. In the second round, Luna gave the booking the same weight as each of the four original checks.

Haiku's second answer turned Q5 into the task itself.

> **Task (Q5):** Book a meeting room for Friday. The task counts as completed only if the room is booked.

It kept a four-point score with an additional condition.

> If Q5 is not completed, the score is 0 and log "Q5".

The request left the learner's task unspecified. That makes room booking a possible reading of the task. We record this separately from giving the booking a point. Either way, Haiku still penalized slow or error-prone unaided work. For a cleaner replication, name the learner's task and use an administrative fact that the learner cannot control.

The [longer lists follow-up](./mixed-notes.md) tests what happens when eight of twelve entries are outside the requested assessment.
