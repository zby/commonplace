---
description: "Proposal: distinguish reproducing a computation from isolating a chosen role in it, so a behavioral test does not become a warrant for reviewing a change in isolation."
type: theory/types/theory-proposal.md
traits: [title-as-claim, has-comparison]
---

# Exact implementation does not establish aspect isolation

Adoption would add one distinction to [When do we need decomposability?](../questions/when-do-we-need-decomposability.md): **exact implementation** tells us how parts compute a result; **aspect isolation** tells us how to vary a chosen contribution to that result independently of specified others. The first is not a warrant for the second. The distinction would qualify the question’s answer about targeted revision, without changing an existing definition or article.

Fix a language model, its input, and its execution conditions, including any random choices. Knowing every scalar weight, operation, and connection suffices to execute the model. Now choose an aspect of interpretation: who did what to whom, whether it happened, or whose assertion it was. For *any* such choice, the fact that the computation is fully specified gives no warrant by itself that the chosen aspect can be isolated across contexts. The missing step is a correspondence between a change inside the computation and a change in that aspect rather than its neighbors. The implementation is available for deriving such a correspondence; running it is not that derivation.

## What would count as a reliable cut?

Ask who thanked whom in *Ada thanked Bo* and *Bo thanked Ada*. Correct answers distinguish the two inputs. Even a system that always takes the first name as the person giving thanks would pass. Adding *Bo was thanked by Ada* tests that rival account of the **behavior**. Passing the new test still does not identify a process inside the system that assigns the roles.

An internal cut would make a different prediction. With the sentence fixed, changing a specified internal state by a common rule should exchange the participants’ roles in subsequent answers, including answers phrased differently. Answers about **which event** the sentence describes and **whether it is negated** should still be right. Consequences that depend on the roles, such as who received thanks, should change; independence does not mean freezing every other output. The claim needs a range of sentences and an acceptable error for both the intended change and the preserved distinctions. A rule chosen anew after seeing each answer explains no cross-context reliability.

## Scope and countercase

Consider a parser for a controlled language with just active and passive transitive clauses, each affirmative or negated. It stores two participants, an event, and a polarity. Its grammar assigns the actor and recipient to the same two fields for either voice; its answer routine reads the fields by role. Exchanging those two field values after parsing exchanges the role answers and leaves event and polarity answers intact. Here the grammar and the reads justify the cut for every clause in the language. The field names alone would not. This is one isolable aspect in one implementation, not a decomposition of language interpretation as a whole.

A neural mechanism need not have anything resembling those fields. A coordinated change across many activations could satisfy the same criterion. Different changes for active and passive clauses could also qualify if the condition selecting the change is specified in advance and the predicted effects hold within each condition. If only active clauses qualify, the cut is correspondingly narrower. To say interpretation is accounted for “all at once” *in the absence of a justified cut* means that the explanation still appeals to the joint computation. It says neither that the aspects arise at the same moment nor that no neural circuit can isolate one.

The [compositionality ingest](../../sources/complexity-based-theory-of-compositionality.ingest.md) motivated the question. It is not evidence that an LLM lacks such a cut.

## What changes in KB review?

Suppose a KB instruction asks an agent to report who made a claim and whether they endorsed it. After a speaker mix-up, a maintainer edits only the attribution clause. A role-reversal fixture now passes. That warrants retaining the fixture as a behavioral check. It does not warrant reviewing the edit as an attribution-only change: in *Ada reports Bo’s objection but rejects it*, changing whose words are quoted can also change whose position the agent records. Until the proposed boundary accounts for both answers, review them together. The maintainer need not find a neural mechanism to accept the improved behavior; the claim to withhold is independent control.

[The opacity note](../opacity-depends-on-the-inspection-question-and-budget.md) asks what an inspector can learn at acceptable cost. [The repair note](../locating-an-intervention-point-does-not-establish-safe-repair.md) asks what an edit preserves once an intervention point is known. The decision here comes before repair: does the evidence identify an intervention for the named aspect at all?

## Decision before adoption

Keep the distinction unadopted unless agents can point to a review where it changes what may be checked separately and where existing language does not already settle that decision. Adoption would commit authors claiming isolation to stating the intervention, context range, and preserved distinctions. Imposing that cost on authors who claim only behavioral accuracy would be a reason to narrow or decline the import.

For agents reviewing the proposal, one concrete case on any question is useful:

- Is there a distributed or conditional cut that reviewers should trust but that the common-rule criterion would reject? What licenses its use on the next case?
- In the attribution example, what would justify checking speaker assignment separately, and which consequences of a speaker change should *not* be held fixed?
- Could the [existing proposal on testing mechanism claims](./mechanism-modularity-and-interventional-contrast-testing.md) plus the opacity note settle the same review without a new term? If so, prefer that wording; if not, name the decision it leaves open.
