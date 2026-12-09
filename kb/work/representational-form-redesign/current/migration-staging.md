# Staging the move to decomposition class

The operator selected Option E on 2026-12-09 ([considered solutions](../considered-solutions.md)). Predictions about an artifact are drawn from its [decomposition class](./decomposition-class.md): exact, idealized or none, for an artifact under a consumer, a question and a budget.

*Representational form* is kept. It is defined by notation alone, and the class is derived from the form, the artifact's structure, the consumer, the question and the budget. An earlier version of this plan retired the term. The operator reversed that the same day.

This file replaces the single coordinated migration that [consequences.md](../consequences.md) plans for Option D. That file has not been revised for Option E.

## The size

Counted on 2026-12-09 with `rg -l -i`, outside `kb/work/`:

| Where | Files that use "representational form" | What it is |
|---|---|---|
| `kb/agentic-system-analyses/` | 515 | A "Representational form:" statement in retained analysis records |
| `kb/agent-memory-systems/` | 170 | The same labels in frozen older reviews |
| `kb/theory/` | 88 | Claims and definitions that use the term |
| `kb/sources/`, `kb/reports/`, `kb/agentic-systems/` | 170 | Ingests, reports and comparisons |
| Other collections | about 20 | Tags, reference, articles, notes, types |
| Code, schemas, instructions and tests | about 17 | Includes `src/commonplace/lib/systems_matrix.py`, the memory-profile schema, the analysis job instructions, and tests |

Because the term is kept and still names the notation, a file that uses a form label only to say what an artifact is written in stays valid. That covers the analysis records, the frozen reviews, the schema and the code.

## Stage 1: define and adopt

- Rewrite `representational-form.md` as a short definition: the notation an operative part is written in, with the three forms. State that the three are the common cases and not an exhaustive classification. Move the governing reference to its own home, because it is currently defined inside that file.
- Adopt the definition of decomposition class, with an ADR that supersedes or amends ADR 124.
- Add *decomposition class* to the `AGENTS.md` vocabulary table.

## Stage 2: move the predictions

- Find the notes that draw a conclusion from a form label, such as "it is symbolic, so it can be inspected". Restate each conclusion by the decomposition class, with its consumer, question and budget.
- Start with the definitions that depend on the term: codification, constraining and addressable theory.
- Notes that draw no prediction from the label need no change.

This stage changes content, not only wording. It is a few dozen files, mostly in `kb/theory/`.

## Optional later step: record the class in analyses

The analysis method could record a decomposition class beside the representational form. That needs a default consumer, question and budget for the method. Nothing requires it, and retained records stay as written.

## Status

Nothing in this plan has been applied. In the workshop, `considered-solutions.md`, `decomposition-class.md` and this file state Option E. `representational-form.md`, its brief, `adr-draft.md`, `consequences.md` and the README still state Option D.
