---
description: "Compare the costs of keeping a method in a note, in weights or in code. Derives when training is never uniquely cheapest and bounds the share of versions that repay training."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning]
---

# With intermediate setup and per-use costs, training wins only at intermediate use counts

A team finds a better way to spot duplicate invoices even when vendors change the wording or split charges across lines. It could write a note for agents to consult, train the model to spot duplicates or write a program to flag them. Which costs least depends on how many invoices the team will check before it revises the rule.

Suppose setup costs rise from note to training to program, but costs per invoice fall in that order. With the illustrative costs below, the note is cheapest for 5 invoices, training for 20 and the program for 100. Training breaks even with the note at 10 invoices and with the program at 50.

With training costs fixed, cheaper notes raise the lower threshold. Cheaper programs lower the upper one. **When the thresholds meet or cross, no number of uses makes training uniquely cheapest.** Training itself need not get any more expensive.

## The comparison

Compare three ways to retain the rule: instructions an agent reads, weights a model uses and code a machine executes. These [representational forms](./definitions/representational-form.md) must meet the same quality target over the same set of cases. Price one independently prepared version at a time, counting only costs added to the same base system.

Let $F_j$ be the one-time cost of preparing, integrating and checking a version of the method by route $j$. Let $c_j$ be the mean cost per use, including finding the method, model calls, execution, checks and repairs. Let $n$ count uses across all users [between revisions](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#how-many-uses-before-the-next-revision) or until retirement. With constant costs, the total is

$$
C_j(n)=F_j+n c_j.
$$

If occasional mistakes are acceptable, include their expected losses in the cost per use.

| Route | Setup | Per use | 5 uses | 10 uses | 20 uses | 50 uses | 100 uses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Read a note | 1 | 5 | 26 | 51 | 101 | 251 | 501 |
| Update weights | 31 | 2 | 41 | 51 | 71 | 131 | 231 |
| Write and check a program | 81 | 1 | 86 | 91 | 101 | 131 | 181 |
| Same program, cheaper to produce | 41 | 1 | 46 | 51 | 61 | 91 | 141 |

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

Call the break-even point with the note $n_0$. At that use count, training has just recovered its extra setup cost. If the program already costs no more in total, training never pulls ahead of both alternatives. That happens when

$$
F_P \le F_W+(c_W-c_P)\,n_0 .
$$

In the example, the program’s setup cost need only fall to $31+1\times 10=41$, not all the way to the training cost of 31. Once the thresholds meet or cross, compare the note directly with the program. They break even at $(F_P-F_T)/(c_T-c_P)$ uses.

Even if the thresholds leave a gap, training needs a whole number of uses strictly inside it. If the program is cheaper to run and costs no more to set up than training, no calculation is needed: it beats training at every positive use count.

## Scope

**Recognition counts toward the cost per use.** The invoice checker runs on every invoice. In contrast, a support agent must notice when a complaint suggests a product defect. A trained model already reading the complaint might flag the defect in the same pass. If that costs less overall than recognizing when to call a program and running it, training beats the program at high volumes. There is then no upper limit from code.

**Which routes meet the quality target?** A retrieved note [need not change what the agent does](./knowledge-storage-does-not-imply-contextual-activation.md). A program might need to ask a model [narrow questions with supplied alternatives](./language-models-for-bounded-judgments-form-an-emerging-category.md). Count those calls. If no available program meets the target, only the comparison with the note remains.

**What does one investment buy?** One training run may teach many methods or an ability that transfers to later versions. Charging the full run to each version overstates training costs. Conversely, replacing the base model may require training again while the same notes and programs still work. Compare the same set of tasks over the same period, including the cost of [rechecking dependent parts](./localized-retention-pays-where-change-is-sparse-in-a-matching.md) after changes.

## How many versions repay training?

To beat both alternatives, training must at least repay its extra setup cost over a note. Suppose the smallest note break-even point across independently priced versions is 10 uses and the average version gets 4 uses. Even if all uses went to versions that repay training, at most 40% of versions could do so. Programs may rule out some of those too.

In general, divide the mean use count by the smallest $n_0$ to bound the share of versions. A ratio of 1 or more tells us nothing. The bound concerns **versions**, not uses or value. One trained skill could account for most of either.

## Conjecture: better models narrow an existing training advantage

A better model might need fewer examples in a note and fewer attempts to produce a checked program. It might also need fewer examples for training. I expect the first two savings to outweigh the third where a weight update requires broad regression testing but a program change needs only local checks.

For a fixed set of such procedures, specify a realistic maximum use count for each before upgrading. At each model’s actual prices and the same quality target, count the integers from 1 to that maximum at which training is uniquely cheapest. I predict fewer winning counts after the upgrade for more than half the procedures where training initially won at least once. This tests whether existing ranges shrink, not whether new ones appear.

This test does not decide [where the next research investment pays](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#scope). Training could be cheapest for few versions and still deserve most of the effort.

---

Relevant Notes:

- [Learning in several forms may retain an advantage as compute grows](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md) — extends: adds the program route to its break-even between training and written rules, and states when the training range closes
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: derives the per-use saving that training offers over a note; this note asks when a program offers a larger one
- [Rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — contrasts: compares keeping a checked program with regenerating it on each use
- [Representational form](./definitions/representational-form.md) — defined-in: the three forms the routes correspond to
