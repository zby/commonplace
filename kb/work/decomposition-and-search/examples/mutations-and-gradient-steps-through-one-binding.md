# Which mutation experiment recovers a gradient step?

A trainer changes adjustable parameters. A second learner perturbs those parameters at random and evaluates pairs of variants. When do they move in the same direction in the space of **component settings**? Keep the objective and component rules fixed. Change only how the adjustable parameters supply those settings.

## Work in two spaces

Let the column vector `u = Aθ` list the settings seen at the component calls. The matrix `A` is a fixed linear binding. Its columns say how one unit of each adjustable parameter changes the settings together. Let `f(u)` be a score to maximize and `g` its gradient at the current settings. Assume unrestricted real parameters and Euclidean gradient ascent.

The chain rule gives the parameter gradient `Aᵀg`. A step of size `η` changes the component settings by

```text
Δu = η A Aᵀ g.
```

A trainer cannot in general take the step `ηg` directly. Even when every setting is reachable, the two steps can differ.

## Replace differentiation with paired trials

Draw a vector `s` of independent fair signs, one per adjustable parameter. Test the two variants `θ + εs` and `θ − εs` for `ε > 0`. Write `v = As`. Give the tested direction a weight equal to its measured score slope:

```text
D = [f(u + εv) − f(u − εv)] / (2ε)
proposed change in θ = η D s
proposed change in u = η D v.
```

For any quadratic score, the constant and quadratic terms cancel in the difference, leaving `D = gᵀv` exactly. Since different signs have zero expected product and each squared sign is one,

```text
E[v vᵀ] = A E[s sᵀ] Aᵀ = A Aᵀ
E[η D v] = η E[v vᵀ] g = η A Aᵀ g.
```

So the expected update of this particular mutation procedure is the gradient step, including the effect of binding. For a differentiable score the identity holds in the limit as `ε` tends to zero: each directional difference converges and there are only finitely many sign vectors. No assumption about an entire training trajectory is needed.

The same matrix has two readings. It tells us how parameter gradient ascent turns a desired local effect into a change of settings. It is also the covariance of the unscaled random changes of settings. In this experiment we can learn about one by examining the other.

## A shared model, two copies and a change of units

Take two scalar settings. At the point under study let `g = (2, −1)`. Compare three bindings at that same setting, say `u = (0,0)`.

| Binding | Directions tested, up to sign | Gradient step in settings divided by `η` |
|---|---|---|
| `u = (θ₁, θ₂)` | `(1,1)` or `(1,−1)` | `(2,−1)` |
| `u = (θ, θ)` | `(1,1)` only | `(1,1)` |
| `u = (θ₁, 2θ₂)` | `(1,2)` or `(1,−2)` | `(2,−4)` |

Tying the settings removes a direction. A correction requiring that direction is [outside the effective update space](../../../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). The third binding removes none. It doubles the second perturbation and quadruples that coordinate's contribution to the expected step. The trainer gets the same factor of four: once when calculating the parameter gradient and once when applying the parameter change. A change of units is not neutral if we keep using equal step sizes and equal perturbations in the new units.

## Keep the winners but throw away the margins

For the first binding and a linear score with this gradient, the positive representatives `(1,1)` and `(1,−1)` have slopes 1 and 3. Weighting by those slopes gives the mean `(2,−1)`. Instead, always take the better member of the pair, with a fixed step length in sign units. The mean direction is now `((1,1) + (1,−1))/2 = (1,0)`. The second coordinate disappears.

Thus an exact link to gradient ascent can depend on what the learner keeps from **the very same comparisons**. The result is not about mutation generally. Nor is the mean update a guarantee about an individual trial, its evaluation cost or the expected score after many updates.

[Other comparisons](./README.md) · [Why shared derivatives add](./shared-parameters-and-paths.md) · [What a preference alone determines](./direction-without-a-global-score.md)
