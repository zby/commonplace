---
description: "Writing decision for selection-based and proposal-selection: a retired view name and a retired mechanism name, both replaced by generate-and-test learning. Covers selection in Price's and Maynard Smith's senses and generate-and-test search."
type: types/note.md
---

# Selection-based

Do not write "selection-based learning", "selection-based view", "proposal-selection improvement loop" or "proposal-selection loop". Write [generate-and-test learning](../../theory/definitions/generate-and-test-learning.md) for learning in which candidate changes are generated, a test can reject them, and those that pass are retained and affect later work. "Loop" is ordinary shorthand for its mechanism. Write "generate and test" without "learning" for the search alone, with no claim about retention. The unqualified term asserts a test that can reject. A direct update is the degenerate case, with a no-operation test: write "direct update" or "degenerate generate-and-test learning" for it. "Selection" stays ordinary English, and sources keep their own usage.

## Senses

Retired technical senses: from 2026-11-22 to 2027-01-02, "proposal-selection improvement loop" named the mechanism, and "selection-based learning" named a view that describes any learner in terms of variation, selection and retention. That view also fits a gradient step, so it did not pick out a class of learners. Evolutionary theory: selection in Price's sense is covariance between a trait and its later amount, and natural selection in Maynard Smith's sense needs units that multiply, inherit and vary ([Fernando and co-authors](../../sources/fernando-selectionist-evolutionary-approaches-brain-function.ingest.md)). Search: the same paper uses "generate-and-test search" for four classes of search process, from a solitary searcher to competing searchers that exchange information.

## Why the earlier names were retired

The class of learners needed a name again once [Weng's experiments](../../sources/learning-beyond-gradients.ingest.md) made it a subject of its own. "Selection-based learning" had lost that role because a gradient step can be described as a selection among alternatives. "Generate and test" names what an unconditional gradient step lacks: no test governs adoption or continued use of the step. It is also the long-established name for the search, and a test can reject a candidate without establishing that it is correct.

The variation, selection and retention description is kept as a remark in the definition. It fits degenerate cases too and is not evidence of a test that can reject.

On the same day the operator admitted direct updates as a degenerate case instead of placing them outside. The distinction that the earlier names kept circling is now carried by one word: a case is degenerate when its test cannot reject.

## Relation to generate-and-test search in the literature

Commonplace's term is narrower than the search classes in Fernando and co-authors in one respect and adds a requirement in another. It requires a test that can reject a candidate, and it requires that accepted changes are retained and affect later work. Their term also differs from Commonplace's plain "generate and test", which names search with a test that can reject. Their classification sorts search processes by whether candidates compete for evaluations and exchange information, and it includes processes that Commonplace treats as degenerate, such as unconditional reward-driven weight updates in reinforcement learning. The two classifications use different criteria, so a shared name does not mean a shared class.

## When to reconsider

A library note uses one of the retired names outside a quotation or a dated record. A note cites the literature's "generate-and-test" as if it meant the Commonplace class. A note says "generate and test" where retention matters and omits "learning".

Recorded 2027-01-02 by the operator's decision.
