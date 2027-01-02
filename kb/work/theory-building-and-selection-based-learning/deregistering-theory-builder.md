# Deregistering "theory builder"

Written 2026-12-16 by an agent (Claude Fable 5.2). The decision is the operator's: "theory builder" need not be a registered term and should be used in the ordinary way. This file lists what depends on the registered term, what each dependent uses it for, and which other terms could carry that use. The operator subsequently endorsed preserving the four conditions and checks as an unregistered framework during cleanup. Other treatments remain proposals. No deregistration edits have been made in the library.

## What deregistering means

"Registered" means three things today:

1. The term has a row in the vocabulary table of `AGENTS.md`, so every agent must use it in its defined sense.
2. It has a definition note, [theory builder](../../theory/definitions/theory-builder.md), and a checks note with 35 recorded cases.
3. Other artifacts cite that definition as their authority.

Deregistering removes the first. The second and third need decisions, because some dependents use the definition's content and not only its name.

## What the term is used for

The dependents use the term for four different jobs.

| Job | Where | Could another term carry it? |
|---|---|---|
| Naming what Commonplace is | Program note, articles, root README history | Yes: the [research focus](https://github.com/zby/commonplace/blob/19b9fe634388b1ecea54c3a8248cb87652f66159/kb/reference/commonplace-declared-frame.md#research-focus) in the declared frame |
| A four-condition evidence schema for other people's systems | Analysis record schema, analysis types, two ingest instructions | Yes, by naming the conditions; see below |
| Claims in theory notes that rest on one condition | 26 sentences in 20 theory notes | Mostly; see [substitution-test.md](./substitution-test.md) |
| A topic | The `theory-builder` tag | It already works as a topic label |

## What the four conditions still distinguish

| Condition | Schema label | Relation to other terms |
|---|---|---|
| 1 | Localized content | Localized form, and the minimum grade of [addressable theory](../../theory/definitions/addressable-theory.md) |
| 2 | Consumption | A decision depends on what the stated theory says. A [proposal-selection loop](../../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md) requires that an accepted change is made operative, and the change need not be a stated theory. |
| 3 | Content-directed criticism | An objection identifies what it challenges and why. A score can reject a variant without doing this. The [parallel inquiry](../decomposition-and-search/criticism.md) considers what deserves a separate definition. |
| 4 | Iteration | The result of criticism shapes a subsequent round. The horizon tells us how long something persists, not whether the next round uses what the criticism established. |

A prompt optimizer can keep the winner and vary it again without retaining any account of what failed. Conversely, a theory can survive unchanged while a recorded test result redirects the next inquiry. See [check cases 3, 5, 11 and 33](../../theory/definitions/theory-builder-checks.md). Condition 4 does not require a separate critique file: a revision may itself carry the result forward. The question is what difference the criticism made. The 35 cases have not yet been checked against replacement wording.

## Dependents

Counts are files containing the term, taken 2026-12-16.

| Dependent | Count | What it uses the term for | Proposed treatment |
|---|---|---|---|
| `AGENTS.md` vocabulary row | 1 | Registers the term | Remove the row |
| Definition and checks notes | 2 | State the four conditions, their baselines and 35 cases | Decision 1 below |
| `agentic-analysis-records.md` | 1 | The label "theory-builder conditions 1–4", and the rows "Reflective theory builder" and "Autonomous theory builder" | Decision 2 below |
| Analysis types and method upkeep | 3 | Refer to the schema's label | Follow decision 2 |
| `assess-learning-claims-during-ingest.md`, `draft-ingest-report.md` | 2 | Judge a source's system against the four conditions | Point at wherever the conditions live after decision 1 |
| `theory-builder` tag head | 1 | Topic. 124 members: 89 sources, 34 theory notes, 1 report. | Decision 3 below. Two wording fixes are already assigned; see [wording-migration-exclusions.md](./wording-migration-exclusions.md#tag-wording). |
| Other tag heads | 7 | Mention the term or link the tag | Reword only where they cite the definition |
| Theory notes | 46 | 21 carry only the tag. 20 use the term in the body, in 26 claim-bearing sentences. | Rewrite the 26 sentences by the condition each relies on |
| Articles | 8 | Three have the term in the title. Not read for this file. | Decision 4 below |
| `kb/reference/`: epistemic stance and two proposals | 3 | Pointers to the definition or to an article | Reword after decision 1 |
| `tests/scenarios/ingest-a-source.md` | 1 | Cites a stale path, `kb/notes/definitions/theory-builder.md` | Fix the path or the scenario |
| Unification ledger row and record | 2 | The undecided question whether every theory builder uses a proposal-selection loop | Remove; the commit records the resolution |
| Collision record for "learning" | 1 | Mentions the term in its account of senses | Check after decision 1 |
| Retained analyses | 803 | Historical records. 471 contain the label "theory-builder conditions". | Leave unchanged |
| `kb/agentic-systems/` | 58 | 199 uses, mostly in the retained report archive | Leave the archive unchanged; the authored reviews were not read |

No Python file under `src/`, `scripts/` or `tests/` contains the term.

## Decisions and remaining choices

**1. Preserve the framework during deregistration (operator direction, formerly option B).** Keep the four conditions, their contrasts and the 35 checks together as an unregistered analytical framework. The analysis method and ingest instructions still need to distinguish evidence for each condition. Retitle and reframe the account so it does not prescribe a project-wide sense of “theory builder”. Check the cases before replacing references. Whether criticism merits its own registered term can be settled separately.

**2. The schema label.** Retained records are historical and are not edited, so 471 files will keep "theory-builder conditions" whatever is decided.

- *Option A, recommended.* Keep the label as the schema's own name for the four conditions and stop citing a definition for it. Rename the two qualifier rows to the properties they test.
- *Option B.* Rename the label for new records and note the old name in the schema.

**3. The tag.** The earlier delegation says to preserve the tag's name, inclusion condition and membership. Deregistering the term does not require changing them, because the tag already marks a topic. If the tag head should stop citing the definition, that is a wording change.

**4. Article titles.** Three articles use the term in their titles. Check whether each title still fits its argument in ordinary usage before deciding to keep it. `kb/articles/README.md` already says the testing and survey supplements are to be re-anchored on selection-based learning. That plan predates the change of the term to a view; the anchor would now be the proposal-selection loop.

**5. A collision ledger entry.** "Theory builder" and "theory building" have at least three outside senses; see [orientation.md](./orientation.md). An entry would record the writing decision: ordinary English, not a registered kind, and not used for Commonplace's own machinery.

## Suggested order

1. Identify the framework’s destination and settle decision 2 with the operator. Preserve a usable reference for existing consumers throughout. The parallel work on criticism need not finish first.
2. The vocabulary row, the collision entry and the unification ledger removal, in one commit.
3. The instructions, analysis types and tag wording.
4. The 26 sentences in the theory notes, using the substitution test's table.
5. The articles and the program note.

Steps 2 and 3 are a contract change with several consumers. The KB's procedure for that is `kb/instructions/change-a-contract-that-several-consumers-read.md`.

## Limits

- The eight articles and the authored reviews under `kb/agentic-systems/` were counted, not read.
- The theory-note figures come from the substitution test, which had one rater.
- An earlier bookkeeping line in this workshop said vocabulary-table and schema changes were outside it. The operator's direction of 2026-12-16 brings the vocabulary row in. Schema changes still need decision 2.
- A discarded draft that defined the theory builder as a kind of selection-based learner is kept only as a patch outside the repository. Its premise no longer holds, since the term names a view.
