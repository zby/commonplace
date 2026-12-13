# What do we have to know to stop doing the work twice?

A system can know exactly why it does redundant work and still be unable to tell which part to drop. Reading its own rules can help it choose. When we need a guarantee, ask: **Can we name one affordable repair that works in every situation still consistent with the evidence?**

If so, we can leave the remaining differences unresolved for that decision. If not, a reading can settle the choice by separating the possibilities into groups that each admit such a repair. We need not learn which particular situation we are in. That can change the moment someone else must check our answer.

## Which exception matters?

Suppose a knowledge base has five requests for review. It submits each twice, once through route A and once through route B. An accepted submission puts the request in a queue. The queue discards duplicates and presents the same batch, in the same order, regardless of which route delivered each request. Reviews start only then. Nobody can reliably score the resulting reviews.

Both routes accept everything except for **one refusal**: one route refuses one request. Everyone knows this; nobody choosing the repair knows which of the ten combinations it is. The rule is fixed for this batch. The goal is to deliver the identical batch for fewer than ten credits, counting investigation as well as delivery. A submission costs one credit, even when refused. We must commit all submissions before we see any receipts.

Suppose the maintainer can read one field of the exception record that the routes actually enforce. Which should it be?

- Learning **which request** leaves just two possible rules. To guarantee delivery we still have to send that request both ways. Six submissions.
- Learning **which route** leaves five possible rules. Send everything through the other route. Five submissions.

The answer that rules out fewer possibilities is worth more. It certifies a whole plan without even locating the exceptional request. And we can prefer that plan to the old one without evaluating a single review. We have kept the inputs to the part we cannot judge unchanged, not found a cheaper score for it. If the route changes review priority or a second submission buys an independent opinion, that argument fails.

## Couldn't we just try the repairs?

Compare two maintainers with the same diagnosis. Both can change the dispatch plan but not the routes or the queue. Both can test any route on any request before committing, with a reliable yes or no. A test does not deliver the request. Only one maintainer can also inspect the active exception record. For now a test and a checked read each cost one credit.

To save three submissions, we must send at least three requests just once. Suppose all tests so far have said yes. For each request we send just once we must have tested that very route on that very request. Otherwise it could be the one refusal, consistent with every answer. So three tests may be necessary. Three suffice: test A on three requests, send each through A if accepted and B otherwise, and send the rest both ways.

For *n* requests, saving *d* submissions costs exactly *d* tests in the worst case, even if we choose each test in light of earlier answers. All yes remains possible through *n* tests. No strategy using tests alone guarantees a net saving at these prices. In the example, reading the route and submitting five times costs six credits instead of ten. This is a gain in **choosing** a repair: both blanket plans were available from the start.

That price comparison is conditional. Five tests at a tenth of a credit each beat a one-credit read. A trustworthy read must include establishing that the record governs both routes and no other exception can intervene. A convenient description may not be worth the cost of checking it. And a strategy that cannot guarantee savings may still save money on average: an early refusal reveals which route to avoid.

## The field we could skip is the one to send on

Suppose I can read the live rule but the maintainer who approves changes can only run tests. My message could be wrong. I recommend sending everything through B. Testing B on one request and getting a yes does little to vindicate that choice.

Instead I send **“A refuses request 3.”** Test A on request 3. If it refuses, that accounts for the only possible refusal and certifies B for the entire batch. If it accepts, withhold approval: the proposed evidence failed, not necessarily the repair. The checker must know the one-refusal limit independently of me.

Even an ingenious one-test handoff must identify the refusal if it is to certify a net saving in every case with a correct message and never approve an unsafe plan with a wrong one. On a yes, we can safely drop just one submission, paying one credit to save one. So a successful handoff has to elicit a no. Ten different refusals require ten distinguishable messages to direct the test. For my own decision I needed only A or B.

That extra detail can be worth getting. At one credit per field, a correct handoff costs two reads, one test and five submissions: eight credits, before any cost of communication. If the checker could read the live rule directly for one credit, send a pointer instead.

## One spare submission

With no new evidence, could we guarantee delivery in six submissions? Try to find two possible rules that force incompatible plans. **No pair does.** If the two refusals concern different requests, take the surviving route for each. If they concern the same request, send just that one twice. Yet no six-submission plan works for all ten possibilities. Every request would need both routes.

Looking for [two indistinguishable situations that require different responses](../../../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) can miss a need for information when several responses are acceptable. The repair must be common to the whole set, not just to each pair.

Now let receipts arrive in time for one more submission. Send all five through A and retry any rejection through B. Six credits suffice without a single test or read. No fact about the exception has become easier to discover before dispatch. What changed is that **one conditional plan** now works across all possibilities. Compare inspection with that plan, not just with guessing which route to remove.

## A tempting repair in Commonplace

[Commonplace decision 131](../../../../reference/adr/131-conformance-reviews-leave-titles-and-descriptions-to-their-gates.md) left the question “Is this title a proposition?” to a dedicated review rather than also asking it in a check of the note against its type. A request for the type check alone no longer covers that question. Suppose a request for a type check on a note that promises a claim title had to include a current judgment on that question, without asking twice in a combined review. This is a hypothetical new requirement, not a bug report.

One repair varies the instructions sent to the type reviewer. In a combined review, leave the question to the dedicated reviewer. In a type check alone, ask it. With an empty store of previous results, this assigns the question exactly once either way.

But now run the combined review first. Change only the dedicated title criterion. Then request only the type check. The [reuse rule](../../../../reference/review-architecture.md#freshness-hash-boundary) ignores the surrounding instructions and still accepts the stored type result, which deliberately omitted the question. The new instruction never runs, and the dedicated result is out of date.

Instead, if a separate review is affordable, include the [title check](../../../../instructions/review-gates/frontmatter/title-as-claim.md) in both requests and leave it out of the type reviewer's duties. [Selection already removes duplicate criteria](../../../../../src/commonplace/lib/review_workflows/criteria.py). The title result is now checked for reuse against its own criterion in either request. This preserves a review assignment, not a guarantee of good judgment.

Reading the reuse rule exposes the first repair's failure. That does not establish that we *needed* to read it to choose the second. The second works whether or not a change to the type reviewer's instructions invalidates the stored type result. What matters for that choice is whether we can afford a separate check and whether the system selects and reuses it as promised. Before paying to settle an uncertainty, try to construct the repair that would work either way.
