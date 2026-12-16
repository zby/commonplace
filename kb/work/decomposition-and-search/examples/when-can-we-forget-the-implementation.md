# When can we forget the implementation and still predict the next change?

A learner records only whether a writer and reader agree on a format. Does it need to remember which format they use? The answer changes when we replace mutation with recombination, even though we change neither the systems nor the property of interest.

## A description sufficient for one operation

Let the system be two bits, writer first. Record `A` for agreement (`00` or `11`) and `D` for disagreement (`01` or `10`). Each component accepts only its own format. Flipping exactly one bit, whichever one, always takes `A` to `D` and `D` to `A`. We can predict the effect of this mutation on agreement exactly from one bit of information.

Now draw an offspring from two parents. Independently at each position, copy the bit of either parent with equal probability.

| Parents | Recorded descriptions | Probability of agreement in the offspring |
|---|---|---:|
| `00`, `00` | `A`, `A` | 1 |
| `00`, `11` | `A`, `A` | 1/2 |

Even complete knowledge of how agreement changes under every single flip has not told us how to combine two agreeing parents. If we keep only agreeing offspring, it has not even told us how often the learner can accept a proposal. A record of every *accepted* offspring's agreement would hide that difference.

## A test for any proposed description

Let `d: X → Z` record what we keep about an implementation. Fix the operation, including its randomness and any background information. Suppose it takes `k` parents and produces one candidate. Ask for the distribution of `d` on the candidate, not its full implementation.

**A rule on the recorded descriptions alone exists exactly when substituting any parent by another with the same description leaves that distribution unchanged, for every choice of the other parents.** Assume all parent tuples are allowed. Otherwise the description must also tell us which tuples can be used, or we must restrict the question to allowed tuples with the same recorded inputs.

Necessity: a rule receiving identical inputs must give the same distribution. Sufficiency: pick any representative of each recorded input and apply the original operation. Substitute the actual parents one at a time. By hypothesis none of these substitutions changes the answer. This establishes that the answer is well defined, not that it is cheap to compute. For [decomposition-based answerability](../../../theory/definitions/decomposition-based-answerability.md), ask additionally whether the inspector can derive the distribution from the component rules and coupling within its budget.

For a deterministic unary operation `T`, the test reduces to `d(x) = d(y)` implying `d(T(x)) = d(T(y))`. This is a question about how the description behaves *under change*. Recovering a current verdict from it is a weaker demand.

## Keep a relation instead of more detail about each parent

In this example we do not need to restore the full formats to predict one crossover. Alongside the two agreement labels, ask whether the parents are identical. Identical parents reproduce their label. Distinct parents differ in at least one bit. That offspring bit is fair and independent of the other, so agreement has probability one half.

This is enough for the next offspring's label, not necessarily for the next mating. If we discard the offspring's bits, we may not know whether it is identical to a third parent. A learner reusing the calculation must maintain or reconstruct the relevant relation.

The [common space](../system-space-decomposition-and-learning.md) lets us compare operations without changing the property being tracked. It does **not** license collapsing implementations into one point whenever current behaviors match. A useful description of a population may need facts about pairs that a useful description of a single candidate could discard.

[Other comparisons](./README.md) · [When can parts move independently between parents?](./when-is-recombination-safe.md)
