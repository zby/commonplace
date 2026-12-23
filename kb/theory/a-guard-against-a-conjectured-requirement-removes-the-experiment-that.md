---
description: "A precaution can prevent the very observation that would show it is unnecessary. Why bug-focused reviews favor such guards, what evidence survives, and when to accept the loss."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [llm-reliability, evaluation, learning-theory, goal-prioritization]
---

# A guard can hide the evidence that would show it is unnecessary

A knowledge base rebuilds its search index after every edit. Rebuilding
once an hour would be cheaper, but the implementer worried that an editor
who couldn't find a newly added note would write it again. Nobody asked
for immediate indexing.

The guard works. An editor searches for a note added five minutes ago,
finds it and moves on. But what would the editor have done if the search
had come up empty? Written a duplicate, or checked the list of recent
additions and found the note there?

Without the guard, an editor taking that second route would give us an
example of how the delay can be harmless. With the guard, neither kind
of editor has a reason to take the next step. Even a log of every search
that benefited from immediate indexing can leave the two explanations
indistinguishable. A year of successful searches need not bring us any
closer to knowing whether we can afford to rebuild less often.

**The guard can cost us a way to discover that we could do without it.**
That cost is separate from the work of rebuilding the index. It arises
because the precaution changes what people have occasion to do, including
the behavior that would have challenged the implementer's assumption.

## Which evidence does the guard remove?

The implementer made two guesses: a search would miss a new note, and
the miss would lead to duplicate work. Running the query against an older
index can test the first guess. It cannot tell us how the editor would
respond. As in [other tests of competing explanations](./competing-causal-theories-can-guide-distinguishing-experiments.md),
ask where the predictions differ. If they differ only in the response
to a missing result, always supplying the result removes that test.

Sometimes we know the response independently. Then a record of what
the guard blocked can settle the question even though we never observe
the harm.

Suppose a checkout uses a cached price. A guard substitutes the amount
currently owed before passing the price to billing. Every customer pays
the right amount. Would anyone have been overcharged without the guard?

Consider the first checkout after installation. The log shows a cached
price of $20, an amount owed of $15 and a charge of $15. We can check two
facts independently in the code: without the substitution, billing would
receive the cached price, and billing charges exactly what it receives.
Assume the guard has no effect on the request or either price before it
makes the substitution.

The log establishes that a stale price reached a real checkout and that
the error was in the customer's disfavor. The billing rule tells us the
consequence: **without the guard this customer would have paid $5 too
much**. We never passed the stale price to billing, even in a test. Nor did
we learn how billing works from the correct charge. We needed that
knowledge to interpret the log.

The same record cannot tell us whether the overcharge would have cost
the shop a customer. As with the editor, the missing evidence is how a
person would have responded.

## When zero is informative

Suppose a lock counts every attempt to enter a handler while another
call is inside. Over a fixed workload the count is zero. If the lock and
counter do not affect the timing of calls before the first conflict,
there would have been no overlap on that workload without the lock.
Any first overlap would have reached the counter. We need not know what
two overlapping calls would have done to rule out harm from overlap here.

If the count is positive, it need not tell us whether concurrent writes
would have destroyed anything. And if taking even an uncontested lock
changes the timing enough to prevent an overlap, zero no longer settles
the question. The absence of a conflict is evidence only to the extent
that we know how a conflict would have become visible.

## How a guard can make itself necessary

Even replaying a log can make an unnecessary guard look indispensable. Suppose a publisher replaces
an old cached file as soon as a new format appears. A reader application
then retires the old decoder because it has gone unused. Replaying a later
request against the old cache makes the file look unreadable. Yet without
immediate replacement the application might have kept using the decoder.
The replay removed the guard from the publisher but kept its effect on the
reader.

An implementer who adds or omits the guard settles a question the task
left open. That [commitment creates new ground truth](./commitment-not-derivation-creates-new-ground-truth.md).
Once clients depend on immediate replacement to retire decoders, removing
the guard today can break them even if adding it was unnecessary at the
time. In the other direction, clients that have learned to tolerate stale
files may no longer need a guarantee they once lacked. Sean Goedecke
[warns that unrequested requirements can accumulate](../sources/sean-goedecke-what-requirements-dont-you-have.ingest.md).
Dependence on a guarantee is one way that could happen.

The two choices also tend to produce different feedback. A lost update
can prompt a complaint that points to a particular write. The work of
maintaining a lock can spread across dozens of later changes, none of
which identifies the lock as the source of the extra effort. I expect
teams to trace harm to a missing guard sooner and more reliably than
they trace maintenance costs to an unnecessary one. Teams that routinely
attribute both costs equally promptly and reliably would count against
this expectation.

## Why test-selected implementers add guards

Two mechanisms push an automated implementer toward the guarded branch, and
they compound.

The first is missing information. Whether a stale read is acceptable may
be a decision only the owner can make. When [the implementer cannot infer
the owner's tolerance](./fix-what-the-executor-cant-determine-not-what-it-will.md),
silence leaves a gap in the commission. That alone does not tell us which
way the implementer will lean.

The second is what the implementer's tests and reviewers reward. If they
penalize a missed edge case immediately but rarely charge for extra
machinery, the perceived cost of a guard approaches zero. Even a remote
possibility of harm can then justify adding it. An instruction to make no
mistakes raises the apparent cost of omission without raising the cost of
carrying the guard. The ability to [solve only the problems the system
has](./weakly-discriminated-qualities-tend-to-be-underselected.md) gets
little reward.

[Goedecke reports](../sources/sean-goedecke-what-requirements-dont-you-have.ingest.md)
that about half the large generated changes he reviews introduce a
requirement he did not specify. Examples include a mutex to keep
semi-related data in sync and a mid-flight recheck of data already
checked. These observations motivate the explanation. They do not
establish how often other reviewers see this or separate the effects of
missing instructions from those of the tests.

## What to weigh before adding a guard

Ask what would persuade the owner to drop the guard later. Would that
evidence still arise once the guard was in place? For the index, counting
searches that would have missed is useful. But if there are many, the
owner may still have to try a slower refresh and observe how editors cope.

Compare the cost of carrying the guard with the cost of finding out
whether it is needed. When [a mistake is cheap, observable and reversible](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md),
omitting the guard may be the simplest informative test. A single
trouble-free run still says little if the occasion for failure never arose.

When a live mistake would be expensive, ask what evidence we could keep
while protecting users. The checkout needs the two prices and a reliable
account of billing. A publisher could leave the old file in place but
switch before serving any reader that reports it cannot open that format.
If those reports are exact and the check itself changes nothing for
readers, the first switch identifies a download that would have failed.
No switch before expiry means none would have failed in that interval.
This protects readability, not freshness. It is an option only if the
contents are equivalent and freshness itself was not promised.

If the available evidence under protection cannot settle the question,
a stand-in that reproduces the relevant harm may still do so. Otherwise
the owner may reasonably pay for protection and leave the question open.

Record [the decision premises that cannot be recovered from the code](./design-rationale-must-preserve-unregenerable-decision-premises.md):
which harm was conjectured, what the evidence ruled out, what protection
costs and which remaining risks the owner accepted. In particular,
distinguish “we saw no occasion for this guard” from “we saw the condition
and it did no harm.” Recording an accepted tolerance also gives the next
implementer a reason not to add the guard back.

## Scope

- The decision concerns precautions the implementer inferred. A stated
  commitment binds the implementer even if its rationale remains uncertain.
- A conclusion about one checkout or workload does not establish a future
  failure rate or show that the guard is worth its cost.
- The explanation of why test-selected implementers add guards is a
  conjecture. The argument about what guarded evidence can establish does
  not depend on it.

## Open Questions

- Whether a generation loop can be given a nonzero carrying cost for guards
  that its tests or reviewers actually enforce, for instance by scoring diff size or
  mechanism count against the stated requirements, and whether such a score
  would be gamed in the same way tests are.
- When can a parallel run of the unguarded path reproduce how clients
  would have adapted to earlier responses, rather than replaying the
  clients' responses to the guarded path?
- Whether a recorded non-requirement decays like other conversation-only
  constraints under compaction, or whether its presence in a decision record
  is enough to keep it delivered.

---

Relevant Notes:

- [What requirements don't you have?](../sources/sean-goedecke-what-requirements-dont-you-have.ingest.md) — abstracted-from: the observations of dropped requirements in real systems and of coding agents adding unrequested guards; the analysis of what a guard leaves observable is this note's own
- [competing causal theories can guide distinguishing experiments](./competing-causal-theories-can-guide-distinguishing-experiments.md) — mechanism: interventions discriminate only at values where rival graphs predict different outcomes
- [Causal layer and claim modality jointly determine which tests bear](./causal-layer-and-claim-modality-jointly-determine-which-tests-bear.md) — grounds: the extra assumptions needed to infer an unobserved outcome from a guarded trace
- [weakly discriminated qualities tend to be underselected](./weakly-discriminated-qualities-tend-to-be-underselected.md) — mechanism: why tests that ignore maintenance costs give little reason to avoid unnecessary guards
- [an author should fix what the executor can't determine, not what it will](./fix-what-the-executor-cant-determine-not-what-it-will.md) — grounds: a non-requirement is a choice the implementer cannot settle from its commission
- [ad hoc explanation can be rational when error is cheap and local](./ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md) — grounds: the cheap-and-local regime is where omitting the guard is the economical error-control policy
- [commitment, not derivation, creates new ground truth](./commitment-not-derivation-creates-new-ground-truth.md) — grounds: either resolution of the conjecture is a commitment the task did not entail
- [current-task fit alone does not warrant costly structural entrenchment](./current-task-fit-alone-does-not-warrant-costly-entrenchment.md) — contrasts: that note prices entrenchment by reversibility; this note explains how clients can adapt to either decision
- [design rationale must preserve decision premises its interpreter cannot regenerate](./design-rationale-must-preserve-unregenerable-decision-premises.md) — grounds: a guard does not record what risk the owner accepted
- [silent disambiguation is the semantic analogue of tool fallback](./silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) — contrasts: an unrequested guard is a silent resolution of the spec whose success hides that the commission left the choice open
- [A complete record of our choices can hide good ideas we rejected](./a-complete-record-of-our-choices-can-hide-good-ideas-we-rejected.md) — contrasts: a precaution can hide that it was unnecessary; a rejection can hide that the idea was good
- [Context isolation for focus conflicts with global prioritization](./context-isolation-for-focus-conflicts-with-global-prioritization.md) — contrasts: a local implementer can miss competing uses of a complexity budget even when reviewers do charge for guards
