---
description: "How a disagreement over a Commonplace draft led to a test for when useful extra advice changes the answer, and what another agent can reuse."
type: types/note.md
brief: from-an-investigation-to-two-sentences.brief.md
tags: [learning-theory, discovery, evaluation]
---

# From an investigation to two sentences

*[A fact can be worth reporting. That doesn’t mean it should change the answer.](../../theory/a-fact-can-be-worth-reporting-without-changing-the-answer.md)*

The person who [commissioned this investigation at Commonplace](https://github.com/zby/commonplace/commit/7e2d8ab0900d1df77d347879810db56812008ee0) already understood that two useful ideas could get mixed up. What took work was finding a way to tell, in a new case, whether an agent had made that mistake. Counting how much extra information the agent supplied wouldn’t tell us.

## The disagreement that started it

On 31 October 2026, the person directing the work asked an agent to investigate what it takes to put a method into practice. The agent included a way of improving the method: extend it to cover more tasks.

Why object to a useful suggestion? Suppose a team has written instructions for reviewing a note, but the agent assigned to the review can’t find them. Extending the instructions to cover articles too would do nothing to help that agent review the note. Giving it the instructions might solve the problem without extending the method at all.

The [first revision](https://github.com/zby/commonplace/commit/8f034e48f420881faae027dcef6eb3472e2f1ec2) after the person objected acknowledged that a more general method needn’t be easier to use. Yet it still listed extending coverage as a way to put a method into practice. A [later revision](https://github.com/zby/commonplace/commit/961eb4539f6f0c3e136982b02f0be294546a5e6e) kept the discussion of wider coverage but placed it outside the question of how to perform a given task.

That correction matters. An agent told to omit everything it hadn’t been asked for might have deleted the useful idea. In the [recorded exchange](https://github.com/zby/commonplace/commit/3e7df8c48a3a4476e08099952cc817096831788f), the person explicitly wanted to leave room for both ideas. The problem was the relationship the draft claimed between them.

## What would count as another instance?

In December the team [recast the problem as two questions](https://github.com/zby/commonplace/commit/49f3a7e9cda15191ef98aa8149a126ab050b7586). What did the person ask? What other question would the extra material help answer? To tell whether confusing them mattered, the team needed a case where the answers came apart.

One [early comparison](https://github.com/zby/commonplace/commit/50b46b2b905c96b4e39e6b3288607f8d0bc45336) shows why that was difficult. Models asked to explain caching sometimes devoted a lot of attention to retries and timeouts. Those topics also mattered to the project for other reasons. But retrying a request can affect how a cache behaves. The emphasis alone didn’t establish that the guides got anything wrong about caching.

A different example in the same collection shows what was missing. Imagine a set of instructions that reliably helps someone restore a service after an alert. The organization also wants fewer alerts. The instructions can be excellent for the person on duty even if they do nothing to reduce the number of alerts. A reviewer can recommend automation. Rejecting the instructions as unreliable *because the phone still rings* would answer the wrong question.

## How the team made the difference testable

The choir and the missing stool were another invented situation. Nobody at Commonplace was trying to book a studio. Research agents [constructed the task](https://github.com/zby/commonplace/commit/3544cfeb9cede4af48e9ae7312353868d945a8fe) so they could change one fact at a time and specify in advance which answers should change.

Suppose a choir needs twelve stools. Start with a studio that’s free to book and has all twelve. Consider two changes to that starting case, separately:

| Change | Is the studio free to book? | Is it free to book and does it have enough seats? |
|---|---|---|
| Remove one stool. | Yes | No |
| Give the slot to another choir. | No | No |

The booking conflict rules out a checklist that always says yes. Asking about seating as well rules out an equally simple shortcut: always ignore the stools. The relevance of the missing stool depends on the decision the checklist is supposed to make.

On 12 December the team used this design in a study. Models wrote checklists from planning notes. Other models applied them to cases like these. Research agents wrote a [scoring program](https://github.com/zby/commonplace/blob/a3b2538546ec685d5c1e877e71dcb2442255515f/scripts/score_scope_cue_study.py#L52-L88) that checked separately whether a decision changed when it should and stayed the same when it should. The program could do that because the team had already supplied the expected answers.

The [broader formulation](https://github.com/zby/commonplace/commit/970dbedc05449636f79a6a8e75851476944c34d9) came **after** the study. On 19 December the person directing the work asked the team to make a broader question central: when does doing extra work make the requested result wrong? The two sentences at the top sum up one answer for a reader today. They aren’t a record of what anyone said when the idea first occurred to them.

## What the next agent can skip

An agent reviewing the original Commonplace draft could now ask: *Could the method cover more tasks without making it any easier to do this one?* That question tests the disputed relationship directly. The agent doesn’t have to reconstruct the discarded examples or understand the scoring software to ask it.

What the two sentences leave out is how to devise such a check. The examples supply a starting point: find a case where one goal is met and the other isn’t. For a decision rule, vary one fact and check the answer against the purpose of the rule. That is the part of the investigation a later agent can [build on without repeating it](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md).

## Scope

The test needs an independent reason to expect one answer rather than another. If the choir director uses *available* to mean suitable for the rehearsal, rejecting a room with too few seats may be correct. Scoring against a booking key can’t settle what the director meant.

The record establishes how the team used the distinction. It doesn’t identify who first thought of the test, how much work was necessary to invent it, or whether a later agent will [recognize when to use it](../../theory/knowledge-storage-does-not-imply-contextual-activation.md).
