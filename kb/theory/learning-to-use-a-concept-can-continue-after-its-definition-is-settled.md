---
description: "A queue can pass a permutation check on note titles while losing a review assignment. Which parts of the diagnosis can the next review reuse?"
type: types/note.md
traits: [title-as-claim]
tags: [learning-theory, continual-learning, method-guided-action]
---

# Learning to use a concept can continue after its definition is settled

Suppose a team moves urgent work to the front of a review queue. The queue still has 100 entries. One assignment has disappeared and another occurs twice.

The team's agent could already define a *permutation*. Two lists are permutations of each other if every item occurs equally often in both. What could the system still learn?

The [deployed system learns](./deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) when something it keeps from one review changes how it conducts later ones. **The definition and the model's weights can stay fixed while the work of applying the concept shrinks.**

## What the first review can leave behind

The team adds a question to its guide for reviewing priority changes. *If only the order should change, is the new queue a permutation of the old one?* This gives the reviewer a test for a request to put overdue work first. It would be a mistake to apply it to a change that also removes cancelled reviews.

But a permutation of what? If Ada and Ben both review the same note, replacing Ben's assignment with a copy of Ada's preserves the list of titles up to permutation. The team [codifies](./definitions/codification.md) the check by writing a program that compares how often each pair of note and reviewer identifiers occurs before and after reordering.

The team also keeps a deduction beside the definition. If each [sorting stage](./definitions/system-decomposition.md) returns a permutation of its input and each handoff preserves that output, the whole pipeline preserves every assignment. A reviewer replacing one stage can reuse the guarantees of the others wherever their input conditions still hold.

Keep the assumption that a note and reviewer identify an assignment beside the checker. If Ada later gets separate assignments for accuracy and style on the same note, the checker needs to distinguish them. A test case with both assignments can expose a checker that still compares only pairs. The deduction about permutations still holds.

## Scope

A passing check covers one run under the chosen identifiers. The deduction depends on the guarantees for each stage and handoff. Neither settles whether equally urgent assignments keep their order.

To test the [saving across repeated uses](./one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md), compare fresh sessions of the same model reviewing unfamiliar changes with the definition alone or with the additions. At comparable rates of missed errors and false alarms, does the work saved cover development and upkeep?

Even a saving here leaves open [whether the cost of using concepts stays bounded as definitions build on one another](./questions/can-a-fixed-model-create-and-use-concepts-stated-outside-its-weights.md).
