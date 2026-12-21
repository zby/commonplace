---
description: "Why running more trials at once can leave a team waiting just as long for a discovery, and when revising a rule instead of retraining a model could change that."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [learning-theory, discovery, continual-learning, self-improving-systems, improvement-loop]
---

# Shorter learning loops can accelerate discovery

Sometimes the most useful result of an experiment is an idea for an experiment nobody had thought to run. When a discovery depends on a sequence of such ideas, the time between obtaining a result and putting it to work limits how far the investigation can get in a day.

## What another hundred trials cannot tell us

Suppose a team suspects that agents overlook exceptions because a review guide is too long. They try a shorter guide. The agents now cite the exceptions but still make the wrong decisions. One trace shows an agent applying an old rule from a worked example that conflicts with the guide.

That trace suggests a different experiment. Keep the guide fixed and vary whether the example agrees with it. If decisions follow the example, the team has a reason to investigate how agents resolve conflicting instructions. A hundred parallel trials varying only the length of the guide could estimate the effect of length more precisely. None would isolate the effect of changing the example.

The team can retain a failed trial as a reason to [change what it tries next](./failure-explanation-changes-later-branch-decisions.md). That change in later behavior is the learning at issue here. The trial need not yield a fix worth deploying. Even a perfectly accurate failure count might lack [the detail that suggested the next test](./diagnostic-richness-constrains-outer-loop-learning-quality.md).

## Where elapsed time matters

Consider two teams that would follow the same sequence of three experiments given the same results. Each experiment takes an hour. Both teams spend ten minutes after each of the first two results interpreting it, designing the next trial and checking that it tests the intended difference. One team can then start immediately. The other waits another fifty minutes each time for a test environment. The third result arrives after three hours and twenty minutes for the first team and five hours for the second. If that result settles the question, the first team makes the discovery sooner, with exactly the same number of observations.

The delays add because the teams choose each new experiment in light of the preceding result. A broader parallel search could have exposed the conflict earlier. For instance, removing each part of the guide in turn might reveal that the example matters before anyone suspects it. The timing advantage concerns follow-ups that fall outside the trials the team can afford to run in advance.

## Which changes must the next experiment wait for?

A team can investigate the conflict by editing the guide even if it eventually intends to train the model to handle conflicting instructions. Training can wait. If the question is whether the model will still handle the conflict after training and removal of the guide, the edit alone cannot answer it. The two experiments test different claims.

The timing argument favors a [fast way to try and check a change](./readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md), whatever form the change takes. An instant edit buys no time if the next trial must still wait for an overnight evaluation. Conversely, a team could combine rapid experiments on instructions with occasional weight updates to reduce the [recurring cost of applying a stable rule](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md).

Holding weights fixed simplifies a first experiment. With the same model, the team can compare the original and revised guides directly. If it changes the model too, a gain could come from either change or from their interaction. Studying [how the model and guide evolve together](./treat-continual-learning-as-representational-form-coevolution.md) adds a further question: after training, which instructions still help, and which now interfere?

## Scope

The timing argument holds the path of inquiry fixed. Whether more rounds lead to more discoveries by a deadline is a separate conjecture. A team may keep pursuing a poor explanation faster.

To test the proposed advantage, compare teams on the same problems under the same resource limits and standards of evidence. Track which results changed later trial designs and when those trials ran. Count warranted answers by the deadline, keeping unsolved problems in the comparison. More trials without more result-informed choices would not demonstrate this mechanism. More such choices without more warranted answers would show where the expected benefit failed to materialize.
