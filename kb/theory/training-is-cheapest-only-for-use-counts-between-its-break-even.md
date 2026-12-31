---
description: "Compare the costs of keeping a method in a note, in weights or in code. Derives when training is never uniquely cheapest and bounds the share of versions that repay training."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning]
---

# Training is cheapest only for use counts between its break-even points with notes and programs

A team finds a better way to spot duplicate invoices. It could write a note for agents to consult, train the model to spot duplicates or write a program to flag them. Which costs least depends on how many invoices the team will check before it revises the rule.

With the illustrative costs below, the note is cheapest for 5 invoices, training for 20 and the program for 100. Training costs more to set up than the note but saves enough per invoice to break even at 10 invoices. The program costs more to set up than training but costs less per invoice. It breaks even with training at 50.

Cheaper notes raise the lower threshold. Cheaper programs lower the upper one. **When the thresholds meet or cross, no number of uses makes training uniquely cheapest.** Training itself need not get any more expensive.

## The comparison

To compare these [representational forms](./definitions/representational-form.md), price only the resources each route adds to the same base system. Let $F_j$ be the one-time cost of preparing, integrating and checking a version of the method by route $j$. Let $c_j$ be the mean cost per use, including finding the method, model calls, execution, checks and repairs. Let $n$ count uses of this version before it is revised or retired, across all users. With constant costs, the total is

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

The last row changes only the cost of producing the checked program. Now all three routes cost 51 at 10 uses. Below 10 the note wins. Above 10 the program wins.

## Where the thresholds meet

Write T for the note, W for weights and P for the program. Suppose the note costs least to prepare and the program costs least to use:

$$
F_T<F_W<F_P,\qquad c_T>c_W>c_P.
$$

Divide the extra preparation cost by the saving per use to get each break-even point. Training beats both alternatives exactly when

$$
\underbrace{\frac{F_W-F_T}{c_T-c_W}}_{\text{break-even with the note}}
< n <
\underbrace{\frac{F_P-F_W}{c_W-c_P}}_{\text{break-even with the program}}.
$$

Call the lower threshold $n_0$. The upper threshold falls to $n_0$ or below when

$$
F_P \le F_W+(c_W-c_P)\,n_0 .
$$

In the example, the program need only fall to $31+1\times 10=41$, not all the way to the training cost of 31. If $F_P\le F_W$, the program already beats training at every positive use count. For whole numbers of uses, even distinct thresholds leave no winning count if no integer lies strictly between them.

Holding other costs fixed, lowering either the setup or the per-use cost of the note raises $n_0$. Lowering either cost of the program reduces the upper threshold. Improvements to both narrow the range from both ends.

## Where the comparison changes

**Who notices when to use the method?** The invoice checker runs on every invoice. Contrast a support agent noticing that a complaint points to a product defect. A program might investigate the defect once called, yet need a model to recognize the occasion. The model already reading the complaint might make that judgment in the same pass. If this costs less than calling the program, $c_W<c_P$ and frequent use favors training rather than code.

**Which routes meet the quality target?** A retrieved note [need not change what the agent does](./knowledge-storage-does-not-imply-contextual-activation.md). A program might need to ask a model [narrow questions with supplied alternatives](./language-models-for-bounded-judgments-form-an-emerging-category.md). Count those calls. If no available program meets the target, only the comparison with the note remains.

**What does one investment buy?** One training run may teach many methods or an ability that transfers to later versions. Charging the full run to each version overstates training costs. Conversely, replacing the base model may require training again while the same notes and programs still work. Compare the same set of tasks over the same period, including the cost of [rechecking dependent parts](./localized-retention-pays-where-change-is-sparse-in-a-matching.md) after changes.

## How many versions repay training?

For independently priced versions, count how many fall inside their own winning intervals. A version used too rarely loses to the note. One used too often loses to the program. When the thresholds cross, both can beat training at the same use count.

Even without the distribution of uses, the comparison with notes alone gives an upper bound. Suppose $V$ versions get $U$ uses in total. For each version, training costs at least $a>0$ more to set up than a note and saves at most $b>0$ per use. Each version that repays training needs at least $a/b$ uses. Together they cannot consume more than $U$, so

$$
\text{share of versions that repay training}\le \min\left(1,\frac{bU}{aV}\right).
$$

This rules out training every version only when the mean $U/V$ is below $a/b$. It bounds the share of **versions**, not of uses or value. One trained skill could account for most of either.

## Conjecture: better models narrow the training range

Better models might apply shorter notes reliably and produce checked programs with less work. They might also make weight updates cheaper. I expect the first two savings to outweigh the third for most recurring procedures that admit all three routes and initially favor training at some use counts.

To test this, select such procedures before upgrading the model. Hold the tasks and quality targets fixed, reprice all three routes and count the whole numbers of uses at which training is uniquely cheapest. If that count stays the same or grows for at least half the procedures, the prediction fails for that set. One reason might be that checking the specification, not writing the code, accounts for most of the program cost.

This test does not decide [where the next research investment pays](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#scope). Training could be cheapest for few versions and still deserve most of the effort.

---

Relevant Notes:

- [Learning in several forms may retain an advantage as compute grows](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md) — extends: adds the program route to its break-even between training and written rules, and states when the training range closes
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: derives the per-use saving that training offers over a note; this note asks when a program offers a larger one
- [Rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — grounds: the costs that a retained, checked program avoids on recurring tasks
- [Representational form](./definitions/representational-form.md) — defined-in: the three forms the routes correspond to
