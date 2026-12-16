---
type: types/write-brief.md
description: "Commission for the bootstrap supplement: explain how Commonplace bootstraps an autonomous proposal-selection loop in a reflective self-improver by moving update decisions from its operator to computation"
---

# Brief: Bootstrapping an autonomous improvement loop in Commonplace

## Intent

Explain to an external technical reader how Commonplace intends to reach the
lead article's autonomous proposal-selection loop: start human-assisted and
reflective, retain selected updates, let the system build its own software,
transfer update decisions to computation one kind at a time, and judge
progress by a removal test with stated failure conditions.

## Must keep

- Distinguish the view in `kb/theory/definitions/selection-based-learning.md`
  from the proposal-selection loop the lead article
  `continual-learning-with-fixed-model-weights-llm-selected-updates.md`
  proposes to automate.
- Early in the body, state plainly that the full machinery being built is a
  reflective self-improving system, linking the reflective-system
  and self-improving-system definitions. Give the process no short name.
  Relate the terms once: the
  proposal-selection loop is the process; the reflective self-improver runs
  it on its own method, with selection inside the boundary.
  "Autonomous" means computation, not the operator, supplies the search and
  selection decisions. Keep one term per concept afterwards.
- Name the improvement loop being automated in the title.
- Make clear that an installation can serve as a knowledge base without
  revising itself. Ordinary work can supply evidence for a later inquiry.
- Use one example to distinguish correcting a note, changing a method and
  revising the standard for accepting method changes. Better enforcement
  of the same standard does not establish criterion revision.
- The lead article's boundary: outside input (tasks, bug reports,
  objections) does not make the loop human-assisted; a person making an
  internal update decision does.
- Keep the removal test (decisions moved) separate from whether selected
  updates improve later work; point to the testing article for the latter.

## Must exclude

- "Reflective self-improver" or the name of the analytical view in the title.
- The phrase "reflective self-improvement by selection", withdrawn on
  2026-12-16. Selection-based learning is a view, so "by selection"
  distinguishes no process from any other.
- The theory-builder framing (theory builder, stating and criticizing
  theories, Popper's cycle) as the thing being built. Sibling articles and
  source notes still use it; do not reintroduce it from them.

## Reserved decisions

- Renaming the file to match the new title; the user decides when to run
  `commonplace-relocate-note`.
