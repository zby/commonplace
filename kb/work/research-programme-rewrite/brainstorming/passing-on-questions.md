# Can agents learn how to pass discoveries on to their successors?

A reviewer can ask a good question. It can also put that question in the instructions so the next reviewer asks it too. After a hundred discoveries, will every review start with a hundred questions?

**Could agents use what happened to earlier lessons to make better choices about how to pass on a new one?** A question in the instructions is one option. Agents might instead connect two records so that correcting one brings the other to someone’s attention. Sometimes they should leave an example in the history and interrupt nobody.

This is one way to investigate the [third hypothesis](../../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#3-method-change-can-agents-discover-what-to-investigate-next). The interesting result would be a change in how agents handle the *next* discovery. A better reminder for the last one would be useful but wouldn’t show that.

## A question we learned to ask

In the [revision episode](../automated-vs-role-first-revision-episode.md), reviewers proposed 21 local repairs across two notes. The operator approved patches, then asked what job each note should do. Once the operator and authors divided the work differently, they could drop whole arguments along with the qualifications those arguments needed.

The [atomicity workshop](../../note-atomicity/README.md#change-after-the-first-batch) tried a separate review of whether each note served one reader task. The operator wanted another judgment: even if the note belongs together, which parts could go? In the next batch the reviewers recommended cuts in three of four unchanged notes while still recommending that each stay together.

In the first episode the operator had to stop the work to ask about the note’s purpose. In the workshop that question came with the review assignment. The operator still had to ask for a separate judgment about cuts. We chose the notes and commissioned the reviews. We don’t know whether the extra question caused the difference, whether the proposed cuts helped readers or when it would pay to run that review in ordinary work.

## What would we want an agent to discover?

Suppose a reviewer encounters a page of qualifications. Would it ask who needs the claim they defend? If not, try following the lesson from the earlier episode into this review.

- **The reviewer never saw the lesson.** A link in the history helps only if the reviewer has a reason to follow it. Could a cluster of objections to one claim bring up the question before another round of edits?
- **The reviewer saw it but treated the claim as required.** More reminders won’t settle whether the author meant to protect the claim. Can the reviewer flag the conflict for the author without silently changing the assignment?
- **The reviewer checked and kept the claim.** Perhaps another note needs precisely the qualified version. Counting cuts would penalize the right decision.

These are possibilities, not diagnoses of the episode. To tell them apart, inspect what the reviewer received, what it was allowed to change and what readers needed later. [A review that finds no fault](./evidence-when-checks-pass.md) might leave all three stories open.

A standing question reaches every review but costs attention each time. A warning about clustered objections saves interruptions but misses a single objection to an unnecessary claim. A worked example can show why a qualification matters, but [what would prompt someone to consult it](../../../theory/promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md)? Ask [when to reconsider](./when-to-reconsider.md) in both directions: which opportunities did we miss, and which settled decisions did we reopen for nothing?

## Try a second discovery

Imagine the agents find that reviewers often need the question *before* they start proposing repairs. By the time objections cluster, much of the work has already been done. They move the question earlier. So far they’ve improved one review.

What could they leave that would help with an unrelated lesson? One possibility is a way to trace **where a decision and the information needed to make it parted company**. When did the reviewer decide to keep the claim? Who knew what the next note needed from it? Could the reviewer have checked that dependency before drafting the first repair?

Now suppose an agent discovers that an explanation in the wiki is wrong. It corrects the note, but an instruction copied the old advice. The next agent follows that instruction without ever opening the corrected note.

Could the same questions help here? When the author copied the advice, the connection was obvious but nobody knew the advice was wrong. When the editor discovered the mistake, the copy was out of sight. A link made at the first moment could alert the editor at the second, if the editor checks which instructions link to the corrected note.

That gives us places to intervene, not a way to choose among them. How often does the advice change? If changes are rare, searching for copies at correction time might cost less than maintaining links. How many copies would that search miss? What if the source is right in general but the instruction records a deliberate exception?

Here the choice isn’t where to repeat the review question. It’s whether to record a dependency, search at correction time or leave the decision to a later reader. [The lead article replacement](./memory-map.md) gives us a real case: one document link, three uses and two attributions that a redirect wouldn’t fix.

## What would change our minds?

**Who devised the method?** Start before anyone asks for a better way to pass on a lesson. During ordinary work, do agents notice a missed connection, investigate it and leave a method others could use? If a person asks for an investigation, record what the agents still had to discover. The method sketched above is our suggestion, not an observed result.

**Does the method help with a different discovery?** Once agents have devised one, compare teams using the same model, the same review instructions and the history up to the invention. Give one team the method, another no extra guidance and a third a general request to consider alternatives and weigh their costs. Allow equal time. Asking all three what to pass on tests their choices once prompted. It doesn’t test who would have stopped to ask.

**What happens to successors?** Follow the work of fresh agents as lessons accumulate. Include busy reviews where many earlier reminders already compete for attention, and tasks where the new lesson doesn’t apply.

- **Did the teams choose differently?** Record who noticed the problem, proposed the change and authorized it. If we supply the timing question ourselves, we can test its usefulness, not who would invent it.
- **Did later work improve?** Check whether readers still follow obsolete advice and whether editors mistakenly remove valid exceptions. Count the cost of the investigation, interruptions, maintenance and human decisions. A longer checklist that catches more mistakes might still lose to a simple reminder.
- **Did the method travel?** If the only gain is on heavily qualified notes, keep the local fix. If a team recognizes that a new lesson needs no reminder at all, check that judgment too. Look for missed opportunities independently rather than treating silence as success.

The copying example is a rehearsal for designing the comparison. Giving it to the teams would [supply a problem worth investigating](./what-the-test-supplies.md). For a stronger test, keep the method the agents actually devised before the next discoveries arrive. Include discoveries that don’t fit it. Would agents notice when their inherited way of investigating misses has itself become [an obstacle](./inherited-constraints.md)?
