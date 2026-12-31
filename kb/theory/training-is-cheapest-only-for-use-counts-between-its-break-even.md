---
description: "Break-even comparison of keeping a method in a note, in model weights or in a program. Gives the program cost below which training is never the cheapest route and bounds the share of versions worth training in."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning]
---

# Cheap programs can leave no range of uses where training is cheapest

A team finds a better method and wants later agents to use it. It can explain the method in a note, train it into the model or write a program that applies it. These are the three [representational forms](./definitions/representational-form.md) in which a system can retain a change.

A note is cheap to write and costly to use. A program is costly to write and cheap to run. Training usually sits between them. **If programs become cheap enough to write and check, training is the cheapest route for no number of uses.** The cost of training does not have to rise for this to happen.

This note states the comparison, the condition and what each premise contributes. It reports no measured costs.

## The comparison

Price the *additional* resources each route consumes over the same base system. Let $F_j$ be the one-time cost of preparing, integrating and checking a version of the method by route $j$. Let $c_j$ be the mean cost per use, including finding the method, model calls, execution, checks and repairs. Let $n$ count uses of this version before it is revised or retired, across all users. With constant costs, the total is

$$
C_j(n)=F_j+n c_j.
$$

What matters is the number of uses [between revisions](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#how-many-uses-before-the-next-revision), not over the life of the project. Assume every route meets the same quality target. If occasional mistakes are acceptable, charge their expected losses to the route that makes them.

| Route | Fixed cost | Cost per use | Total at 20 uses | Total at 100 uses |
|---|---:|---:|---:|---:|
| Read a note | 1 | 5 | 101 | 501 |
| Update weights | 31 | 2 | 71 | 231 |
| Write and check a program | 81 | 1 | 101 | 181 |
| The same program, cheaper to produce | 41 | 1 | 61 | 141 |

The units are illustrative. With the first three rows, the note is cheapest below 10 uses, training between 10 and 50 and the program above 50. Replace the third row with the fourth. At 10 uses all three routes cost 51. Below 10 the note is cheapest, and above 10 the program is. Training is no longer cheapest anywhere.

## The condition

Write T for the note, W for weights and P for the program. Suppose $F_T<F_W$ and $c_T>c_W>c_P$. Training beats the note only after

$$
n_0=\frac{F_W-F_T}{c_T-c_W}
$$

uses. If the program costs no more than training at $n_0$, it stays cheaper for every larger $n$, because it costs less per use. So training is never uniquely cheapest when

$$
F_P \le F_W+(c_W-c_P)\,n_0 .
$$

For continuous expected uses this is the exact boundary. For whole numbers of uses it is sufficient. In the table, $n_0=10$ and the bound is $31+1\times 10=41$.

Two changes move a system toward the condition without touching the cost of training. A lower $F_P$ satisfies the inequality directly. A lower $c_T$ or $F_T$ raises $n_0$, which raises the bound. A system whose agents get better at writing and checking programs, or at finding and applying notes, moves in both directions.

## How many versions can repay training?

The condition concerns one version. A second argument concerns a whole investigation. Suppose it produces $V$ independent versions of methods, which get $U$ uses in total. Suppose training in any version costs at least $a>0$ more than the cheapest other way to keep it and saves at most $b>0$ per use. A version worth training in then needs at least $a/b$ uses. There are only $U$ uses to share, so

$$
\text{share of versions worth training in}\le \min\left(1,\frac{bU}{aV}\right).
$$

The bound falls when versions multiply faster than uses. It concerns the **number** of versions. One trained skill could still account for most uses or most of the value.

## What each premise contributes

**A program costs less per use than a trained model.** This holds when the program replaces the model call. A use has two parts: recognizing that the method applies and applying it. When one program calls another, the author decided once that the method applies. If a model must notice the occasion on each use, that cost appears on every route, and a model that is already running may apply a trained method in the same pass at almost no added cost. Then $c_W$ can fall below $c_P$ and the condition does not apply.

**All three routes meet the quality target.** For a method that can be stated exactly, this premise favors the program. A model applies a rule with some error rate. Establishing that a trained model still applies it after a later update is a cost that belongs in $c_W$ or $F_W$. For a note, the premise is hardest to meet, because [stored knowledge is not reliably activated](./knowledge-storage-does-not-imply-contextual-activation.md).

**A program exists.** Many methods need judgment on each use. No program alone meets the quality target for them, and training stays cheapest above $n_0$. A program that fixes the steps and asks a model [narrow questions with supplied alternatives](./language-models-for-bounded-judgments-form-an-emerging-category.md) extends the program route to some of these methods. Its cost per use includes those calls.

**Costs are constant and separable.** The model prices each version alone. It omits three things. One weight update can teach an ability that transfers to many later methods. A note competes with other notes for limited context, so $c_T$ can rise as a library grows. And a change to a note or program is cheap to check only when [few other units depend on it](./localized-retention-pays-where-change-is-sparse-in-a-matching.md).

## What would count against it

The condition is arithmetic. What can fail is its use as a prediction that training loses its range as models improve. Three observations would count against that prediction:

- The cost of producing a checked program stops falling, or most of it turns out to be the cost of checking the specification.
- Selective weight updates become cheap to make and to check, so that $F_W$ falls as fast as $F_P$.
- Most frequently used methods turn out to need judgment that no program with narrow model calls can supply.

The comparison also says nothing about [where the next research investment pays](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#scope). Training could be the least expensive route for few versions and still deserve most of the effort.

---

Relevant Notes:

- [Learning in several forms may retain an advantage as compute grows](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md) — extends: adds the program route to its break-even between training and written rules, and states when the training range closes
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: derives the per-use saving that training offers over a note; this note asks when a program offers a larger one
- [Rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — grounds: the costs that a retained, checked program avoids on recurring tasks
- [Representational form](./definitions/representational-form.md) — defined-in: the three forms the routes correspond to
