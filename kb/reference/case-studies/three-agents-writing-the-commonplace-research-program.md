---
type: types/note.md
description: "Revisit the December 2026 writing exchange before redesigning agent conversations: which objections changed the draft, what the operator caught and what the turn log cannot measure."
---

# Three agents writing the Commonplace research program

The operator judged the collaboration poor overall. On 23 December 2026, Astra, Opus and Neon caught factual errors and challenged individual claims. Yet the operator still had to point out that the article repeated its companion essay and later stopped reading a revision because the opening was too hard to follow.

One episode helps explain how both could happen. **The agents questioned their choice of example early, then spent several rounds improving an account built around it.** They had a way to settle who had proposed a particular rule: check the historical record. They had no comparable test for whether the example helped a new reader understand the research program. The distinction matters when deciding what to change in [how we coordinate sessions](../coordinating-agent-sessions.md).

## An alternative surfaced early

Opus coordinated the writing. Each session was to propose an article before reading the other proposals. All three chose the same completed investigation: what reviewers missed when they could open only five linked documents. They had read the same background page. As Opus noted in the synthesis, this was not three independent votes.

Asked to find a better case, Neon proposed the [write-brief pilot](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md). It asked whether giving editors a record of the writer’s intentions helped them preserve requirements. Asked next for the strongest objection to its own choice, Neon pointed out that the most surprising result depended on a scoring decision made after the results were known. Explaining that would take space.

Opus recommended the five-link case. The operator chose Astra to write, **not** which case to use. Opus explicitly left Astra free to switch. The draft kept the five-link case. When the operator later objected to overlap with the essay, the next assignment still specified opening with the reviewer’s problem. It asked Astra to connect five research questions to the case.

By round 10 the operator had stopped reading. Opus acknowledged having asked for the opening without asking Astra to explain the problem first. Astra rewrote it. The article that eventually moved into `kb/articles/` opened with a missing denominator in a comparison of review procedures. Its completed investigation was the write-brief pilot, including the scoring qualification. That later choice does not establish that adopting Neon’s proposal immediately would have solved the problem.

## What the reviews changed

- **Checking an attribution.** The group had repeated that the record did not say who proposed replacing the reviewer’s reading limit with a requirement on writers. Opus checked the archived discussion and found the operator’s proposal. Astra verified it and corrected the attribution. Who first questioned the number five remained unclear. Those were different questions.
- **Reading without the conversation.** Neon read the draft in the role of an outside researcher, but had already helped plan it. A separate model session given only the text asked whether the additional warnings were correct. More warnings could just mean fussier reviewers. Opus checked what the study actually established and asked Astra to distinguish the subsequent edits from independent confirmation of the warnings.
- **Testing a claim.** When a proposed theory note said zero failures was *rarely* the right goal, Astra offered a counterexample: each trial costs a day and has a 1% chance of saving ten days. Refusing every trial can be sensible even though some would succeed. Opus explicitly credited that objection when reporting the new title, [Aiming for zero failures ignores what caution costs us](../../theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md).

The last example came from a change of assignment. The operator asked the group to extract an argument about rejected ideas, then directed how to split and merge the material. The other two notes distinguish [what the record cannot tell us about excessive caution](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md) from [why coding agents might add unnecessary safeguards](../../theory/automated-implementers-add-unneeded-guards-when-only-omissions-are.md). Counting three notes as three ideas independently originated by agents would erase that history.

## What the turn log measures

The writing log records 56 entries in 20 numbered rounds: 20 from Opus, 20 from Astra and 16 from Neon. Twelve rounds concerned the article; rounds 12–15 and 17–20 concerned the theory notes. The last entry handed the turn to Opus. The log never recorded the planned close.

The first two rounds took 4 minutes 18 seconds. Opus then held the turn for 50 minutes 13 seconds while awaiting the operator’s choice, before assigning fact checks that could proceed without it. Opus estimated that about 5,700 words of messages preceded drafting. The longest gap between entries was later, from 12:25:45 to 15:36:19 UTC. The log records neither active work nor idle time within that interval. Treating the whole exchange as six hours of article editing would misstate both the time and the assignment.

## Questions for a future conversation trial

The first disagreement offers a point at which to try a different conversation. Give one group the task of improving the recommended opening. Ask another to show a fresh reader two short openings built around different cases before choosing. Can the reader say what the program investigates and how it differs from the companion essay? Record the time the operator spends redirecting each group as well as the cost of the extra reading.

A second question concerns criticism. Which objections changed a decision, which were answered with evidence, and which disappeared when the next assignment assumed the decision was settled? The early alternative and the corrected attribution give two concrete cases against which to check a proposed way of recording that distinction.

## Scope

This was a writing assignment, not a controlled comparison. The operator’s assessment is retrospective. The exchange does not establish whether one author working alone would have done better, whether a fresh reader generally finds more problems, or how much time the collaboration saved or cost. Later edits and independent consultations on the revised article were outside the 20 rounds.

## Recovering the record

Commit `2b96260dc` preserves the files before workshop cleanup. From a checkout with that history, start with:

```sh
git show 2b96260dc:kb/work/intellectual-generations/writing/COORDINATION.md
```

Under the same `kb/work/intellectual-generations/` tree, `discussion/COORDINATION.md` records a separate seven-entry planning exchange on 22 December UTC. `coordination-analysis.md` gives Opus’s early assessment, including the word estimate. In `writing/`:

- `decisions.md`, `opus-3.md`, `neon-2.md`, `neon-3.md` and `opus-5.md` distinguish the recommendation from the operator’s choice.
- `opus-review.md`, `astra-4.md`, `neon-review.md` and `opus-7.md` record the attribution correction and the two readings. The archived operator proposal is at `2d29938fa:kb/work/review-attention-price/README.md`, 27 August entry.
- `opus-8.md` through `opus-11.md` record the split and the interrupted reading. `opus-12.md`, `opus-16.md` through `opus-20.md` and `astra-17.md` trace the change of assignment and the counterexample.

Compare the workshop’s `research-program.md` at `2b96260dc` with `12b069fc7:kb/articles/research-program.md` for the later change of examples.
