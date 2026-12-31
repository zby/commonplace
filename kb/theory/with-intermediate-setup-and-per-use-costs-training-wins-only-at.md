---
description: "Compare the costs of keeping a method in a note, in weights or in code. Derives when training is never uniquely cheapest and bounds the share of versions that repay training."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, continual-learning]
---

# With intermediate setup and per-use costs, training wins only at intermediate use counts

A team finds a better way to spot duplicate invoices even when vendors change the wording or split charges across lines. It could write a note for agents to consult, train the model to spot duplicates or write a program to flag them. Which costs least depends on how many invoices the team will check before it revises the rule.

Suppose setup costs rise from note to training to program, but costs per invoice fall in that order. With the illustrative costs below, the note is cheapest for 5 invoices, training for 20 and the program for 100. Training breaks even with the note at 10 invoices and with the program at 50.

Make the note cheaper and it takes more invoices for training to pay off. Make the program cheaper and it overtakes training at fewer invoices. **When the thresholds meet or cross, no number of uses makes training uniquely cheapest.** Training itself need not get any more expensive.

## What each route costs

The note, the trained weights and the program are three [representational forms](./definitions/representational-form.md) of the same method. Compare them on the same cases at the same quality target. Count only costs each route adds to the same base system.

Start with one version of the method that the team can price independently. For each route $j$, the total cost of $n$ uses is

$$
C_j(n)=F_j+n c_j.
$$

The setup cost $F_j$ covers preparing, integrating and checking the version. The cost per use $c_j$ covers finding and applying the method, including model calls, checks and repairs. If occasional mistakes are acceptable, include their expected losses. Assume the cost per use stays constant.

Count uses across all users [between revisions](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#how-many-uses-before-the-next-revision) or until the version is retired. For the invoice rule, each invoice counts as one use. The first three rows show the original comparison. The last row replaces the third when the program becomes cheaper to produce.

| Route | Setup | Per use | 5 uses | 10 uses | 20 uses | 50 uses | 100 uses |
|---|---:|---:|---:|---:|---:|---:|---:|
| Read a note | 1 | 5 | 26 | 51 | 101 | 251 | 501 |
| Update weights | 31 | 2 | 41 | 51 | 71 | 131 | 231 |
| Write and check a program | 81 | 1 | 86 | 91 | 101 | 131 | 181 |
| Same program, cheaper to produce | 41 | 1 | 46 | 51 | 61 | 91 | 141 |

Cutting the program’s setup cost from 81 to 41 brings both break-even points to 10 invoices. All three routes then cost 51 at 10 invoices. Below 10 the note wins. Above 10 the program wins.

## Where the thresholds meet

Why is 41 enough when training costs only 31 to set up? Write T for the note, W for weights and P for the program. The example assumes that setup costs and per-use costs run in opposite orders:

$$
F_T<F_W<F_P,\qquad c_T>c_W>c_P.
$$

For each pair, divide the extra setup cost by the saving per use. Training beats both alternatives exactly when

$$
\underbrace{\frac{F_W-F_T}{c_T-c_W}}_{\text{break-even with the note}}
< n <
\underbrace{\frac{F_P-F_W}{c_W-c_P}}_{\text{break-even with the program}}.
$$

For whole numbers of uses, at least one integer must lie strictly between the thresholds for training to win.

At the lower threshold $n_0$, training has just recovered its extra setup cost over the note. By then the program has saved $(c_W-c_P)n_0$ in running costs compared with training. Those savings cover the program’s extra setup cost if

$$
F_P \le F_W+(c_W-c_P)\,n_0 .
$$

By the tenth invoice, the program has saved 10 units relative to training. That is why it can cost $31+10=41$ to set up and still tie training. If it costs no more than 31 to set up, it beats training from the first invoice.

Once the thresholds meet or cross, compare the note directly with the program. They break even at $(F_P-F_T)/(c_T-c_P)$ uses.

## How many versions repay training?

The team need not know how often it used each version to rule out training them all. Suppose it checked 400 invoices across 100 independently priced versions of the rule. If training needs at least 10 invoices to break even with a note on any version, at most 40 versions could repay training. A program might still beat training on some of those 40.

In general, dividing the mean use count by the smallest $n_0$ gives an upper bound on the share of versions that repay training. The bound is informative only when the mean falls below that threshold. It concerns **versions**, not uses or value. One trained skill could account for most of either.

## Scope

**Recognition counts toward the cost per use.** The invoice checker runs on every invoice. In contrast, a support agent must notice when a complaint suggests a product defect. A trained model already reading the complaint might flag the defect in the same pass. If that costs less overall than recognizing when to call a program and running it, training beats the program at high volumes. There is then no upper limit from code.

**Only routes that meet the quality target compete.** A retrieved note [need not change what the agent does](./knowledge-storage-does-not-imply-contextual-activation.md). A program might need to ask a model [narrow questions with supplied alternatives](./language-models-for-bounded-judgments-form-an-emerging-category.md). Count those calls. If no available program meets the target, only the comparison with the note remains.

**Setup costs may span several versions.** One training run may teach many methods or an ability that transfers to later versions. Charging the full run to each version overstates training costs. Conversely, replacing the base model may require training again while the same notes and programs still work. Compare the same set of tasks over the same period, including the cost of [rechecking dependent parts](./localized-retention-pays-where-change-is-sparse-in-a-matching.md) after changes.

## Conjecture: better models narrow an existing training advantage

So far we have made the program cheaper while holding training costs fixed. A model upgrade could change the costs of all three routes.

A better model might need fewer examples in a note, fewer attempts to produce a checked program and fewer examples for training. I expect the first two savings to outweigh the third where a weight update requires broad regression testing but a program change needs only local checks.

To test this, choose a fixed set of such procedures and a realistic maximum number of uses for each before upgrading. Measure the width of the training range by counting the whole numbers of uses up to that maximum for which training is uniquely cheapest. In the original example, 39 of the first 100 qualify: 11 through 49. Repeat after the upgrade, using each model’s actual prices and the same quality target.

I predict that more than half the procedures with a training advantage will have a narrower range after the upgrade. The test measures what happens to existing ranges, not whether new ones appear.

Nor does it decide [where the next research investment pays](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md#scope). Training could be cheapest for few versions and still deserve most of the effort.

---

Relevant Notes:

- [Learning in several forms may retain an advantage as compute grows](./learning-in-several-forms-may-stay-competitive-as-compute-grows.md) — extends: adds the program route to its break-even between training and written rules, and states when the training range closes
- [One case for continued weight updates rests on the recurring cost of using retained experience](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) — contrasts: derives the per-use saving that training offers over a note; this note asks when a program offers a larger one
- [Rediscovery costs on recurring tasks can justify gated code reuse](./rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — contrasts: compares keeping a checked program with regenerating it on each use
- [Representational form](./definitions/representational-form.md) — defined-in: the three forms the routes correspond to
