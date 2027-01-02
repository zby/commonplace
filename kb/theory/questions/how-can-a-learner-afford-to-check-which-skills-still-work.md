---
description: "As a KB agent learns new searches, what does it cost to check that it still flags repeated errors? A comparison between learning by constructing programs and learning by fitting weights."
type: types/note.md
traits: [has-comparison]
tags: [learning-theory, continual-learning, artifact-analysis, self-improving-systems]
---

# How can a learner afford to check which skills still work?

Suppose a learner acquires a skill a day. How soon will it spend most of the day checking that the old ones still work? Even if it can rerun every old test in an instant, **learning a new skill can put an old one to a use nobody has tested.**

Can it still rely on the old skill in that new combination? A learner that constructs programs might discover rules along the way that let it answer for many combinations at once. Could that give it an advantage over a learner fitting weights to the same tasks, even when both systems have grown too large to survey?

## Did we miss it twice or write about it twice?

Imagine a KB agent that counts how many reviews missed a particular error. If it counts two or more, it proposes changing the review instructions. Otherwise it stays silent.

At first it searches an archive with one report per review. Then it learns to search incident summaries too. A summary can reveal a miss absent from the archive. It can also describe a miss the agent already found. Assume each match describes a genuine miss of the error. What’s in doubt is whether two matches describe the same miss.

Each time the agent adds a search, we have the same question. **Will it propose a change exactly when the matches describe at least two different reviews that missed the error?**

If we just want examples to read, we might tolerate duplicates and correct the agent as we go. Even when the count matters, we can check the evidence behind each proposal before changing the instructions.

But what if there were just two misses and the agent mistakes them for one? **The proposal never reaches us.** There’s nothing in our queue to correct. We could test the new search with a pair of reviews we know are distinct. That might expose a lost proposal.

Before we rely on the count, can the agent settle the proposal question even for combinations we haven’t tested? What can it infer from the rules of each search and the way it combines their results?

## What can the agent learn from the proposals we see?

Suppose the agent adds the counts from the two searches. It brings us proposals for two different errors, each backed by one report and one summary. We confirm the first: the documents name different reviews. We reject the second: both documents name the same review.

Taking the highest count from any one search would eliminate the false alarm. Replaying the case we confirmed shows that it would also suppress a good proposal: each search found just one miss.

Suppose the KB gives each review a unique identifier in a shared register. The agent tries two repairs that get both cases right. One uses the archive as its reference. For each additional search it skips matches whose identifiers appear in the archive results, then adds the remaining count to the total. The other collects the identifiers from all searches into one set and counts its members.

Now the agent learns to search appeals. For one error, a summary and an appeal name the same review. No report mentions it. The first repair counts two misses and produces another false alarm. If the agent keeps the method that handles this new overlap without another patch, [recurring interference favours changing how the searches combine](../recurring-interference-can-favour-changing-how-parts-combine.md).

The agent could also patch the first repair by ignoring appeals whenever a summary mentions the error. That gets all three cases right. Now change just one fact: the summary and the appeal name different reviews. The patched agent stays silent.

Set union rules out that loss. If every match contributes its review’s identifier to the same set, a repeat adds nothing and a new identifier never displaces an earlier one. The summary and the appeal now count for two, in either order. **A repair chosen to stop false alarms can also prevent the silent loss of a valid proposal.**

## Does constructing a program help?

The KB supplied unique review identifiers. The set operation already discarded duplicates. What the agent learned was to put the identifiers from every search into one set before counting. The failures explain why it might keep that repair, not how it came up with it.

A learner fitting weights could use the same identifiers and set operations. If it learns to select the same counting routine for every input and can check that choice, the argument works just as well. It needn’t reconstruct how training selected the routine.

In constructing a program, the learner can leave an explicit instruction to insert every matched identifier. That gives it a rule to reason from on the next change. If the same behaviour results from many weights acting together, the learner may have to [recover that rule from the computation](./how-do-llms-differ-from-interpreters-and-compilers.md#2-white-box-executor-inspectability-depends-on-usable-intermediate-rules-rather-than-exact-primitives) or find another argument. Conversely, as a program acquires exceptions, [tracing every route to the reported count can become unaffordable](../symbolic-specification-does-not-guarantee-affordable-inspection.md).

In the time available, can each learner settle the question about proposals by reasoning from [the rules of the parts and how they combine](../definitions/system-decomposition.md)? That’s the question of [decomposition-based answerability](../definitions/decomposition-based-answerability.md). Checking which identifiers reach the set and checking that its size alone controls the proposal are steps towards one answer.

## Scope

The argument covers the reviews the searches find. Suppose the KB copies each review’s identifier into every account of it. The agent starts a fresh set for each error. One routine takes each match as it arrives and inserts its identifier before the next match can overwrite the result. The only way a search can affect the set is by submitting a match to that routine.

The agent checks that the new search submits all and only its matches for this error through that routine. If the earlier searches still work as before and the proposal test still counts the completed set after all searches finish, the agent can reuse the earlier checks. It needn’t compare the new matches with those of every earlier search.

But suppose appeals carry their own numbers. Mapping them to the right reviews may require comparing accounts across all the sources. In that case the work has moved into assigning identifiers.

Suppose the searches turn up just one report of a miss. The agent now learns to search old correspondence and finds a letter describing the same error without naming the review. **Did we miss it twice?** If the agent assigns the first review’s identifier to a second review, it counts every identifier correctly and the proposal still never reaches us.

With two reviews already on record, the agent’s judgment about the letter wouldn’t affect whether it proposes a change. Here that judgment decides the matter. For every additional error where an ambiguous account could be the second miss, another decision turns on the very judgment the counting rule leaves open.

Adding appeals gave the agent a reason to adopt a rule that can make later checks cheaper. Adding correspondence can make it harder to justify staying silent.

As both learners add the same searches, does constructing programs keep the cost of checking the proposal rule lower than fitting weights does? For either learner, could the number of questions we can answer cheaply keep growing while fewer and fewer of them are the ones we need answered before we act?

Both questions hold the sequence of searches fixed. Letting a learner choose which searches to add raises a further question: if it favors sources it can check cheaply, would it still take on the correspondence search when it could keep adding sources whose accounts already carry review identifiers? If it would not, the proposal rule stays cheap to check while the letter that could supply the second miss goes unread — and whether program construction and weight fitting differ in that bias remains open.

---

Relevant Notes:

- [Work with new partners can renew a premise for later revisions](../work-with-new-partners-can-renew-a-premise-for-later-revisions.md) — extends: having to work with a new partner can reward keeping a restriction that simplifies later checks, even when the skill runs alone.
- [Removing redundant work can make the same change harder to check](../removing-redundant-work-can-make-the-same-change-harder-to-check.md) — contrasts: each speedup can leave one more program to inspect when a shared input changes.
- [When do we need decomposability?](./when-do-we-need-decomposability.md) — contrasts: when forgetting old skills or sampling performance can serve instead of reasoning from parts.
