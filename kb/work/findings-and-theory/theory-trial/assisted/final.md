# The fact that settles a repair may be the wrong fact to pass on

If I can inspect a rule that you cannot, which detail should I send you?

If you can act on my word, I can group situations that admit **the same repair**. If you have to check me, I can group situations that **the same tests can sort out**, even if they need opposite repairs. The most useful detail to send may be one I never needed myself.

## A queue that loses no requests

Suppose a knowledge base has five requests for review. It submits each twice, once through route A and once through route B. The queue discards duplicates. Reviewers receive the same batch in the same order and see nothing else about dispatch. Nobody can reliably score their work.

Of the ten submissions, exactly one would fail: **one route refuses one request**. The rule has two fields, the route and the request. Everyone knows the rule's form; any of the ten combinations could be in force. It stays fixed for the batch. We have no receipts from earlier runs under this rule.

For each request we can choose A, B or both. We cannot change the routes or the queue. We must approve the exact list of submissions before any receipts arrive. The goal is to deliver the identical batch for fewer than the current ten credits, counting investigation as well as dispatch. Each submission costs one credit, even when refused.

As maintainer I can read one field of the live rule for one credit. The price includes checking that the rule governs this batch. Which field should I choose?

- **The request** leaves just two possible rules. Send that request both ways and the rest once each. With the read, seven credits.
- **The route** leaves five possible rules. Send everything through the other route. With the read, six credits.

The answer that rules out fewer possibilities is worth more. I still can't name a single request certain to have been accepted twice, yet I know which route to drop. This is a use of [reflection](../../../../theory/definitions/reflective-system.md): the system, including its maintainer, reads its own acceptance rule to change how it dispatches work.

Even a perfect assessment of the reviews produced under the old plan couldn't tell the ten rules apart. And we can prefer the repair without any such assessment, because we have preserved the inputs to the work we cannot score. That argument fails if the route affects priority or a second submission buys an independent opinion.

## Could we get the saving from tests alone?

Give a second maintainer the same diagnosis and the same choice of plans but no access to the active rule. Both of us can preview any route on any request. A preview gives an exact yes or no before approval, costs one credit and does not deliver the request.

Suppose every preview so far said yes. To send a request only once, we must have tested that very submission. Otherwise it could be the one refusal, consistent with every answer. To save three submissions we therefore need three previews in the worst case. Three suffice: test A on three requests, send each through A if accepted and B otherwise, and send the rest both ways.

With *n* requests, saving *d* submissions (up to *n*) costs exactly *d* previews in the worst case. Even if each test depends on earlier answers, the first *n* answers could all be yes: there are *2n* pairs and only one refusal. At these prices, previews alone cannot **guarantee** a net saving.

If a chance to save without ever spending more is enough, one preview will do. On a yes, send just that request once and the other four twice: ten credits including the preview. On a no, use the other route throughout: six credits.

Change the evidence or its price and inspection can lose its advantage. If we knew for free that one specific submission would succeed, we could already drop its duplicate. At a tenth of a credit per preview, five tests beat a one-credit read even in the worst case.

## If you have to check me

Now you decide the dispatch plan. You have time for two previews but cannot see the live rule. I can send one field. You know independently that there is exactly one refusal. You want a guaranteed saving when my message is right. But any message could arrive under any rule, and even a wrong hint must never cost us a review.

**I send you the request, not the route.** Suppose I say “request 3.” Try A and, if necessary, B on request 3. Whichever refuses, use the other route for the entire batch. I need not even tell you which repair I favor.

With the right hint we spend at most eight credits: one read, two previews and five submissions, assuming no charge for the message. If both accept, the hint failed. We can safely send request 3 once and the others twice, but now we have spent twelve credits. Protecting delivery against a bad hint does not protect the cost of checking it.

Why can't “A has the exception” do as well? Until you actually see a refusal, each preview saves at most its own price. You cannot count my word as evidence of safety. With two previews you can try only two of the five requests A might refuse. I could have told you the truth and still left you unable to certify a saving.

Five distinct messages are the minimum for a two-preview check here, counting every clue I send. Each message directs you to one test and, after a yes, one more. It can therefore find at most two of the ten possible refusals. The five request names suffice. With just one preview you'd need both fields to test the precise refusal.

## What makes a refusal decisive?

The test works because you know independently that the routes cannot **both** have exceptions. Knowing that every request has a working route wouldn't suffice. A could refuse request 3 and B request 4.

Now change “exactly one refusal” to “at most one.” Suppose the exception is inactive. I can see that in the live rule and safely pick either route. You can receive a perfectly accurate copy of the whole rule and still have no way to certify a saving by previews alone. Every preview will say yes. There is no refusal for even the best hint to locate.

In Commonplace a checkable failure can settle less. The [type lookup function](../../../../../src/commonplace/lib/type_resolver.py), `validate_type_path`, can look for `types/note.md` under two roots. Why not save a file check by stopping at the first hit? Send the maintainer [the test with a project copy of the library type](../../../../../tests/commonplace/general/test_type_resolver.py). A second hit at a different path must [report a collision](../../../../reference/adr/088-type-values-are-paths-on-a-two-root-search-path.md). That refutes the shortcut without selecting a replacement.

For a narrower change, suppose both candidates in the filesystem search resolve to the very same path. Which file check should we keep? For choosing the path, neither. The function collapses repeated hits on that path into one. Finding nothing also returns that path so the caller can report it missing. This argument from the return rule doesn't establish that skipping the checks preserves errors they might raise or appreciably speeds up validation.

## Who sees the evidence, and when?

Before crediting inspection, try to find **one affordable policy that works for every rule still consistent with the evidence**. In the queue, approving “read the live rule and use the unrestricted route” instead of a fixed list postpones the read until execution. It doesn't eliminate it. But if receipts arrive in time, send everything through A and retry any refusal through B. Six credits suffice without a hint or a read.

The queue kept receipts out of the reviewers' hands. That assumption matters. Suppose a judge compares two answers without knowing which is new. Only the new answer needs a fresh quotation check. A secret fair coin assigns the texts to slots 1 and 2. Another independent fair coin decides which slot appears on the left. The judge sees a receipt naming the slots checked and a record of the display order.

When both slots are always checked in numerical order, those records don't identify the new answer. Reuse the old answer's check and the receipt now names just the new answer's slot. Whether the new answer is on the left or the right, either record alone looks like a fair coin. **Together they identify the new answer every time.** The texts have not changed.

Withhold the display order until after the vote and the receipt alone is harmless, provided the shuffle is fair. If the display service puts slot 1 on the left with probability 0.9 on each independent draw, “checked 1” occurs nine times in ten when the new answer is on the left and once in ten when it is on the right. The same records remain possible. No finite sequence of displays rules out either shuffle.

To test blindness, hold the displayed texts fixed and compare the judge's **whole view**, including frequencies, under both assignments of authorship. Checking each assignment in isolation loses the very comparison we need.

When passing on a repair, ask what the recipient can rely on, then what they can establish for themselves. If they can consult the live rule cheaply, point to it. Otherwise name the observation that would settle their choice and the premise that makes it decisive. If it only rules out one option, say so. And check who else gets the message: a clue one person needs can spoil another's independent judgment.
