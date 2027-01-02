---
description: "Weng’s ImageNet and Go experiments show how selecting executable rules can change what a system fits from data, and why final evaluation scores alone cannot identify which design choices helped."
source: https://trinkle23897.github.io/beating-neural-nets/
captured: "2027-01-01"
capture: lxml-html
capture_scope: partial-source
genre: practitioner-report
snapshot_sha256: d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8
ingested: "2027-01-01"
occasion: "integrate Weng's formal-symbolic learning into Commonplace's broader account of learning; investigate hybrid solutions, search over decompositions, answerability, evidence limits incl selection vs deployment."
type: types/ingest-report.md
learning_claims: true
domains: [Heuristic Learning, Fisher vectors, ridge regression, Go self-play]
tags: [improvement-loop, self-improving-systems, learning-theory]
---

# Ingest: Beating Neural Nets with Code

## Classification

Jiayi Weng describes experiments he directed, including how he chose programs, what failed and how to check the scores. His first-hand account and detailed appendix carry more weight for those decisions than for his forecasts about general intelligence.

## Summary

Weng calls revising a program’s decision rules directly in response to feedback *Heuristic Learning*. His neural coding agents wrote programs that ran without them. On ImageNet, changing the code could add a fitted check for false alarms among the leading predictions. Refitting the original ridge regression alone could change the scores but could not add that check. After a full refit, the selected classifier ranked the correct class first on 66.0% of official validation images. That puts it between the neural classifiers AlexNet (56.5%) and ResNet-18 (69.8%) without telling us whether the check helped. Against the Go engine Pachi 500, the initial player won 1 of 512 games and the selected player won 384 of 512. The selected player won only 12.5% against KataGo limited to one search visit per move. These results give Weng reason to reconsider what agents can write, but do not establish his forecast that general intelligence could eventually dispense with neural networks.

## Quotes

> Patches from nine scales of a cat photo form a Fisher vector. Ridge scores 1,000 classes.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:260-260` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> A weighted sum of those numbers gives us the Persian cat score. Where do the weights come from? Give every Persian cat in the training set a 1 and everything else a 0. With ridge regression we can solve directly for the weights of all 1,000 classes at once, without gradient descent.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:263-263` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> The program uses all 512 scores together to decide whether the pattern looks more like a real Persian cat or a past false alarm. After adjusting the top 25, it picks the top five out of all 1,000 classes.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:283-283` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> My guess is that neural networks may just be a stepping stone to AGI. Once we’ve built our first AGI with neural nets, I think we can have it use Heuristic Learning to build a Heuristic AGI that doesn’t rely on neural nets at all.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:79-79` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> I expect the intelligence I get from Codex to grow exponentially and the cost of HL to fall just as fast. Eventually, I think we’ll be able to use HL to write a Heuristic AGI that dispenses with neural nets altogether.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:93-93` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> 6.2 Astra and 6.3 Astra wrote all the code for the experiments below. I used the max setting for both, so you can reproduce these experiments yourself today.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:81-81` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> The policy sees the public observation and the step count. It can keep its own history. It can’t peek inside <code>env</code>, never calls a neural network and doesn’t use a single token at runtime.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:252-252` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> Go was more interesting. When I spent 6.3 Astra’s tokens on picking moves, it won 18.75% of its games against Pachi. When I spent them on improving a Go policy, I ended up with a program that won 75% of its games against Pachi and didn’t need a single token to play.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:489-489` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> In that sense, when today’s LLMs write code, they’re compiling intelligence.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:490-490` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> I reported a model size of 62.2 MiB for the ImageNet classifier and 34.9 MiB for the Go player. Suppose I hardcode one of the classifier’s weights or the score for a particular Go shape. Did I just make the model smaller? What if I turn all the decision trees into if-else statements?
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:500-500` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> So the code is part of the model too. A CNN learns its weights, but I’ve already written some of the rules into the architecture before training even starts. We usually call this kind of heuristic an inductive bias.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:501-501` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> The inference code 6.3 wrote comes to 237 lines of Python.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:261-261` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> Weight sizes count deployed parameter files in MiB, with 1,048,576 bytes per MiB.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:853-853` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> The classifier used no neural networks (NNs) or gradient descent at any point from training through inference.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:77-77` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> With gradient descent, each update changes the weights of a neural network. With HL, the feedback can come from any form of intelligence. Each update changes the policy’s code directly.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:86-86` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> With a different architecture, <a href="https://arxiv.org/abs/1602.07360">SqueezeNet</a> got about the same accuracy as AlexNet with just 1/50 as many parameters.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:514-514` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> What if we dropped the requirement that it be a neural net at all? Suppose we wrote a program from scratch and used HL to keep testing and refactoring it until we found the shortest way to express those rules. In principle, we’d have a minimal representation of intelligence. It might be surprisingly small and run on about as much power as the human brain.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:515-515` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> With no imports or kernel ridge regression, <a href="https://github.com/Trinkle23897/beating-neural-nets/tree/main/cifar100/no-imports#results-without-reference-photos">1.62 MB</a> of code and learned rules got 72.07% top-1 test accuracy, beating <a href="https://arxiv.org/pdf/1910.10699#page=6">ResNet-20</a>’s 69.06%.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:516-516` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> With a Heuristic AGI, in principle I could look at the code that handles the problem, fix the part that’s wrong, and run a regression test. Sometimes that whole iteration might take a few seconds. It could also support continual learning without catastrophic forgetting. I’d change just the behavior I wanted to fix and use tests to check that everything else still worked as before.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:609-609` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> If I could formalize how a Heuristic AGI behaves, I could explain why it did something and check whether it followed the rules I gave it, which should make it easier to align.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:610-610` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> Come to think of it, how did I get from “I can’t imagine a coding agent writing this” to “code can’t express this”? As far as I can tell, Python hasn’t gotten any more expressive in the last six months.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:486-486` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> ImageNet suggests that as the agents writing the code get smarter, we can start to solve problems I’d thought would be really hard to tackle with heuristics.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:488-488` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> To have Astra write a new program, start a separate session for each letter. 6.3 Astra wrote the initial ImageNet classifier from scratch. Z won the first round and became the starting point for the second. U won the second round and scored 66.0% in the article.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:636-636` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> <th>Experiment</th> <th>Prompt</th> <th>Skill</th>
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:640-642` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8` — column headers of the A.1 "Prompts and skills" table

> <td>6.3 Astra · Round 2</td> <td><a href="https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/base.md">S, T</a></td> <td><a href="https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/original/explore-policy/SKILL.md">Original</a></td>
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:666-668` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8` — first three cells of the row for round-two sessions S and T

> <td>6.3 Astra · Round 2</td> <td><a href="https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/revised.md">R, U</a></td> <td><a href="https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/revised/explore-policy/SKILL.md">Revised</a></td>
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:672-674` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8` — first three cells of the row for round-two sessions R and U

> We can take this a step further and look at prompts, skills, and model weights the same way. Say I want Codex to run the tests after every code change. I can put that rule in the prompt, write it into a skill, or use RL to train it into the model’s weights. I’d expect the same behavior in all three cases.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:511-511` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> At the end of each round it plays 32 games apiece against Pachi 500, GNU Go 10 and KataGo S65M. All 6.3 gets back is one win rate per opponent. It never sees the moves from any of those 96 games. With those three numbers and the self-play records, 6.3 edits the code and decides which version to keep.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:374-374` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> The 6.3 program played 36,000 games against itself. I picked the version to keep, switched 6.3 off, and played another 512 games against Pachi. This time the program won 384. That’s 75%.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:410-410` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8`

> The 6.2 selection is iteration 127. The 6.3 selection is the version at iteration 300, first seen at 227. The held-out row labeled 300 marks the end of selection.
> --- `kb/sources/.snapshots/beating-neural-nets-with-code.md:889-889` @ `sha256:d026160e1c4c96dbb0c2704b126e5078c7fcf1aeeac2e1aab8666ef94f89d5e8` — reproduction appendix, Go artifacts

## Connections Found

Weng’s classifier illustrates [two distinct questions](../theory/the-bitter-lesson-selects-production-methods-not-representational.md). How did the system acquire the rule? What is its [representational form](../theory/definitions/representational-form.md) — what does it state directly and how does the program use it? Weng credits the coding agent with the second check. The selected code explicitly restricts which scores a fitted model can adjust. The account does not say whether that restriction was already in place when the selection rounds began.

[FunSearch evolved a priority function within a greedy cap-set algorithm](./mathematical-discoveries-program-search-large-language-models.ingest.md). Weng instead left the ImageNet algorithm open within a ban on neural networks, pretrained features and gradient descent. In separate sessions starting from scratch, the coding agents 6.2 Astra and 6.3 Astra each chose Fisher vectors to summarize image patches and ridge regression to score classes. Freedom to choose a decomposition is not evidence that rival decompositions competed in selection.

## Learning Claims (our opinion)

The clearest [generate-and-test learning loop](../theory/definitions/generate-and-test-learning.md) includes Weng, the coding sessions and the evaluator. Starting with an earlier version of 6.3 Astra’s ImageNet code, Weng ran two rounds of selection. In each round four fresh sessions revised the same starting program. Weng ranked submissions by top-1 accuracy on 16,000 development images. Round one’s winner became the starting program for round two. Inside a candidate, the program solves equations directly for the ridge coefficients. That fit does not select among program versions.

Reusing the winner changed what later sessions worked on. That is evidence of learning in the combined system, not of a change to the coding model. Did the sessions also criticize and revise a specific rule? Applying the [theory builder conditions](../theory/definitions/theory-builder.md) to the ImageNet search gives a partial answer:

- **Localized content:** Eligibility for adjustment is formal-symbolic: the program enforces an explicit top-25 cutoff. Recognition of a class such as Persian cat depends on many fitted coefficients together. Weng identifies no corresponding cat rule in them.
- **Consumption:** For each eligible class, the program uses 512 other class scores to distinguish true matches from false alarms. After adjusting the eligible scores, it picks the top five from all 1,000 classes.
- **Content-directed criticism:** Scores rank whole programs. Weng reports no specific objection from the coding sessions to the top-25 rule.
- **Iteration:** The next round inherited winning code. The account does not trace a diagnosis of the rule into a later revision.

The evidence for iterative criticism is stronger for Weng’s own inquiry. He had been unable to imagine an agent writing a Python classifier for ImageNet without a neural network. That example of a supposed limit led him to retest the task. He now questions whether his inability to imagine such a program said anything about what code could express.

Go separates fitting, code revision and search during play. Self-play fits tables and decision trees: a move that repeated searches favor in a given board pattern can receive a higher score next time. The coding agent can inspect those games, edit the player and choose versions. From external matches it gets only three win rates per round, not moves. During play the selected program still searches for a move, but that computation need not revise the player. The gain against Pachi measures improved play, not the separate effects of edits and fitted state or an improved ability to design the next player.

## Extractable Value

1. **Program revision can add a fitting task.** A fit for false alarms among leading candidates is a separate operation from fitting class scores on fixed image features. This illustrates a boundary in [the fixed-decomposition account](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). It does not show that no single fit could produce the same rankings. [quick-win]
2. **Ask two questions about the same rule.** By inspecting the cutoff and final ranking alone, a reviewer can tell that the class initially ranked 26th gets no direct adjustment. With no ties, it enters the final five if the check lowers at least 21 leaders below its unchanged score. This illustrates [decomposition-based answerability](../theory/definitions/decomposition-based-answerability.md): the two rules settle that ranking question but do not tell us how often widening the cutoff would improve accuracy. [quick-win]
3. **Test the value of opening the boundary.** Under matched budgets, compare searches restricted to fitting an existing classifier with searches allowed to redesign the scoring stages. Evaluate both on fresh data. Record the alternatives actually tried. A refit of the winner answers neither how often search finds it nor whether the extra freedom pays. [experiment]

## Limitations (our opinion)

Weng selected code on development images, refitted the winner on the full training set and scored it on official validation images. The [ImageNet appendix](https://trinkle23897.github.io/beating-neural-nets/#en-appendix-imagenet) also documents differences in the readings, search instructions and opportunities for revision given to 6.2 Astra and 6.3 Astra. Their top-1 accuracy gap [compares whole configurations](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md#improvement-inside-a-boundary-does-not-test-the-fixed-layer), not agent capability alone. On four other vision tasks a separate implementation using Fisher vectors and ridge regression lost to convolutional neural networks each time. Fresh fits tested reuse of the approach, not transfer of the selected weights.

The final Go games used fresh seeds against the same engines that supplied selection feedback: Pachi 500, GNU Go level 10 and KataGo at one visit. When 6.3 Astra chose moves directly, it played only 32 games per opponent. Weng did not match budgets for development and move search. Avoiding model calls during play does not establish lower total cost.

Weng’s other experiments also show why runtime restrictions do not describe development. Some Atari game policies drew on walkthroughs or emulator internals. Some controllers for the MuJoCo simulator used policy gradients during tuning.

The partial English capture retains tables and text but omits media, interactive data and the alternate language pane. It cannot establish the detailed round-by-round trajectories from the charts. No linked code or records were independently checked here.

## Recommended Next Action

Add the ImageNet reranker as a worked example in [Learning inside a fixed decomposition inherits its mistakes](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md), contrasting what coefficient fitting can change, what program search can change and what the final validation score leaves unresolved.
