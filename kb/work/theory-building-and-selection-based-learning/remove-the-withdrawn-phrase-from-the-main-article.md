# Handoff: remove the withdrawn phrase from the main article

Written 2026-12-16 by an agent (Claude Fable 5.2) at the operator's direction. The decision is the operator's. The findings below are the agent's check of the article and have had no second reader.

## Purpose

The operator withdrew the phrase "reflective self-improvement by selection" on 2026-12-16. [Selection-based learning](../../theory/definitions/generate-and-test-learning.md) names a view of learning systems, not a subgroup of learners. Any update can be described as a selection, so "by selection" distinguishes no process from any other. The [workshop README](./README.md#fixed-by-the-operator) records the decision.

The [main article](https://github.com/zby/commonplace/blob/33257abac00ca0fcec2e9d7fe180d13b00492633/kb/articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) still names its process with that phrase. Change the article so that it describes the process by its mechanisms and gives it no short name.

This is a local edit, not a rewrite. The article already separates the view from the [proposal-selection loop](../../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md) and does not use "theory builder".

## What to change

1. **The naming sentences in "What closes the loop".** The second paragraph ends: "We call this process **reflective self-improvement by selection**. The name describes how the system changes. Whether a change helped must be tested on later work." Remove the name. Keep the two claims the paragraph already makes with registered terms: the system is a [self-improving system](../../theory/definitions/self-improving-system.md) for this class of updates, and it is [reflective](../../theory/definitions/reflective-system.md) because the instructions or scripts it changes govern its later work. Keep the point that whether a change helped must be tested on later work.
2. **"Fixed-weight selection" in the paragraph after the four bars.** "This is not a claim that fixed-weight selection can learn anything" treats selection as a kind of learning. Name the mechanism instead, for example a fixed-weight proposal-selection loop.

## Left to your judgment

- The wording of both replacements, and whether the paragraph in item 1 needs a new closing sentence once the name is gone.
- Other sentences in the article that fail the same test. The test: if every update can be described as a selection, does the sentence still distinguish what it means to distinguish? Sentences about the loop admitting or rejecting a proposed update pass, because they name the mechanism. Fix a failing sentence if the fix is local. Report it if the fix would change the argument.

Do not coin a replacement name for the process or for Commonplace. No replacement is fixed, and the operator's terms for the parts are the selection-based view, the proposal-selection loop and the reflective system.

## Write scope

Only `kb/articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md`.

Keep the title, the section headings, the four bars, the two arguments, the quotations and the `source_notes` list. Other files link to the section "What closes the loop" by its heading.

## Outside this handoff

The phrase was removed on 2026-12-16 from the root README, `kb/index.md`, the bootstrapping article and its brief, and `kb/theory/questions/what-gaps-remain-in-our-learning-loop.md`. The bootstrapping article no longer says what the lead article calls the process. Do not edit those files.

Two matters remain open. Do not act on them. Report anything you learn that bears on them.

- `kb/theory/definitions/selection-based-learning.md` names a step of its boundary ladder "self-improvement by selection". Whether that changes is undecided.
- Renaming the files whose names contain `selection-based-learning`.

## Constraints

- The article is a draft under the [articles contract](../../articles/COLLECTION.md). Silent edits are allowed. The draft banner stays.
- The body is for external readers with no KB context. Use direct wording. Add no footer tables, link labels or defensive caveats.
- Use `cp-skill-edit`.
- Check new wording against the [vocabulary collision ledger](../../reference/vocabulary-collision-ledger.md), in particular the records for "learning" and "theory builder".

## Verification

- `commonplace-validate kb/articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md` reports no failures.
- `rg -n -i "by selection|selection-based learner" kb/articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md` returns nothing.
- The paragraph in item 1 still tells a reader why the system counts as self-improving and why it counts as reflective.

## Commit

Stage the article by path and commit it alone. Add the trailers `Workshop: kb/work/theory-building-and-selection-based-learning` and `Model: <model id>`. Do not push.

## Stop and report

- Removing the name leaves a later passage of the article without a referent that a local edit cannot supply.
- A fix would change one of the four bars, either argument or the refutation conditions.
- The article has uncommitted changes from another session when you start.

Report what you changed, the sentences you found that fail the test, and what you left for the files listed above.
