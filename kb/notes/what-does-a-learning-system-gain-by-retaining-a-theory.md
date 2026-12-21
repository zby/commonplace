---
description: "When a proposal-selection loop can already keep winning fixes, what does stating and criticizing an explanation add? A build-failure example, three counterfactual tests, and why software gives a sharper check than a wiki."
type: types/note.md
traits: [has-comparison]
tags: [theory-builder, self-improving-systems, improvement-loop, learning-theory, evaluation]
---

# What does a learning system gain by retaining a theory?

A deployed agent system with fixed model weights can learn through a [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md): propose changes to its rules or code, test them, and keep the ones that win. Why pay the extra cost to act as a [theory builder](../theory/definitions/theory-builder.md)—retaining an explanation of *why* a winning patch works, acting on what that explanation says, and criticizing its premises when later work fails?

Keeping an explanation beside a working fix makes three distinct bets: a diagnosis can steer the next search attempt, criticism can isolate and repair one faulty premise without discarding the rest, and carrying the tested account to a new job can save observations or reconstruction effort. Each bet can come out negative or mixed.

## A build-failure example

Suppose an agent maintains a client's build. Its test-selection rule skipped build tests for documentation edits, and a README edit broke the build because the packaging step reads the README. Two retained updates could follow:

- **Fix only:** before skipping build tests, inspect the build's configured input list and treat any listed file as code rather than treating all documentation as safe.
- **Fix plus stated theory:** keep the same rule change together with an account of why it works—"any file the build reads behaves as code; the configured input list names every file the build reads"—citing the README failure and a replay check.

Weeks later, an edit to a documentation snippet breaks the build. The build reaches the snippet through an indirect include that does not appear in the configured input list, so the patched check did not flag the edit.

A system that retained the stated theory has a specific premise to suspect: that the configured input list is exhaustive. It can trace which files the failing build opens and compare them against the list. Finding an unlisted read refutes that premise; a match leaves it unchallenged on this run. Reverting only the snippet edit and rebuilding under the same conditions checks whether the omitted file actually caused the failure. If both checks hold, revising the single premise predicts that edits to *other* indirectly included snippets also need build tests before another failure occurs.

The fix-only system is not stuck—it can still investigate the failure, discover the include path, and patch the rule again. The empirical question is what the stated theory saves, and at what upkeep cost.

## Bet one: a formulated diagnosis directs the next attempt

The first conjecture is that a stated reason for a failure yields better candidate repairs under a fixed search budget than a bare failure signal ([failure explanation changes later branch decisions](../theory/failure-explanation-changes-later-branch-decisions.md)). To test it, give the proposer the same raw evidence (diff, build log, failing output) with and without the diagnosis `"the configured input list may name only entry points"`, matching the proposal budget and charging for the cost of producing the diagnosis. Wrong diagnoses count in the bill because they steer search down dead ends.

A win in that comparison shows only that *supplying* a sound diagnosis helps. Showing that the system can *formulate* the diagnosis unaided requires a separate comparison where the system produces the diagnosis itself before proposing repairs.

## Bet two: criticism can name a separable premise

The second conjecture is that criticizing one premise in an [addressable theory](../theory/definitions/addressable-theory.md) (`"the input list is exhaustive"`) yields a better repair than rejecting the whole account (`"the dependency rule failed"`). Leave edit scope open in both arms—blaming one premise can still motivate a broad rewrite—and check that the resulting update preserves prior behavior (README edits are still caught) while generalizing to unseen included files.

Pointing to a plausible premise is not enough to prove it drove the repair. Because [revision guided by rationale needs faithfulness, not just legibility](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md), an agent may cite the explanation while relying solely on the code patch. Test causal guidance by [intervening on the explicit theory surface](../theory/retained-theory-intervention-isolates-one-explicit-surface.md): hold the patch fixed and run the next investigation with the exhaustiveness premise withheld or replaced by a contrary premise. If the investigation proceeds identically, the retained theory was readable but not operative.

## Bet three: carrying the tested account across jobs saves work

The third conjecture concerns persistence across tasks or clients. Compare a system that carries the revised account into a new client's build against a reconstructor given the same base model, the same patch, and searchable raw records of the README and snippet failures. Track two outcomes to a common performance threshold:

1. **New target observations** (how many failing builds occur in the new repository before adaptation), testing whether [revising a retained theory takes fewer samples than reconstruction](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) after a structured shift.
2. **Total cost at matched quality**, counting retrieval, checking whether the retained theory applies, and ongoing maintenance.

The two measures can diverge. Both systems might still need one failing build to learn the new client's include syntax—saving zero observations—while the retained theory cuts diagnostic compute once that failure happens; conversely, retrieval and false-match overhead on unrelated tasks can outweigh a small observation saving.

## Domain theories, program theories, and self-theories

Stating and criticizing theories can target three different objects:

- **A domain or client theory**, such as how a client's build resolves inputs.
- **A codebase's program theory**, where explicit architectural commitments—such as separating user identity from tenant membership—[sustain coherent search across multi-step software changes while feedback is delayed](../theory/program-theory-sustains-search-under-delayed-feedback.md), without assuming every aspect of programmer understanding can be reduced to advance rules ([Naur equates machine execution with formulated criteria](../theory/naur-equates-machine-execution-with-formulated-criteria.md)). A [software house](../theory/definitions/software-house.md) evolving software for external users gives these bets a faster, sharper falsifier than a standalone knowledge base: broken builds, failing test suites, and rejected releases arrive from outside the builder and supply [external assessment](../theory/a-claim-without-external-assessment-carries-three-obligations.md) directly, whereas a knowledge base needs a separate consuming project's tasks to expose bad advice. An outside failure signal still shows only that *something* broke; blaming a specific commitment requires a separate probe.
- **A method or self-theory**, where a [reflective system](../theory/definitions/reflective-system.md) states and criticizes assumptions about its own search, routing, or review procedures.

These properties vary independently. A system can select self-edits by score in a proposal-selection loop without ever stating a theory, and a theory builder can criticize domain or program theories under fixed methods without reflecting on itself.

## Scope

- The build-failure sequence is hypothetical, and none of the three comparisons has been run.
- Even an unbroken trace from stated theory through criticism to later use [does not by itself establish improved capacity](../theory/a-complete-theory-path-does-not-establish-improved-capacity.md); broad wrong premises cause equally broad negative transfer, and maintaining explanations that agents ignore pays upkeep twice.
- Under [Commonplace's declared frame](../reference/commonplace-declared-frame.md), human maintainers currently share diagnosis, criticism, and selection with agents, so Commonplace's everyday operation does not yet isolate what fixed-weight computation can diagnose or criticize unaided.

---

Relevant Notes:

- [Theory builder](../theory/definitions/theory-builder.md) — see-also: the four conditions for stating, consuming, criticizing, and iterating on theories.
- [Revising a retained theory should take fewer samples than reconstruction](../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) — see-also: the statistical conjecture and reconstruction baseline behind bet three.
- [Program theory sustains search under delayed feedback](../theory/program-theory-sustains-search-under-delayed-feedback.md) — see-also: how stated design commitments constrain multi-step software changes before outcome checks run.
- [What would count as a better improver?](./what-would-count-as-a-better-improver.md) — see-also: how to test whether a change to a team's own review machinery compounds on later repairs.
- [The declared Commonplace frame](../reference/commonplace-declared-frame.md) — evidenced-by: the system boundary and objective under which Commonplace attributes human and computational decisions.
