# Staging the move from representational form to decomposition class

The operator selected Option E on 2026-12-09 ([considered solutions](./considered-solutions.md)). Artifacts are categorized by their decomposition class: exact, idealized or none, for an artifact under a consumer, a question and a budget. The operator also chose the end state: *representational form* is retired as a term. That will take time, so the move is staged.

This file replaces the single coordinated migration that [consequences.md](./consequences.md) plans for Option D. That file has not been revised for Option E.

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

The earlier count of about 45 citers covered only notes that link to `representational-form.md` from theory and reference. The field is also part of the analysis method and its schema.

## Stage 1: define and adopt

- Write the definition of decomposition class, with its brief and an ADR that supersedes or amends ADR 124.
- Add the term to the `AGENTS.md` vocabulary table.
- Reduce `representational-form.md` to a short legacy note. It says the three labels (`formal-symbolic`, `natural-language`, `distributed-parametric`) name a notation, predict nothing by themselves, and point to decomposition class. It states its removal condition: no current artifact cites it.

After this stage nothing that cites the labels is broken, and no note has to change at once.

## Stage 2: move the predictions

- Rewrite the theory notes that draw a conclusion from a form label. Start with the definitions that depend on the term: codification, constraining and addressable theory.
- Decide what Field 2 of the four-field record in [axes of artifact analysis](../../theory/axes-of-artifact-analysis.md) holds, and rewrite it.
- Notes that only mention a label as a description of notation can wait for stage 3.

This stage changes content, not only wording. It is a few dozen files.

## Stage 3: retire the field

- Change the analysis method, its schema, the code and the tests to record decomposition class.
- Leave retained analysis records and frozen reviews as written. They are historical evidence, and rewriting them would change what was recorded at the time.
- Delete the legacy note when nothing current cites it.

## The open design question for stage 3

A form label needed no context. A decomposition class needs a consumer, a question and a budget. An analysis record therefore cannot swap one field for the other. Two candidates:

- The method fixes a default question, such as class-wide behavior at a modest budget, and the field stays a label.
- The field becomes a short statement that names the question.

This question is the main reason stage 3 will take time. It does not block stages 1 and 2.

## Status

Nothing in this plan has been applied. In the workshop, only `considered-solutions.md` and this file state Option E. `representational-form.md`, its brief, `adr-draft.md`, `consequences.md` and the README still state Option D.
