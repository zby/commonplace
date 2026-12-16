# What can diagnosis and backpropagation read from the same paths?

A generator proposes handbook rules. A reviewer judges the proposals. Both call the same model with weights `W`, under prompts `p` and `r`. Does editing the generator leave review unchanged?

## First fix the question

Let `q` be the reviewer's response distribution for **each supplied proposal** `a`. Hold all other external inputs fixed. Feed `a` to the reviewer in place of the generator's output. A change in the overall rejection rate need not mean `q` changed: the generator might have started sending worse proposals. Conversely, identical rejection rates tell us nothing about a proposal neither generator ever sends.

The component-local settings are `(Wg, p, Wr, r)`. One implementation binds `(W,p,r)` to `(W,p,W,r)`. Another stores `Wg` and `Wr` separately. Equal initial values give the same responses under identical execution conditions. The runtime flow of proposals can be identical even though the bindings differ.

| Implementation | What remains after supplying the same proposal? | What to inspect after editing `p` |
|---|---|---|
| Isolated calls, no other use of `p` | Review reads `W,r,a` | No remaining route from `p` to review |
| Generator also sets a session flag used by review | Supplying `a` leaves the flag in place | The runtime connection carrying the flag |
| Prompt preparation incorporates a glossary from `p` into the review prompt | The review instruction already depends on `p` | The binding that constructs the reviewer's local settings |

A test that only replaces the proposal does not isolate the reviewer in the second or third case. Resetting the session flag would address only the second. Training on proposer examples alone does not isolate a shared `W` in any of them.

## Two calculations on one diagram

Take a finite acyclic computation with all relevant dependencies represented. Include edges from adjustable settings to their uses as well as edges carrying computed values. When asking about `q`, remove the incoming connection that supplied `a`, not other routes into review.

- **Possible dependence.** For a chosen edit, mark its source and propagate a mark if any input to an operation is marked. An unmarked output has no path from the edit. With unchanged local rules, unchanged external inputs and no hidden channels, changing only that source cannot alter the output. A mark calls for investigation; it is not proof of an effect.
- **Local direction.** For a differentiable scalar computation on such a graph, multiply the local derivatives along each path and sum the products over paths. This follows by applying the chain rule at each node. Reverse accumulation reuses the result for a shared suffix rather than listing every path. A loss derivative tells us whether an infinitesimal step increases or decreases loss to first order. Choosing a finite step is a separate decision.

For scalar nodes the shared pattern is explicit: combine successive edges by AND or multiplication, and alternative routes by OR or addition. Absence of a path gives zero derivative where defined. The converse fails: in `z − z` the two contributions cancel; in `z²` at zero the derivative vanishes even though a finite change matters. The Boolean calculation covers only one part of diagnosis. It cannot infer, for instance, that two coordinated changes preserve agreement.

For a differentiable loss `L(Wg,Wr)` with other settings fixed, tying weights gives

```text
∇[W ↦ L(W,W)] = ∇₁L(W,W) + ∇₂L(W,W).
```

The sum is over *uses*, not independently editable weights. The two uses may favor opposite directions. This identity concerns differentiable computations, not a claim that discrete handbook decisions admit ordinary gradients.

## A conflict that no step size repairs

Take a deliberately simple family whose two required outputs are the two scalar settings themselves. We want `Wg = 1` and `Wr = 0`. With separate settings the target is attainable. With tied settings it is not. For the loss `(W − 1)² + W²`, the two contributions at `W = 1/2` are `−1` and `+1`. The sum vanishes at the best compromise while neither requirement is met.

It is the equality of the two outputs throughout this family, **not** the zero gradient, that proves impossibility. Real model calls with shared weights and different prompts need not return equal outputs. The example separates knowing a path exists, calculating a local direction and establishing that the requested repair is possible.

[Other comparisons](./README.md) · [Common framework](../system-space-decomposition-and-learning.md)
