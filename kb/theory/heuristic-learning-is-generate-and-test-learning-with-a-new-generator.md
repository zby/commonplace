---
description: "Places Weng's Heuristic Learning among Eurisko, program synthesis, DreamCoder, LILO, FunSearch, Darwin Gödel Machine and GEPA by what generates, tests and retains a change. Its generator is new only against mutation, enumeration and human authors."
type: types/note.md
traits: [title-as-claim, has-external-sources, has-comparison]
tags: [improvement-loop, self-improving-systems, learning-theory]
brief: heuristic-learning-is-generate-and-test-learning-with-a-new-generator.brief.md
---

# Heuristic Learning is generate-and-test learning with a new generator

Jiayi Weng had coding agents write programs that play Atari games, classify ImageNet images and play Go, and he calls the method Heuristic Learning. A builder who reads his two reports has to decide what to copy. Is this a new way of learning that needs its own theory and tooling, or a known mechanism with one part replaced?

Our answer is the second. In the experiments Weng reports, Heuristic Learning is a restricted case of [generate-and-test learning](./definitions/generate-and-test-learning.md): candidate changes are generated, a test can reject them, and accepted changes are retained and affect later work. A coding agent running a language model generates each change. A benchmark score or a win rate tests it. A program is retained, and the next round starts from it.

How new is that? The mechanism has run for decades with other generators: mutation, enumeration and human authors. Against those, the generator is the new part. Several recent systems already use a language model as generator. Against them, Weng's method differs in what is open to edit and in the tasks it attempts.

For a builder this means two things. The requirements of the mechanism carry over: a test must be able to reject a change, and a retained change must affect later work. And a better generator changes the cost of proposing changes, which leaves the cost of checking them open.

## How the ImageNet search fits the definition

Weng defines Heuristic Learning by who edits and what is edited: "Its updates do not use backpropagation. The coding agent directly edits policies, state detectors, tests, configuration, or memory." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) That tells us the generator. It names no test that can reject a change and no rule for what is kept. The experiments supply both.

A claim of generate-and-test learning has to name a system, a class of changes and a horizon. We take them from the ImageNet search, the run Weng documents most fully:

- **System.** Weng, the coding sessions and the score together. Weng started the sessions and ranked their programs.
- **Class of changes.** Edits to the program. Weng labels each coding session with a letter, and "Z won the first round and became the starting point for the second." ([Weng, second report](../sources/beating-neural-nets-with-code.ingest.md), verbatim) A losing program is rejected, and the winner changes what later sessions work on.
- **Horizon.** One search on one task. The reports do not show that a repair found on one task helped another.

One part of the program is not tested in this way. The ImageNet program holds numbers fitted to data, and that fit is a direct update, the degenerate case in which no test can reject the change. The score judges the program and its fitted numbers together, as the [companion question](./questions/what-does-dispensing-with-neural-networks-purchase.md) sets out.

The Go run has the same structure, and there the agent runs the test itself. After each round the player meets three opponents: "With those three numbers and the self-play records, 6.3 edits the code and decides which version to keep." ([Weng, second report](../sources/beating-neural-nets-with-code.ingest.md), verbatim) A version can therefore be refused. The version Weng finally chose is "the version at iteration 300, first seen at 227" ([Weng, second report](../sources/beating-neural-nets-with-code.ingest.md), verbatim). We read that as 73 rounds in which no later version replaced it; the report does not say so outright. The last choice was Weng's: "I picked the version to keep" ([Weng, second report](../sources/beating-neural-nets-with-code.ingest.md), verbatim).

For the Atari runs the support is partial and comes from two places. The prompt for the unattended batch names what is retained, "policy.py: the current best heuristic, simplified where possible", and gives one rule with a test that can reject: "After every new best score, simplify the code and verify that the score does not regress before keeping it." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) That rule covers simplification only. In the separate account of Breakout, "Codex tried deadbands, serve offsets, stuck offsets, brick-balance bias, and lookahead steps. Many directions did nothing." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) That those directions were dropped is our inference. So the Atari runs retain a current best program and test at least its simplifications. The report states no rule that can refuse an ordinary edit.

## The mechanism has run before

Earlier systems show which choices have already been tried for each function. For each system below we say what generates candidates, what can reject them and what is retained. Each label gives the relation to Weng's search, and we mark what the cited source does not show.

- **Enumerative program synthesis: a different generator and no retention.** "An enumerative search technique enumerates programs in the underlying search space in some order and for each program checks whether or not it satisfies the synthesis constraints." ([Gulwani, Polozov and Singh](../sources/program-synthesis-gulwani-polozov-singh-2017.ingest.md), verbatim) As described, each program is checked independently and no accepted program shapes later candidates. This is [generate and test](./generate-and-test-reaches-any-finite-configuration.md) without learning. Weng's search differs because the winner of one round is the starting point of the next.
- **Eurisko: a different generator, and a test the source does not describe.** Eurisko produced new heuristics by mutating the code of existing ones. After its authors rewrote the heuristics in a language of short slots, "the primitive syntactic mutation operators usually now produce meaningful semantic variants of what they operate on" ([Lenat and Brown](../sources/why-am-and-eurisko-appear-to-work.ingest.md), verbatim). Their paper does not describe how a mutated heuristic was tested, so it is a precedent for the generator and the retained content only.
- **DreamCoder: a different generator, test and retained unit.** Enumeration guided by a trained network searches for programs. What is retained is a library of functions that later searches call, and the test for a library addition is compression, not a task score: "Program components that best increase a Bayesian objective (intuitively, that best compress programs found during waking) are incorporated into the library" ([DreamCoder](../sources/dreamcoder-wake-sleep-full-paper.ingest.md), verbatim).
- **LILO: a language model among the generators, a different test and retained unit.** LILO keeps DreamCoder's library and adds proposals from a language model to the search. Its compression component, Stitch, decides what enters the library: "Stitch will only produce an abstraction if it is compressive" ([LILO](../sources/lilo-learning-interpretable-libraries.ingest.md), verbatim).
- **FunSearch: the same three functions, narrower edits.** FunSearch "combines a pretrained (frozen) LLM, whose goal is to provide creative solutions, with an evaluator, which guards against confabulations and incorrect ideas" ([FunSearch](../sources/mathematical-discoveries-program-search-large-language-models.ingest.md), verbatim). It evolved one function inside a program that people wrote. Weng left the whole program open.
- **Darwin Gödel Machine: a similar generator, a different test and retained content.** A foundation model (FM) reads an agent's evaluation logs and a coding agent makes the change: "the current implementation of DGM leverages a separate FM to diagnose improvement opportunities, which are then passed to the coding agent for implementation" ([Darwin Gödel Machine](../sources/darwin-godel-machine-open-ended-evolution-self-improving-agents.ingest.md), verbatim). The retained content is the code of the coding agent itself. The score weights which agent is extended next, but admission needs only viability: "Only agents that compile successfully and retain the ability to edit a given codebase are added to the DGM archive" ([Darwin Gödel Machine](../sources/darwin-godel-machine-open-ended-evolution-self-improving-agents.ingest.md), verbatim).
- **GEPA: a similar generator, different retained content.** A language model reads traces and evaluator feedback and proposes revised instructions for a pipeline of model calls, which GEPA calls a program. Then "if the score improves, then the new program is added to the candidate pool" ([GEPA](../sources/gepa-reflective-prompt-evolution.ingest.md), verbatim). The retained content is prompt text.

Taken together, the earlier systems varied every function. The generator was mutation, enumeration or a language model. The test was a task score, compression or viability. The retained content was a program, a library, an agent's own code or prompt text.

## The generator is new only against the older systems

Locating the new part tells a builder where to expect gains. Against the older systems the difference is plain. Mutation and enumeration propose changes without reading why the last candidate failed. Eurisko's mutations became useful only after people redesigned the representation to suit them. A coding agent can read a failure and aim an edit at it. In Breakout, a game in which a paddle returns a ball, Weng reports that "Codex inspected the video and the last few dozen steps of trace, then localized the issue to a lack of perturbation in the ball trajectory" ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim).

Against the recent systems, reading a failure is not new. GEPA's generator reads traces and evaluator feedback, and the Darwin Gödel Machine's reads evaluation logs. Among them Weng's method is closest to FunSearch. It differs in two ways: the whole program is open to edit, and the tasks are ones that were assumed to need a neural network.

What has changed within the recent systems is how capable the generator is, and Weng attributes his results to that. In the first report he could not imagine code that classifies ImageNet. Six months later an agent wrote it, and he asks what had changed: "As far as I can tell, Python hasn’t gotten any more expressive in the last six months." ([Weng, second report](../sources/beating-neural-nets-with-code.ingest.md), verbatim) That is his attribution, not a controlled comparison. He had not attempted the task before, and the instructions to the agents also changed between rounds.

We share the attribution as a conjecture: results in this family of systems move mainly with the competence of the generator, and not with the choice to retain code by itself. A test would vary the generator while holding the task, the evaluator, the starting program, the instructions and the budget fixed. Eurisko is a caution against the conjecture, because there a change of representation made the difference. The conjecture fits a general point, that [the form of a retained change does not tell us what discovered it](./the-bitter-lesson-selects-production-methods-not-representational.md).

## What the restriction leaves out

The restriction is in what is retained: in the reported experiments it is a program. A builder who adopts the name may also adopt that restriction, so its cost should be visible. Generate-and-test learning does not fix the retained content. GEPA retains instructions that a model interprets. AlphaGo Zero, a Go player trained by self-play, replaced its network weights only after a match: "if it won by a margin of 55% then it replaced the best player" ([AlphaZero preprint](../sources/alphazero-chess-shogi-self-play.ingest.md), verbatim). A system can retain code, instructions and weights together, and [improving one depends on what the others already handle](./treat-continual-learning-as-representational-form-coevolution.md).

Weng grants that the same rule can be kept in several places: "I can put that rule in the prompt, write it into a skill, or use RL to train it into the model’s weights." ([Weng, second report](../sources/beating-neural-nets-with-code.ingest.md), verbatim) His own runs changed text as well as code. The prompts and skills given to the coding sessions were revised between rounds, as the appendix of the [second report](../sources/beating-neural-nets-with-code.ingest.md) lists. The report does not show a test selecting that revision, so we cannot say whether it was a tested change or a direct one. Such text may still fall inside Heuristic Learning as Weng defines it, since his definition lists configuration and memory among the things an agent edits. It falls outside what the experiments tested.

## Open implication: a better generator does not by that fact make checking cheaper

The oldest precedent shows where the method may strain. Weng names it himself: "If HL has ancestors, they are expert systems and rule systems." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) In those systems the generator was a person. His diagnosis of them is about upkeep, not invention: "The problem was that humans could not afford to keep maintaining them." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) Upkeep has two costs. One is proposing a repair. The other is checking that the repair broke nothing else. A better generator may lower the first. It does not by that fact lower the second, which belongs to the test.

Weng sees the second cost. His list of ways the method can forget begins: "A new rule fixes one failure mode and breaks an old scenario." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) He calls the program together with its tests and records a Heuristic System (HS), and he calls the number of interdependent rules and tests that an update must respect its coupling complexity. He warns that "An HS that only grows and never compresses will keep increasing coupling complexity until it exceeds maintenance capacity." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim) His own verdict is: "So HL does not automatically solve Continual Learning." ([Weng, first report](../sources/learning-beyond-gradients.ingest.md), verbatim)

His remedies are to compress the system and to rerun old tests. They leave two gaps. Rerunning old tests covers only the uses someone tested, and [a new skill can put an old one to a use nobody has tested](./questions/how-can-a-learner-afford-to-check-which-skills-still-work.md). And his definition lets the agent edit tests. Where the generator can change the test, a passing score no longer shows that the old check still holds, unless something outside the agent checks the tests.

Whether a stronger generator also makes checking affordable is therefore open, and both costs can be measured. A builder can track, for each accepted repair, what proposing it cost and what checking it cost, over successive rounds, together with the regressions found later. No experiment in the two reports measures this.

## Scope

- The classification is established for the ImageNet search and the Go run as the second report describes them. For the Atari runs it is supported in part: a current best program is retained and simplifications are tested, but no stated rule refuses an ordinary edit. We did not inspect the code, the full prompts or the run records.
- "New" is relative to mutation, enumeration and human authors. LILO, FunSearch, the Darwin Gödel Machine and GEPA already use a language model as generator.
- Eurisko is a partial precedent, because the cited paper does not describe its test.
- The comparison with earlier systems is by function. Their results carry over to Weng's tasks only where they do not depend on the generator. A new generator can change which tasks the mechanism reaches.

---

Relevant Notes:

- [Generate-and-test learning](./definitions/generate-and-test-learning.md) — defined-in: the three functions, the degenerate case and the system, class of changes and horizon that a classification must name
- [Anatomy of the generate-and-test learning loop](./anatomy-of-the-generate-and-test-learning-loop.md) — mechanism: what search, evaluation and retention each require at minimum
- [Symbolic specification does not guarantee affordable inspection](./symbolic-specification-does-not-guarantee-affordable-inspection.md) — extends: why retaining code does not by itself make an edit cheap to check
