---
description: "When two verified decisions leave a count uncertain, compare which cases a later team must still check to find exactly three misses."
type: types/note.md
traits: [title-as-claim, has-comparison, has-external-sources]
tags: [learning-theory, evaluation]
---

# Two checks can leave every match unresolved yet save different amounts of work

Suppose a team has verified one decision about each case in a batch and can afford to verify one more. Two equally useful checks cost the same. **Which leaves fewer cases to investigate when a third decision comes due?**

Suppose each rule uses only the count for that case. For each possible count, ask: **Which other counts could replace it without changing either verified decision?** Group those counts together. If the third rule gives the same answer throughout a group, the team can settle every case in it without knowing the exact count. Compare the work left in the groups where the answer can still change.

## Which faults go to the meeting?

Imagine an agent that reports [how many distinct reviews missed a fault](./questions/how-can-a-learner-afford-to-check-which-skills-still-work.md). Two fixed rules read the same reported count for each fault:

- At two or more misses, revise the review instructions.
- At four or more, escalate the fault.

For each fault, an independent reviewer tells the team whether the true count reaches each threshold. The team gets just those two answers. Suppose both decisions match the reviewer’s answers on every fault, including those where the agent proposed no action.

Another team wants to discuss all faults missed by **two or three** reviews. The revision check alone leaves three and four interchangeable. The escalation check separates them. Together the decisions identify three groups: fewer than two misses, two or three, and four or more. **Select the faults marked for revision but not escalation.**

What if the team wants **exactly three**? A report of two could hide a third miss, and a report of three could invent one. With only the two verified decisions to go on, the team must check every fault in the middle group. For each, it suffices to establish whether a third distinct review missed the fault. The other groups need no further check.

## Which decision should the team verify next?

Suppose the team has verified only the decisions about revising the instructions. It can now verify either escalation at four or more misses or a follow-up at three or more. The later team needs the exact list of faults with three misses. Suppose each unresolved fault requires one separate check at the same cost and there is no other evidence.

| Second decision to verify | Faults still to check | Why the group remains uncertain |
|---|---|---|
| Follow up at three or more | All marked for follow-up | Three and four both trigger follow-up. |
| Escalate at four or more | All marked for revision but not escalation | Two and three both trigger revision alone. |

Either choice leaves every fault with exactly three misses to check. The difference is which *other* faults need checking. Escalation adds those with two misses. Follow-up adds those with four or more.

**Verifying escalation saves work if fewer faults have two misses than have four or more.** If the reverse holds, verifying follow-up saves work. A team choosing in advance can estimate which group is smaller. Getting that ordering wrong costs extra checks, but the team can still produce the right list.

If several faults share a review log, one lookup may settle several cases. Then compare the cost of the remaining lookups rather than counting faults.

The general test is to [look for pairs the first rule treats alike but the later rule must distinguish](./sound-abstractions-withhold-answers-while-idealizations-accept-errors.md). Rephrasing the first rule separates none of those pairs. A second rule that separates them all settles the later decision once both decisions are verified.

## What to keep

**Keep the checked decisions with the rules and the faults they cover.** The team looking for two or three misses can discard the reported counts.

What if only the numbers survive and the team knows both checks passed? If the agent applied the same thresholds as the reviewer, the reported and true counts must fall in the same group. Crossing a threshold would have changed a verified decision.

Suppose instead that the agent doubles every count and doubles both thresholds. A fault missed twice now gets a report of four. The team reading that number literally skips the fault. The team selecting by revision without escalation still includes it. The authors of [*Differentiable Probabilistic Logic Networks*](../sources/potapov-differentiable-probabilistic-logic-networks.ingest.md) argue in §5 that fitting a formula alongside a probability can let the formula compensate for a transformed value.

## Scope

The guarantee comes from independent verification on the same cases. Using a number twice or training an agent on both tasks supplies no such check. A new fault or a fresh report on an old fault needs its own evidence.

[Marconato and colleagues](../sources/marconato-analysis-and-mitigation-of-reasoning-shortcuts.ingest.md) explain how joint training can rule out unintended interpretations: in Appendix C.2.4, one shortcut for addition falls short on multiplication. The workload comparison here follows from what the verified decisions tell us, regardless of how the agent produced them.
