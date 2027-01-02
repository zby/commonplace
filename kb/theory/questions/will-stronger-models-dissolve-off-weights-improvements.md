---
type: types/note.md
description: "A model upgrade can make a checklist redundant. How would we tell whether passing new methods on in notes and code contributes more to research than further training?"
traits: [has-comparison]
tags: [learning-theory, continual-learning]
---

# How much will notes and programs still help as models get stronger?

## Stakes

**A stronger model may need fewer of yesterday’s instructions and make better use of tomorrow’s.** When a provider releases a better model, a research team can test which of its old notes and programs still help. But even if it retires every one, will it keep discovering methods worth writing down?

At Commonplace, an agent-operated knowledge base where we study how people and agents organize research, we suspect it will. We further suspect that, given a sufficiently capable starting model, a team that can both write down new methods and train on them would lose more discoveries by giving up new notes and programs than by giving up further training.

## What survives an upgrade?

Suppose two reviewers agree because both relied on the same faulty source. The team adds a reminder to its checklist. *Before treating agreement as independent confirmation, check where each reviewer got the claim.*

The reminder, the record of what each reviewer read and a program for comparing citations all sit outside the model’s weights. An upgrade can affect [each of these functions differently](../why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md).

**The reminder may become redundant.** Give each model fresh reviews of comparable difficulty, with and without the reminder. If the older model needs the cue and its successor catches the shared sources just as reliably either way, the team can try [retiring the reminder](../model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md). Keeping the test cases lets it check the next upgrade too.

**The record still matters.** A model that asks about sources unprompted still needs evidence of what the reviewers read. Even reproducing a record from memory [doesn’t give the answer the authority of the record](../parametric-reproduction-cannot-replace-an-authoritative-record.md).

**The program may keep helping.** Suppose it groups reviews by shared citations, saving investigators the work of comparing every pair. Give successive models the same collection of reviews, with and without the program. Count independently confirmed errors they find under the same time and computing limits, including the cost of checking and maintaining the program. If each model finds more errors with it, the same method keeps helping. Does that gain grow or shrink across upgrades?

What if that advantage disappears? A team can still [keep finding harder problems](../scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) even as each old tool loses its advantage. Suppose the new model catches identical citations unaided. Two reports with different citations might still trace back to one interview. To group those reports, the team might need to find out how a particular archive assigns identifiers to interviews.

## How should the team pass on its next discovery?

Suppose the archive assigns a fresh identifier to each translation of an interview. The team discovers how to trace them all back to the original. Which way of passing on that method would leave the next investigator best equipped to make further discoveries?

Our hunch is that as models acquire general skills, more of what remains to teach them will be specific to the investigation. A model that can already trace citations may need only a sentence about this archive. As the team explores other archives, it may keep revising the instructions after only a few uses. If it can [check each edit locally](../localized-retention-pays-where-change-is-sparse-in-a-matching.md), it could use the correction long before it finished checking a model update across many tasks. A stronger model can lower the cost of proposing a note or program without by that fact [making it cheaper to check that the edit broke nothing else](../heuristic-learning-is-generate-and-test-learning-with-a-new-generator.md#open-implication-a-better-generator-does-not-by-that-fact-make-checking-cheaper); as the body of rules grows, [whether checking stays affordable](./how-can-a-learner-afford-to-check-which-skills-still-work.md) depends on preserving local checkability rather than on storing the method in text or code alone.

For an equally reliable note, program or training update, cost depends on how often the team uses the method before revising it. Suppose a note costs least to prepare but most to apply, a [program for an exact check](../code-complements-weight-prompt-with-symbolic-operations.md) costs most to prepare but least to run, and training falls between them on both costs. A note can be cheapest for a few uses. A program wins after enough uses. Under those assumptions, [training can be cheapest only for an intermediate number of uses](../with-intermediate-setup-and-per-use-costs-training-wins-only-at.md).

If recognizing a shared source requires judgment the team cannot specify in code, training might [save a lookup](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) across thousands of investigations. A single update could teach several methods. It might even help agents detect a connection when nothing prompts them to consult a note.

The choice of how to retain a method can also change demand for that very method. Suppose a program makes tracing translations cheap in this archive. Does the team investigate more reports there without losing coverage elsewhere, or does it neglect archives it has no program for? The number of uses is then partly an outcome of the choice, not just an input to it. Two things follow: we cannot credit the program with hand searches the team would never have run, and we have to ask what the team stopped examining. Comparing the program with hand searches judges the program; whether the extra searches were worth running is a separate comparison against not running them, just as [a tool's savings over manual upkeep](../a-promise-can-create-demand-for-the-tools-that-maintain-it.md) can overstate its value.

So the number of short-lived instructions tells us little on its own. If writing them lets the team afford extra investigations, would those investigations yield a greater number of useful findings than training on a single widely applicable skill?

## Which loss would hurt more?

The [research program](../../articles/research-program.md#what-would-change-our-minds) proposes comparing three teams. Give them the same starting model, notes, code, budgets for time, computation and human help, and the same pool of opportunities. All keep observations and scores, including records of what reviewers read. A record can identify the interviews two reports cite. Instructions for tracing translations back to those interviews count as a method. The teams differ only in how they can pass on new methods.

A fourth team can keep observations and scores but cannot pass on new methods by either route. For the main comparison below, let all four teams choose what to investigate from that shared pool, so valuable reallocations count in a strategy's favor. Count useful conclusions that withstand independent scrutiny and help later work, and have independent assessors report important unexamined problems from the shared pool beside the count. In both hypothetical results below, combining the routes wins. What changes is which route costs more to lose.

| Ways to pass on new methods | Result A | Result B |
| --- | ---: | ---: |
| Notes, programs and training | 100 | 100 |
| Notes and programs alone | 90 | 60 |
| Training alone | 60 | 90 |
| Neither route | 50 | 50 |

**Do notes and programs still help with a fixed model?** Compare the second and fourth rows. Notes and programs add 40 conclusions in A and 10 in B. Repeat with stronger starting models to see whether this gain grows, holds or disappears.

**Which route contributes more when both are available?** In A, losing notes and programs costs 40 conclusions and losing training costs 10. In B, the losses reverse. Both examples show [an advantage from combining the two](../learning-in-several-forms-may-stay-competitive-as-compute-grows.md). Only A favors notes and programs.

We predict that losing notes and programs will hurt more across successive generations of sufficiently capable models. The gap need not grow. A persistent tie would undermine the prediction. A reversal like B across generations would favor training.

Because teams that choose different work face problems of different difficulty, we would pair this main comparison with a separate diagnostic: compare the teams on a common sequence of investigations fixed before restrictions are assigned, keeping unfinished attempts in the denominator rather than dropping them. Do not replace the free-choice comparison with assigned work. Supplying every investigation removes the team's choice of what to investigate, which is part of the capability at issue — a limit similar to the one [paired replay faces for changes to noticing](../compounding-is-tested-in-later-improvement-not-by-the-accepting-metric.md#paired-replay-cannot-test-changes-to-noticing).

## Scope

Both comparisons concern what a team can do **after** an upgrade, given enough resources to try either route. Within either comparison, if the first three teams tie, either route might suffice; only the fourth team can tell us whether they could do as well without passing on new methods at all.

## Unsettled

- Which range of model capabilities would give the prediction a fair test?
- How much detail can a shared observation include before it gives away the method?
- How much of the loss from withholding notes and programs comes from losing executable programs? Keeping programs available while withholding new explanations would help separate their contributions. Because an executable program can still store most of its behavior in fitted numerical parameters rather than stated rules (as in [Weng’s ImageNet classifier](./what-does-dispensing-with-neural-networks-purchase.md#why-we-replace-wengs-question)), separating prose, stated rules and fitted weights tracks [representational form](../definitions/representational-form.md), not file extension.
- Can agents [develop concepts in writing](./can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md) and [discover better ways to group reports](../the-bitter-lesson-may-favor-automating-knowledge-organization.md) without a person supplying the decisive idea? [Who directs the investigation](./what-gaps-remain-in-our-learning-loop.md) is a separate question.

---

Relevant Notes:

- [How do we value notes?](./how-do-we-value-notes.md) — contrasts: weighs the value of keeping an individual note against the cost of maintaining it
- [Discriminating examples may outlast principles across upgrades](../discriminating-examples-may-outlast-principles-across-upgrades.md) — extends: asks when a hard-to-find example still helps a later model apply a familiar principle
- [A linked note's durable payload is what its consumption path cannot reliably supply](../linked-note-durable-payload-is-what-consumption-path-cannot-supply.md) — extends: tests whether an agent can reconstruct what a note supplies within budget
- [Which distinctions can a learner drop?](./which-distinctions-can-a-learner-drop.md) — contrasts: asks when training can change one behavior without disrupting others
- [What does dispensing with neural networks purchase?](./what-does-dispensing-with-neural-networks-purchase.md) — contrasts: asks the mirror question, what a builder gains or loses by replacing networks with programs
- [How can a learner afford to check which skills still work?](./how-can-a-learner-afford-to-check-which-skills-still-work.md) — extends: asks whether constructing programs keeps checking costs lower than fitting weights as capabilities accumulate
- [Ablation baselines for the declared objective](../../reference/proposals/ablation-baselines-for-the-declared-objective.md) — see-also: proposes testing whether a stronger model can do the same work without the existing knowledge base
