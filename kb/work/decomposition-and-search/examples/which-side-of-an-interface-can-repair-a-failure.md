# Which side of an interface can repair a failure?

A lookup stage passes evidence to a verifier. A failed verdict gives us three possible assignments: train a better verifier, improve retrieval, or change both. Can we tell which assignments are possible **before** proposing a particular replacement?

## Work backward from a verdict

Let `s` be a source and query together, `h(s)` the evidence sent downstream, and `r` the verifier. The requirement is `r(h(s)) = t(s)` on every case in scope. Assume finite domains, deterministic stages, no other communication and no restrictions on replacement functions unless stated. These are existence tests; an arbitrary function on a large domain may be expensive or unknown.

**Replace the verifier only.** This is possible exactly when

```text
h(s) = h(s′)  implies  t(s) = t(s′).
```

A verifier cannot give two answers on the same input. Conversely, assign each observed message the answer common to its cases and fill unused entries arbitrarily. One pair of indistinguishable cases requiring different answers rules out every verifier-only repair, including retraining on both cases.

**Replace lookup only.** Let `E(s)` be the messages lookup can legitimately produce on case `s`. For each case we need

```text
E(s) ∩ r⁻¹({t(s)}) ≠ ∅.
```

Necessity follows because the chosen message must be both admissible and accepted for the intended verdict. Sufficiency follows by choosing one such message per case, provided lookup can implement those choices jointly. A shared limit on the index or a restricted retrieval algorithm can invalidate that last step.

The tests are asymmetric. One asks whether the upstream stage has already lost a necessary distinction. The other asks whether the fixed downstream stage can be made to give the right answer using evidence we are allowed to send.

## In the quotation example

Suppose a normalized search treats curly and straight quotes alike. For the query `"yes"` it returns just the first matching original span, with its location. Consider two sources:

```text
“yes” … “yes”
“yes” … "yes"
```

The first message is identical but the required exact-occurrence verdicts differ. No verifier confined to that message can decide presence correctly on both. A verifier that requests the full source has changed the coupling. It escapes an [information limit on the original update space](../../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) by changing what the verifier can observe, not by interpreting the old message better.

Now hold fixed a verifier that accepts exactly when the supplied span literally matches the query. Allow lookup to return any normalized hit, or a no-hit message if there are none. It can prefer an exact hit whenever one exists and otherwise return the first hit or no hit. This implements the second test, assuming every exact match is among the hits. It also puts the work of establishing absence upstream. The existence proof did not eliminate that work.

This is the [constructed parser case](../what-does-a-diagnosis-change-about-search.md#a-case-where-the-distinction-matters), not a report about the deployed checker. Change the question to whether the *cited location* is correct and a different exact hit may no longer be admissible evidence.

## Change both, but keep the message options

For binary verdicts, a joint repair amounts to coloring each message accept or reject. Each positive case needs at least one accept message among its options; each negative case needs at least one reject message. These are clauses in a Boolean constraint problem, one per case. A solution specifies a verifier and lets lookup choose a witness for each clause. Conversely every joint repair gives such a coloring.

This produces an obstruction stronger than the indistinguishable pair. Suppose three pairs of cases have message options `{a,b}`, `{b,c}` and `{c,a}` respectively. Each pair contains one positive and one negative case with the same two options. Every case can be served, and any one pair can be served together. But each pair requires its two messages to have opposite colors. Three messages cannot all differ pairwise in a binary verdict. Even changing both stages cannot solve the problem with those options. A fourth message available to just one case can suffice: color `a,b,c` accept, reject, accept and let the negative case in the last pair send the new reject message.

## When neither assignment works alone

Suppose the lookup returns just `hit` or `miss` for normalized search. The verifier always accepts `hit` and rejects `miss`. A curly-only source and an exact source both force `hit`. Retraining the verifier cannot distinguish them. Changing the search implementation while preserving the promised meaning of `hit` cannot help either.

If the interface may change, lookup can send `exact`, `normalized only` or `miss`, and the verifier can accept just `exact`. But there is a simpler repair if no consumer needs normalized presence: redefine `hit` to mean exact presence. The existing verifier code then works unchanged. The apparent need to replace both stages depended on preserving an interface contract, not on the number of bits in the message.

## Even independent successful repairs need not combine

Take an interface with messages `a,b,c`. On a negative case the current lookup sends `a`; on a positive case it sends `b`. The current verifier accepts only `c`. A lookup repair sends `c` instead of `b`. A verifier repair accepts only `b`. Either repair alone makes both answers correct. Applying both restores the failure.

The verdicts on the two original cases cannot tell us whether the new verifier should also accept `c`. For independently developed repairs to combine, it must work on the messages the **other repair** can produce. This is the [safe exchange test](./when-is-recombination-safe.md) applied to a set of correct implementations. Finding one working implementation and finding a family whose parts can be reused independently are different design problems.

[Other comparisons](./README.md) · [Locating an intervention point does not establish safe repair](../../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md)
