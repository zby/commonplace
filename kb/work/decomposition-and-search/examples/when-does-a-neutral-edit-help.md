# When does a behavior-preserving edit help learning?

A refactoring can preserve every answer the system gives and change which answers a learner can reach next. But if the learner can refactor later, why pay for it now? Compare an editor changing shared rules with a trainer changing the factors of a linear map. Hold each learner's operations fixed.

## One rule or many copies?

Eight handbook procedures independently contain the same rule. A refactoring replaces the copies with references to one definition. Assume exact substitution at use time, with no change of context, priority or exceptions. The observable behavior here is the rule each procedure applies, not its retrieval cost. For prose instructions, even this equivalence would need checking.

A new requirement arrives: exactly `k` of the eight procedures must adopt a new rule. Count local edits within each arrangement, before any further refactoring. Changing one rule or replacing one reference by a local rule costs one. The learner can prepare a patch offline. Compare serving this one request, with no requirement about how many references remain afterward.

- With copies, change the `k` affected sites.
- With references, either replace those `k` references by the new rule or change the definition and give the other `8 − k` sites local copies of the old rule.

The minimum with references is `min(k, 1 + 8 − k)`. Leave the definition alone and each changed site needs an edit. Change it and every unchanged site needs one. Both bounds are attainable.

| Sites changing | Copies | References | Edits saved before refactoring cost |
|---:|---:|---:|---:|
| 1 | 1 | 1 | 0 |
| 4 | 4 | 4 | 0 |
| 5 | 5 | 4 | 1 |
| 8 | 8 | 1 | 7 |

Sharing helps here because the editor can **also break sharing**. Without local overrides a mixed request is impossible until the editor changes the arrangement. With a reliable bulk replacement operation on the copies, the advantage for `k = 8` can disappear. With live deployment the order of the edits matters: install the old-rule exceptions before changing the definition.

One change to a shared definition can still require checking all eight callers. The [bounded-impact condition for localized retention](../../../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md) distinguishes the cost of making this edit from the cost of validating it. Neither calling context nor those checks appear in the table.

If extraction costs `c`, compare `c + min(k, 9 − k)` with `k`. For this single request, extracting in advance cannot beat the policy that waits to see `k` and then chooses whether to extract at the same cost. The option to wait matters. Preparation can buy something else if the response deadline excludes extraction, the earlier work is cheaper, or inspection during extraction changes what the learner knows. Repeated requests require tracking which references survived, not multiplying the first saving by the number of requests.

## A neutral change that lets gradient descent start

Take two scalar stages `z = ax`, `y = bz`. All inputs see just the product `w = ab`. On input `1` the desired output is `1`, with loss `(ab − 1)²/2`. The trainer can update both factors by ordinary simultaneous gradient descent with fixed positive step size `η`. Write `e = ab − 1`.

```text
a′ = a − η e b                 b′ = b − η e a
w′ = w − η e (a² + b²) + η² e² w
```

Compare `(a,b) = (0,0)` and `(1,0)`. They implement exactly the same zero function, not merely the same training score. At the first point both derivatives vanish. At the second, the next product is `η`. For `η = 1` the trainer solves the task in one step. A neutral edit to the first stage made the second trainable on this example. The trainer alone cannot leave `(0,0)` by this update rule; a learner restricted to strictly improving single-factor edits cannot leave it either.

Both factorizations can represent the solution. What fails at the origin is the particular update rule, not the expressive power of the family. Compare [corrections outside the effective update space](../../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): permitting a neutral edit changes what is reachable without adding a single representable function.

Even away from zero, replacing `(a,b)` by `(ca,b/c)` for nonzero `c` preserves behavior while changing the coefficient `a² + b²` in the update. A larger coefficient can cause overshoot. For `w = 0`, `η = 1`, changing `(1,0)` to `(2,0)` raises the next product from `1` to `4`, worse than staying at zero. Neutrality says nothing about the sign of the effect on learning.

## What the two examples share

For an implementation `s`, write `B(s)` for its behavior. Is there a well-defined next behavior given just `B(s)` and the learner's operation? The [substitution test](./when-can-we-forget-the-implementation.md) fails in both examples. A change to one stored rule can affect one or eight uses. A gradient step can leave one zero function unchanged and repair another.

There is a useful converse. Suppose every allowed named edit, its availability and cost are determined at the behavior level: equivalent implementations allow the same edits at the same costs and give equivalent successors under each. Then any finite edit sequence from one can be replayed from the other, step for step. No neutral detour can reduce the minimum cost of attaining a behavioral goal if costs are nonnegative. It might still help a learner *find* that sequence if its search uses internal descriptions.

To argue that a refactoring improves reachability or cost, find where replay fails. To argue that it improves discovery even when replay succeeds, show what the new representation makes easier to infer. These are different investigations.

[Other examples](./README.md) · [Binding and gradient steps](./mutations-and-gradient-steps-through-one-binding.md)
