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

## Connections Found

Weng’s classifier illustrates [two distinct questions](../theory/the-bitter-lesson-selects-production-methods-not-representational.md). How did the system acquire the rule? What is its [representational form](../theory/definitions/representational-form.md) — what does it state directly and how does the program use it? Weng credits the coding agent with the second check. The selected code explicitly restricts which scores a fitted model can adjust. The account does not say whether that restriction was already in place when the selection rounds began.

[FunSearch evolved a priority function within a greedy cap-set algorithm](./mathematical-discoveries-program-search-large-language-models.ingest.md). Weng instead left the ImageNet algorithm open within a ban on neural networks, pretrained features and gradient descent. In separate sessions starting from scratch, the coding agents 6.2 Astra and 6.3 Astra each chose Fisher vectors to summarize image patches and ridge regression to score classes. Freedom to choose a decomposition is not evidence that rival decompositions competed in selection.

## Learning Claims (our opinion)

The clearest [generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md) includes Weng, the coding sessions and the evaluator. Starting with an earlier version of 6.3 Astra’s ImageNet code, Weng ran two rounds of selection. In each round four fresh sessions revised the same starting program. Weng ranked submissions by top-1 accuracy on 16,000 development images. Round one’s winner became the starting program for round two. Inside a candidate, the program solves equations directly for the ridge coefficients. That fit does not select among program versions.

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
