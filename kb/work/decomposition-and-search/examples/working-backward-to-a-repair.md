# What can travel backward from a failed requirement?

A reviewer wants fewer false approvals without losing any correct approvals. A trainer wants to reduce a loss. Both can work backward through component rules. In what sense is backpropagation a special case, and where does the comparison fail?

## Start with the possible repairs, not the failed execution

Let `x` be the current implementation, `e` an available edit (possibly a patch with several changes), and `Fₓ(e)` the outcomes after applying it. Include the cases we must preserve as well as the failing case. If acceptable outcome tuples form a set `G`, the repairs are exactly `Fₓ⁻¹(G)`. For deterministic stages `Fₓ = g ∘ h`,

```text
Fₓ⁻¹(G) = h⁻¹(g⁻¹(G)).
```

This works without inverses or differentiability. Pulling back an intersection of requirements gives the intersection of their pullbacks. Pulling back alternatives gives a union. An empty set proves impossibility only for the specified edits, cases and model. A nonempty set is not yet a method of finding a member.

The [practical credit-assignment problem](../../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md) starts earlier: for a store of interacting instructions, we might lack both a trustworthy account of the uses and rules for their effects. Even with such rules, [decomposition-based answerability](../../../theory/definitions/decomposition-based-answerability.md) asks what a particular inspector can actually derive within budget.

The subscript matters. Propagating requirements through the running checker back to its **input** might tell us which evidence would earn approval. We want to know which **edits** make the checker reach the right verdicts. The computation must include how edits supply settings to every use. Otherwise the backward calculation solves a different problem.

## A backward calculation that constructs a patch

A handbook validator approves an entry when either an automatic check passes or a manual exception applies. Three switches enable approval routes: `a` for a broad automatic rule, `b` for a narrower rule, `c` for an exception. Assume the following matches are fixed independently of which routes are enabled. The only edits toggle switches. Start at `(1,0,1)`.

| Entry | Approval condition | Required verdict |
|---|---|---|
| Incorrect quotation | `a OR c` | Reject |
| Correct quotation | `a OR b` | Approve |
| Reviewed exception | `b OR c` | Approve |

Work backward. Rejection forces `a = c = 0`. Keeping the second approval now forces `b = 1`, which also preserves the third. The unique repair is `(0,1,0)`. The failed case alone points only toward disabling two routes; nothing on its execution path calls for enabling `b`. A requirement on a case **that already passes** supplies that direction.

There is even a safe live order if the two existing approvals must be maintained while we remove the false one: enable `b` first, then disable `a` and `c`. Under the score “number of correct verdicts,” no single first toggle improves the score. Enabling `b` is [neutral](./when-does-a-neutral-edit-help.md); disabling either other switch loses an approval without eliminating the false one. A strict single-edit hill climber cannot begin. No gradient analogy was needed to construct a direction.

## Where local backward messages lose information

Suppose instead the two approval routes receive flags `u,v`, and approval requires exactly one route to fire. The acceptable pairs are `{(1,0),(0,1)}`. Project this requirement onto either flag and both values are allowed. Passing those two lists upstream independently loses the whole restriction.

If one setting supplies both flags, the binding is `w ↦ (w,w)`. The exact preimage is empty. The two lists would accept every setting. This is the same failure as exchanging pieces of independently valid solutions without [checking the combination](./when-is-recombination-safe.md). A requirement can be sent as independent allowed sets exactly when it is the product of those sets, on the full domain. On a restricted upstream image it suffices that they agree there.

## An exact bridge to backpropagation

A real-valued loss `L` describes a family of requirements: for every threshold `t`, ask whether loss is at most `t`. Pull the loss backward through a stage `h` by composing it with `h`. Then

```text
{z : (L ∘ h)(z) ≤ t} = h⁻¹({y : L(y) ≤ t}).
```

So carrying the entire loss function backward carries all its threshold requirements exactly. It can be as expensive as keeping the whole downstream computation. Backpropagation ordinarily carries much less: at a specified point, the **linear part of the change in loss**.

For differentiable `h` at `z` and `L` at `h(z)`, write `J` for the Jacobian of `h` and `g` for the downstream loss gradient. The first-order changes predicted to lower loss obey

```text
gᵀ(Jδ) < 0    if and only if    (Jᵀg)ᵀδ < 0.
```

Thus `Jᵀg`, the vector used in reverse-mode differentiation, describes the exact preimage of a strict half-space **under the linearized stage**. Successive stages multiply these transposes in reverse order. A scalar loss threshold on a linear prediction remains a single linear inequality through any number of linearized stages. This is why one vector can suffice here where independent lists failed for the flags: the vector represents a joint condition on all coordinates, not separate permissions for each.

The sign test alone does not determine the vector's magnitude. Carrying the differential preserves predicted changes, not just which directions pass. Choosing a particular step still needs available directions, a scale and a rule for trading them off. With several requirements one may need several inequalities. Summing their gradients need not preserve their intersection.

## How much of the backward calculation can we reuse?

Combine this with the [interface question](./derive-an-interface-from-future-questions.md). Suppose we must summarize the effect of an edit `δ` before learning which of several downstream losses matters. At a fixed operating point let the rows of `G` be their gradients transposed. The vector of predicted changes is `GJδ`. Can we send fewer numbers than there are losses or parameters?

For **linear** messages `Mδ`, the minimum number of real coordinates is `rank(GJ)`. If `Mδ = 0`, the receiver cannot distinguish the edit from doing nothing, so `GJδ` must also vanish. Thus the kernel of `M` lies inside that of `GJ`, giving the lower bound by rank–nullity. Conversely, use a basis of the rows of `GJ` as the rows of `M`. The receiver reconstructs each predicted change by a linear combination. The receiver must know those coefficients; we are counting the message per edit, not the cost of constructing the basis.

For example, if two losses have backward gradients `(1,1)` and `(2,2)`, one number `δ₁ + δ₂` suffices. Add a preservation condition with gradient `(1,−1)` and we need two. The discarded direction `(1,−1)` now matters. In general a later loss can be answered from the minimum summary precisely when its backward gradient lies in the retained row span. Otherwise some two edits that looked identical give different predictions.

This is the linear counterpart of finding two sources with the same stored message and different answers to a new question. A hundred distinct downstream demands could require just one independent distinction at the input if the binding makes their backward gradients proportional. The calculation does not bound storage for exact finite changes or for a different operating point.

## Where the bridge ends

At zero the losses `1 + z²` and `1 − z²` have the same value and derivative. On `[-1,1]` only the second admits a change to loss below one. An empty strict first-order descent set is not an empty repair set. Conversely a strict first-order direction for a differentiable loss gives improvement for sufficiently small positive steps along it, not necessarily for the available finite edit.

The common operation is working backward through a composition. The special advantage of the differentiable case here is a compact representation closed under the local calculation. A comparable question for debugging is: **which families of requirements stay cheap to represent as they travel backward through the actual components?** The three switches were easy because the rejection forced values. A large disjunction of alternative repairs need not collapse that way. No general efficiency or equivalence of learning algorithms follows.

[Other examples](./README.md) · [Shared settings and paths](./shared-parameters-and-paths.md) · [Choosing a step](./direction-without-a-global-score.md)
