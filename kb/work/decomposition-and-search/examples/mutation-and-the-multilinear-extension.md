# What does a gradient tell us about single-bit mutations?

Take any score `f` on `n` bits, larger being better. Fix the mutation operator: flip one bit. Can a derivative tell us the direction of improvement even though a bit cannot change infinitesimally?

## An exact correspondence

Extend `f` to the unit cube. At `p`, independently draw bit `i` with probability `pᵢ` of being one. Define `F(p)` as the expected score. At a vertex `x` the draw is certain, so `F(x) = f(x)`. In the interior, `p` describes a distribution over systems, not a new kind of fractional implementation.

Hold all coordinates except `i` fixed. Let `A` and `B` be the expected scores with that bit forced to zero and one respectively. Conditioning on the bit gives

```text
F(p) = (1 − pᵢ) A + pᵢ B
∂ᵢF(p) = B − A.
```

This is the multilinear extension: affine in each coordinate separately. At a vertex, moving from zero to one gains `B − A`, and moving from one to zero gains `A − B`. Thus for the vertex `flipᵢ(x)` obtained by toggling bit `i`,

```text
f(flipᵢ(x)) − f(x) = (1 − 2xᵢ) ∂ᵢF(x).
```

The derivative of the polynomial at the vertex gives the **exact finite gain**, not merely a first-order estimate. Among allowed single flips, choose the largest positive signed gain to obtain the best strict improvement, if one exists. Nothing says a random mutation operator calculates this gradient.

## Where the correspondence breaks

A writer and reader each use format 0 or 1. Mismatches fail. Give the compatible old pair score 8 and the compatible new pair 10:

| Writer `w` | Reader `r` | Score |
|---|---|---:|
| 0 | 0 | 8 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 10 |

Then `F(w,r) = 8 − 8w − 8r + 18wr`. At `00` either flip loses 8. Both flips together gain 2. Summing the two first derivatives misses the interaction term 18. Even the straight line toward `11` initially goes downhill: `F(t,t) = 8 − 16t + 18t²`.

Now set `u = w` and `v = w XOR r`. These coordinates describe the same four systems by writer format and disagreement. The multilinear extension in the new coordinates is `(8 + 2u)(1 − v)`. At `00` a single `u` flip gains 2. Did we just find a gradient method that can escape the old local optimum?

Only if that flip is available. The old elementary moves become flipping both `u,v` or just `v`. Neither changes `u` alone. In live service, if only one component can be deployed at a time and agreement must never break, no path connects the two compatible states. An atomic joint deployment adds a move; supporting both formats adds possible systems. A new description adds neither.

There is a second difference even before we choose an optimizer. At `u = 1/2, v = 0`, the new extension samples only `00` and `11` with equal probability, giving 9. Both original bits have marginal probability `1/2`, but sampling them independently gives all four states and an expectation of 4.5. **Choosing which coordinates vary independently changes the distribution over candidates**, even when the vertex scores are unchanged.

## The same calculation describes recombination

Give uniform crossover the compatible parents `00` and `11`. At each coordinate independently take the value of either parent with equal probability. In the original coordinates we just calculated the expected offspring score: 4.5. In the new coordinates the parents are `00` and `10`. They agree on disagreement being zero, so every offspring is compatible and the expected score is 9. There is a price: the offspring are now always copies of the parents. If we needed a mismatch to test the validator, this operator would never supply one.

More generally, for binary parents `a,b` let `p(t) = (1 − t)a + tb`. Independently inherit each bit from `b` with probability `t` and from `a` otherwise. The expected offspring score is exactly `F(p(t))` by construction. Differentiating at `t = 0` gives

```text
∇F(a) · (b − a) = sum of gains at a from flipping each bit on which a and b differ.
```

Thus the same polynomial describes the gain from one mutation, the expected score under independent crossover, and its initial direction as we increase the second parent's contribution. In the migration the initial direction is negative even though the second parent is better. If inheritance is correlated, marginal probabilities no longer suffice: choosing one whole parent at random gives the same bit marginals as uniform crossover in the original coordinates, but twice the expected score.

## What the result does not buy

The continuous extension matters. Adding `c pᵢ(1 − pᵢ)` leaves every vertex score unchanged and changes the derivative at both ends. The single-flip identity does not hold for arbitrary smooth extensions. Nor does it give a cheap way to obtain the gradient from a score oracle: an unqueried neighbor can have any score consistent with the observations so far. A cheap differentiable computation for the chosen extension would be additional knowledge.

Next question: which independently useful decompositions of a score supply such a computation, rather than merely relocating the cost of evaluating mutations?

[Other comparisons](./README.md) · [Common framework](../system-space-decomposition-and-learning.md)
