---
description: "Conjecture about unrequested locks and repeated checks in generated code: silence about what the owner tolerates leaves a choice, and lopsided testing tilts it. Suggests two remedies"
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [llm-reliability, evaluation, goal-prioritization]
---

# Automated implementers add unneeded guards when only omissions are penalized

A **guard** here is code that protects against something going wrong, such as a lock or a repeated check. When a coding agent isn't told whether a guard is needed and doesn't ask, it has to choose. **We conjecture that, when the task doesn't say, agents usually add more unneeded guards if only a missing guard is penalized than if an unnecessary one is penalized too.** "Usually" means for most models and projects, comparing how often it happens across many tasks. One exception wouldn't refute it.

Suppose an agent writes a page that shows cached data. The task doesn't say whether the data may be a few minutes old. If the agent leaves out a freshness check and a test expects one, the work is rejected. If it adds a check nobody needed, every test still passes. Adding the check is the safer choice for the agent, even if the owner would have been happy with older data.

## Why the choice leans one way

Two conditions work together:

- **The task leaves a gap.** Perhaps only the owner knows whether old data is acceptable. If [the implementer can't work that out](./fix-what-the-executor-cant-determine-not-what-it-will.md) and must go ahead without asking, it has to guess. This explains why there is a choice, but not which way it goes.
- **The two mistakes are penalized differently.** If a missed edge case is penalized and extra machinery isn't, even a small chance that a guard is expected can tip the choice towards adding one. Telling the agent to make no mistakes could add to this, if it leads the agent to avoid omissions but not extra guards.

A check that can't tell simple code from overprotected code [does little to select for simplicity](./weakly-discriminated-qualities-tend-to-be-underselected.md). Here the effect may be stronger, because the check also gives the agent a reason to add a guard whenever one might be expected.

The penalties could work in two ways. Training against tests may give a model a lasting habit of adding guards. Or the agent's output may depend on what it has been told about the project's tests and reviewers. We don't know how much each contributes. It matters, because a project can change its own reviews but not the model's training.

The same imbalance may continue after the code is accepted. We expect teams to trace harm to a missing guard sooner than they trace maintenance costs to an unneeded one. A lost update can prompt a complaint about a particular write. The work of maintaining a lock is spread across many later changes, and none of them points to the lock. A guard can also [leave no sign that it wasn't needed](./even-complete-records-may-not-show-that-we-were-too-cautious.md).

## What the evidence shows

Sean Goedecke, a software engineer who writes about working with coding agents, reports: "About half the time I review a large AI-generated change, I notice some unnecessary requirement that makes the diff more complex" ([Goedecke](../sources/sean-goedecke-what-requirements-dont-you-have.ingest.md), verbatim). One of his examples is a lock: "it’s not uncommon for an LLM to casually introduce a mutex or other concurrency mechanism to ensure that two pieces of semi-related data are kept in sync, even if not told to do so" ([Goedecke](../sources/sean-goedecke-what-requirements-dont-you-have.ingest.md), verbatim).

That is one reviewer's experience, without counts. He is describing unnecessary requirements in general, and guards are among his examples. He also offers an explanation close to ours: models trained to satisfy a grader, and lacking business context, treat hypothetical requirements as bugs. Our conjecture builds on his. We know of no test of either.

## What would count against it

The conjecture predicts a difference between two conditions: only omissions are penalized, or both mistakes are. A fair comparison would work like this:

- **Same tasks, same model, same resources.** The tasks leave the need for a guard open.
- **Decide first which guards are unneeded.** Before anyone sees the code, the owners say what they would tolerate.
- **Look at the first proposal.** Count the share of tasks on which it contains an unneeded guard. If we counted only accepted changes, a stricter review could lower the number just by filtering. Count revisions after feedback separately, and also the times the agent asks instead of guessing.
- **Make the second penalty big enough to matter.** If a missing guard means rejection and an extra one only a mild remark, adding a guard may still be the safer choice.
- **Vary one cause at a time.** To test a project's reviews, change the reviews the agent is told about. To test training, compare models trained under the two conditions. Finding no effect of one doesn't rule out the other.

**If the share is about the same in both conditions, that counts against the conjecture for the cause we varied.** Adding a condition with no penalties would show whether penalizing omissions creates the lean or only leaves it uncorrected.

A rival explanation is that agents copy guards from nearby code, whatever the reviews reward. We could test that by varying the nearby code as well.

The claim about what happens after acceptance is separate. Teams that trace both kinds of cost equally promptly and reliably would count against that one only.

## What follows

If the conjecture is right, there are two places to act. We can tell the agent what we will tolerate, for example that data may be five minutes old. That removes the need to guess. It may not overcome a habit from training, or stop an agent copying guards from nearby code. We can also make unneeded guards cost something. Reviewers can look for protection the task didn't ask for, and ask what harm it prevents. Only guards that prevent no harm, or only harm the owner would accept, should count against the change. That can filter unneeded guards out. It will change what the agent proposes only if the agent is told about it and responds, not if the habit comes from training alone.

## Scope

- Nothing in the argument about project reviews is special to agents. We'd expect people judged the same way to lean the same way. The title names automated implementers because the reports we have are about them, and because training against tests applies only to them.

## Open Questions

- Could tests or reviewers enforce a cost for unneeded guards, for instance by counting mechanisms that no stated requirement explains? Would agents learn to satisfy the count without making the code simpler?
- If an owner states a tolerance only in conversation, it may be lost when a long conversation is summarized to save space. Does writing it in a decision record prevent that?

---

Relevant Notes:

- [What requirements don't you have?](../sources/sean-goedecke-what-requirements-dont-you-have.ingest.md) — abstracted-from: the observation of unrequested requirements and the suggestion that training against a grader produces them
- [Aiming for zero failures ignores what caution costs us](./aiming-for-zero-failures-ignores-what-caution-costs-us.md) — exemplifies: penalizing only omissions leaves out what caution costs
- [Silent disambiguation is the semantic analogue of tool fallback](./silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) — contrasts: that note is about the agent not saying that it made a choice; this one is about why the choice leans towards guards
- [Context isolation for focus conflicts with global prioritization](./context-isolation-for-focus-conflicts-with-global-prioritization.md) — contrasts: that note is about a worker who can't see what else competes for attention or complexity, which adds to the imbalance described here
