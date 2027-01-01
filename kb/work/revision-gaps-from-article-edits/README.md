# Workshop: revision gaps shown by the research program article edits

Posed by the operator on 2026-12-31.

**Status:** the session of 2026-12-31 ran six experiments and five coordination
rounds on the 21 later commits. On 2027-01-01 the operator extended the analysis
to the 27 commits before them. The window is now 48 commits, 2026-12-24 to
2026-12-31. No experiment was run on the earlier texts. The current state is in
[gaps.md](./gaps.md), draft 5. The workshop stays open pending the operator's
decisions listed there.

## Goal

Analyse the latest changes to
[the research program article](../../articles/research-program.md) and use
them to locate gaps in the
[automatic revision skill](../../instructions/cp-skill-automated-revision/SKILL.md)
and in the other writing, review and editing procedures.

The changes in scope are the 48 commits from `12b069fc7` (2026-12-24) to
`9bd7a5f55` (2026-12-31) on `kb/articles/research-program.md`, plus the
comparison article that was split out of it. The original scope was the last 21,
from `0eea6adfe` (2026-12-30). History before the article moved to
`kb/articles/` is background.

The working question for each change: who noticed the need (the operator, an
agent, a review gate), and could an existing procedure have found or made the
change without the operator? A change that only the operator could trigger
marks a candidate gap.

## Operator's direction

- Mine git messages, session traces and the workflow-state repository
  (`kb/workflow-state/data/`).
- Use Opus for extensive searches. Ask Astra and Neon for independent
  feedback through Workjig (`commonplace-sub-worker`).
- Use `scripts/coordinate.py` for work with persistent Astra and Neon
  sessions, for example to mine their own session logs.
- Experiments are allowed, for example to test whether a new instruction
  helps agents find the relevant changes.
- Operator's premise, to test and not to assume: articles need more attention
  to what human readers require, such as motivation that tells the reader
  where to put attention in what follows. Notes written mostly for agents
  often have similar needs.

## What closes the workshop

A list of gaps, each with its evidence and a disposition: a proposed change
to a named procedure, gate or skill; an experiment result that supports or
refutes a candidate instruction; or a recorded decision not to act. Adopted
changes land in `kb/instructions/` or `kb/reference/`. The workshop is then
deleted.

## Boundaries

- No edits to `kb/articles/research-program.md` or to shipped instructions
  from this workshop without the operator's word. Proposals stay here.
- Nobody commits except on the operator's request.
- Session traces are private. Retain only short quoted operator requests and
  paraphrase the rest. Do not copy trace files into the repository.
- Independent assessments run as separate Workjig workers, not inside the
  coordinated conversation, because participants there can read each other's
  files.

## Layout

- `gaps.md`: the gap list, now draft 5, with proposed dispositions and the
  decisions left to the operator.
- `COORDINATION.md`: the log of the coordinated exchange between persistent
  sessions. Round files: `fable-1.md` to `fable-6.md`, `astra-1.md`,
  `astra-3.md`, `astra-5.md`, and `neon-1.md` to `neon-5.md`.
- `evidence/`: mined records (change ledger, operator requests from traces,
  review and revise run records, procedure coverage map). The first three cover
  the later 21 commits. Three companions cover the earlier 27:
  `change-ledger-earlier.md`, `operator-requests-from-traces-earlier.md` and
  `review-and-revise-runs-earlier.md`. `gaps.md` lists corrections to these
  files.
- `feedback/`: independent Workjig answers from Astra and Neon, with their
  briefs.
- `proposals/`: five candidate texts by Neon, revised after experiments 1 to 3.
  None is adopted.
- `experiments/`: designs, inputs and results.
  - `01-draft-gates/`: the unsupplied-step and unmotivated-passage criteria.
    See `results.md` and `results-addendum.md`.
  - `02-after-edit-check/`: two after-edit checks against a plain reread. See
    `runs/results.md`.
  - `03-objection-and-relation/`: the objection and claim-relation criteria.
    See `runs/results.md`.
  - `04-intent-supplied/`: earlier author context and an uncapped reply. See
    `runs/results.md`.
  - `05-revise-trial/`: one `commonplace-revise --full` run on a copy of the
    article at `0eea6adfe`. See `results.md`.
  - `06-motivation-controls/`: the motivation question on eight control
    texts. See `runs/results.md`.
