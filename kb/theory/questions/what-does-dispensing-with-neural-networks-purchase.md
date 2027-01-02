---
description: "Weng forecasts a general intelligence built without neural networks. Three benefits he expects trace to judgment spent in advance, tested adoption and stated rules, not to removing networks. Size and power stay open."
type: types/note.md
traits: [has-external-sources, has-comparison]
tags: [learning-theory, artifact-analysis]
---

# What does dispensing with neural networks purchase?

## Stakes

Jiayi Weng had coding agents write programs that classify ImageNet images and play Go without calling a neural network. He then forecasts a further step: "I think we can have it use Heuristic Learning to build a Heuristic AGI that doesn’t rely on neural nets at all." ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim) Heuristic Learning is his name for having a coding agent revise a program's code in response to test results. His question is whether general intelligence needs neural networks.

A builder faces a nearer decision: work toward removing networks, or decide part by part what a system keeps in code, in text and in fitted numbers. That decision turns on the question in our title. Weng expects four benefits from a system without networks: no calls to the generating model at use time, small size and low power, improvement without gradient descent, and rules that a person can read, fix and re-check. If removing networks produces them, a team should work toward replacing its networks with programs. If other properties produce them, that replacement can cost a great deal and still miss the benefit, and a team that keeps its networks can pursue the properties directly.

**Our tentative answer is that three of the four benefits come from properties that do not require removing networks and can be absent without them.** Not all are equally cheap to get with networks today. Size and power stay open. Where Weng's target is a system without networks, the target we propose is a revisable choice of form for each distinction the system must make. A distinction is one thing the system must tell apart, such as whether an image shows a Persian cat. Its form is how the system decides it: by a rule the program states and applies, by a written instruction a model interprets, or by many fitted numbers combined.

## Why we replace Weng's question

A question helps a builder only if its terms line up with the properties that produce the benefits. "No neural network at use time" is a rule a builder can apply, but it does not line up with them, for three reasons.

**Weng's ImageNet classifier keeps most of its content in fitted numbers.** Weng reports "a model size of 62.2 MiB for the ImageNet classifier" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim). The code was written by a coding agent running the language model 6.3 Astra: "The inference code 6.3 wrote comes to 237 lines of Python." ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim) If the size figure counts the deployed parameter files, this one program is mostly fitted numbers when measured in bytes. That is our inference. Weng blurs the line between program and model from the other side: "So the code is part of the model too." ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim)

**The same program uses its parts in different ways.** [Representational form](../definitions/representational-form.md) describes how a system uses a part to decide a distinction, not the notation the part is written in. In Weng's classifier, a class score is a weighted sum of many numbers fitted by ridge regression. No single number states what makes an image a Persian cat. For that distinction the program is distributed-parametric, although it is written in Python and contains no network. The same program restricts a second check to the 25 leading classes. That cutoff is a stated rule the program applies mechanically, so it is formal-symbolic.

**A network already has an exact specification.** Code is sometimes described as exact and executable, and a network as opaque. But a network's operations, weights and wiring already form an exact [system decomposition](../definitions/system-decomposition.md), a full account of its parts and how they combine. Being executable and exact does not separate a program from a network.

Weng's boundary still tells a builder what may run at use time. But the presence or absence of a network cannot explain the benefits by itself. Something more specific must produce each one.

## Current answer: four benefits and what each depends on

For each benefit we say why a builder would want it, name the property that produces it, and check whether that property requires removing networks and whether it can be lost without them. In brief:

1. **No calls to the generating model:** produced by judgment spent in advance and kept.
2. **Small size and low power:** open. Weng's evidence does not tie it to removal, and we have no account.
3. **Improvement without gradient descent:** produced by how candidate changes are generated and tested, not by keeping the result as code.
4. **Rules a person can read, fix and re-check:** produced by stated rules whose connections are known and whose edits are affordable to check.

### 1. No calls to the generating model at use time

Every call to a large model costs money and time on each use, so this is the benefit a builder meets first. Weng's Go program "didn’t need a single token to play" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim). He generalizes: when language models write code, "they’re compiling intelligence" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim).

The program needs no call because the model's judgment was spent in advance and kept in something that handles the inputs on its own. [Semantic work can be relocated but not eliminated](../semantic-work-can-be-relocated-but-not-eliminated.md): work that is free at use time was paid for before. In Weng's examples a bounded task family made paying in advance affordable.

A small network trained on the large model's outputs for the same task family avoids those calls in the same way, although it still runs a network. So this benefit comes from paying in advance, with or without a network.

Removing the calls does not remove all work at use time. Weng's Go player makes no model call, yet it still plays out continuations during a game, as [the source analysis](../../sources/beating-neural-nets-with-code.ingest.md) records. Whether a program then costs less per use than the small network is a separate matter. Another note [assumes that it does](../with-intermediate-setup-and-per-use-costs-training-wins-only-at.md) when a program reaches the required quality. That question of cost per use belongs with the second benefit.

### 2. Small size and low power

Size and power decide where a system can run and what each use costs. Weng argues that today's networks encode their rules redundantly. His evidence is a comparison between two networks: SqueezeNet "got about the same accuracy as AlexNet with just 1/50 as many parameters" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim). The smaller size came from a better encoding, and the result was still a network. The step to programs is his speculation about the shortest program that expresses the same rules: "It might be surprisingly small and run on about as much power as the human brain." ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim)

His evidence therefore does not tie small size to removing networks, and his own 62.2 MiB classifier shows that a program without a network is not automatically small. That is as far as our answer goes. We name no property that produces low power, and our theory has notes on [cost per use](../one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) but none on size or energy. Weng's strongest case may lie here.

### 3. Improvement without gradient descent

Training by gradient descent needs a differentiable model, training data, compute and a separate training run. A builder may want updates that avoid it, to improve parts that are not differentiable or to revise a system more cheaply. Weng contrasts two kinds of update: with gradient descent an update changes network weights, while with Heuristic Learning "Each update changes the policy’s code directly." ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim)

We grant that his experiments improved programs, and we read them as [generate-and-test learning](../definitions/generate-and-test-learning.md): candidate changes are generated, a test can reject them, and accepted changes are retained and affect later work. A [companion note](../heuristic-learning-is-generate-and-test-learning-with-a-new-generator.md) argues that reading run by run and compares the method with earlier systems. His contrast joins three questions that this reading keeps apart, as does [a note on how a result is produced and what form it takes](../the-bitter-lesson-selects-production-methods-not-representational.md). What generates a candidate change? What can reject it? What form does the retained result take? Three cases show the answers varying:

- **AlphaGo Zero: gradient descent generates, a match can reject, network weights are retained.** "After each iteration of training, the performance of the new player was measured against the best player; if it won by a margin of 55% then it replaced the best player" ([AlphaZero preprint](../../sources/alphazero-chess-shogi-self-play.ingest.md), verbatim).
- **Weng's ridge fit: no gradient descent, no test, fitted numbers are retained.** The fit is computed from the data and applied directly. This is the degenerate case of generate-and-test learning, with a no-operation test. Avoiding gradient descent does not by itself supply a test.
- **Weng's program search: a language model generates, a score can reject, code is retained.** The score is accuracy on held-out images or a win rate against a Go engine. It judges a whole candidate program together with its fitted numbers, and the winner starts the next round. The generator is itself trained by gradient descent: "6.2 Astra and 6.3 Astra wrote all the code for the experiments below" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim). His route avoids gradient updates to the artifact, not to the generator that proposes its edits.

So this benefit comes from how changes are generated and tested. A rejecting test works with networks and can be missing without them. Avoiding gradient descent is a property of the generator, and neither requires that the retained result be code. In principle search can reach network weights too, because [generate and test with a good oracle reaches any finite configuration](../generate-and-test-reaches-any-finite-configuration.md). That result concerns reach, not cost.

Cost is where code may still differ. A coding agent can read a failure and propose an edit aimed at it. That advantage depends on there being a stated unit to aim at, so it belongs to the fourth benefit.

### 4. Rules a person can read, fix and re-check

This benefit decides whether a person can repair a failure where it occurs and trust that the repair broke nothing else. Weng expects that "in principle I could look at the code that handles the problem, fix the part that’s wrong, and run a regression test" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim).

Code alone does not deliver that. Three conditions together produce the benefit. Each is stated for one distinction and one question about an edit, such as whether a fix can reach a given failure or will break another case:

1. **A stated unit.** The system decides the distinction by a stated rule or a written instruction, not by fitted numbers. These two are the localized forms of [representational form](../definitions/representational-form.md). The reviewer can point at the unit and edit it.
2. **Established coupling.** A [system decomposition](../definitions/system-decomposition.md) says how that unit connects to the rest of the system, and so what an edit can affect. Evidence shows that the running system has no other paths.
3. **An affordable answer.** The reviewer can derive what the edit changes within budget. This is [decomposition-based answerability](../definitions/decomposition-based-answerability.md). It depends on the particular edit, question and budget, not on the kind of file.

The conditions can be absent without networks. A program can fail any of them, because [symbolic specification does not guarantee affordable inspection](../symbolic-specification-does-not-guarantee-affordable-inspection.md). Weng names the same limit in his earlier report. He defines coupling complexity as "how many interdependent states, rules, tests, feedback signals, and historical constraints an update has to account for at the same time" ([Weng](../../sources/learning-beyond-gradients.ingest.md), verbatim). He warns: "An 80-line policy where every line affects every other line, with no logs or replays, may be a time bomb." ([Weng](../../sources/learning-beyond-gradients.ingest.md), verbatim) A program that grows by accumulated patches can lose the benefit while remaining code.

They can also hold for one part of a program and fail for another. His classifier shows both. Its second stage adjusts only the 25 leading classes, and the program then picks five. So when the correct class starts 31st or lower, an investigator can [exclude every repair confined to that stage before a trial](../an-executable-rule-can-exclude-a-repair-before-a-trial.md). For a single class, a reviewer can locate the coefficients, but locating them does not identify a rule for the visual feature the reviewer wants to repair.

A system that keeps networks can meet the conditions on the same split basis. It meets all three for the distinctions it keeps in stated rules. If a network replaced the ridge scores, the cutoff would remain a rule a person can read and edit, as it is beside the ridge scores today. A distinction kept in fitted numbers fails the first condition by definition. It could still gain fixing and re-checking without reading, through [edits that are scoped, attributable and regression-checked](../readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md). We know no such mechanism in practice. Until one exists, authored code tends to be easier to inspect than a trained network, which [How do LLMs differ from interpreters and compilers?](./how-do-llms-differ-from-interpreters-and-compilers.md) treats as a tendency of how each is produced.

## The target we propose

The answer changes what a builder optimizes. If the benefits separate from the absence of networks, the unit of decision is the single distinction, not the whole system. For each distinction, ask:

- Does the system need a stated rule for this distinction?
- Must an edit to it be checked without re-testing everything?
- How often will it be used before it is revised, and what can generate and test its revisions?
- What storage and energy budget must it meet?

The choices interact. In [representational-form coevolution](../treat-continual-learning-as-representational-form-coevolution.md), improving what is kept in one form depends on what the other forms already handle. They are also revisable: a rule enforced in code may later be better handed back to a model's judgment, and the reverse, as [codification and relaxing](../codification-and-relaxing-navigate-the-bitter-lesson-boundary.md) describes.

A ban on networks rules out one form for every distinction in advance. A fixed boundary is not thereby a mistake, but [learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), so the ban needs its own support.

## Scope

Three limits bound the answer. The first is the most likely to change the advice.

- **Separable is not equally available.** We show that three benefits do not logically require removing networks. We do not show that a builder can get them at comparable cost with networks today. Code may be the one kind of artifact that currently delivers cheap use, edits aimed at a failure and readable control flow together, for the tasks it can solve.
- **We do not assess the forecast.** Weng hedges it as a guess and gives no date.
- **We concede that code can express any behavior a network can.** A network's exact specification is already a program. Our question is what removing networks buys, not whether code is expressive enough.

## Unsettled

Each question below names evidence that would change the answer or the advice.

- **Does the share of fitted numbers grow with perceptual difficulty?** In Breakout, a game in which a paddle returns a ball, Weng's controller was repaired with a stated rule: "periodically add an offset to the predicted landing point" ([Weng](../../sources/learning-beyond-gradients.ingest.md), verbatim). His CIFAR-100 result used 1.62 MB "of code and learned rules" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim). That total does not separate the two. His ImageNet classifier has a reported model size of 62.2 MiB, most of it apparently fitted numbers. Three artifacts without comparable byte breakdowns do not establish a trend. If the share keeps rising, removing networks removes the name and keeps the distributed-parametric form.
- **What would count against our answer?** For one task family, fix a quality threshold and a workload. Put a program component and a small network component behind the same stated rules, selected by the same adoption test, with comparable effort spent on encoding each. Measure cost per use and the cost of checking the same edit. A gap that persists would count against our answer for that task and leave the broader claims open. Measuring deployed bytes and energy on named hardware in the same comparison would begin to settle the second benefit, which our answer leaves open.
- **Does shortening a program make it harder to re-check?** Weng speculates about finding "the shortest way to express those rules" ([Weng](../../sources/beating-neural-nets-with-code.ingest.md), verbatim). A shorter program may share more of its parts among more uses, so an edit must respect more interactions. A related case is that [removing redundant work can make the same change harder to check](../removing-redundant-work-can-make-the-same-change-harder-to-check.md), though that note concerns deleted duplicate work, not program length. If shortening has this effect, the second benefit works against the fourth. One test shortens a program while preserving behavior and compares the cost of checking the same edit before and after.
- **Can edits to network weights be aimed at a failure?** Code's remaining practical advantage on the third and fourth benefits turns on this. A method that proposes scoped, attributable, regression-checked weight edits from a diagnosed failure would move fixing and re-checking across the network boundary.

---

Relevant Notes:

- [Will stronger models dissolve off-weights improvements?](./will-stronger-models-dissolve-off-weights-improvements.md) — contrasts: asks the mirror question, whether notes and programs still pay as networks improve
- [When do we need decomposability?](./when-do-we-need-decomposability.md) — extends: asks when stated parts and interfaces beat dense learned approximation
