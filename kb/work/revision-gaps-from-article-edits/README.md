# Workshop: revision gaps shown by the research program article edits

Posed by the operator on 2026-12-31. Open, waiting for the operator's decisions.

## What this workshop is for

The operator made or requested most changes to [the research program article](../../articles/research-program.md) by hand. This workshop asks, for each change: who noticed the need, and could an existing procedure have found or made the change without the operator? A change that only the operator could trigger marks a candidate gap in the [automatic revision skill](../../instructions/cp-skill-automated-revision/SKILL.md) or in another writing, review or editing procedure.

**Studied so far:** the 48 commits from `12b069fc7` (2026-12-24) to `9bd7a5f55` (2026-12-31), including the comparison article split out of it. Later commits are unstudied and can supply new cases. List them with `git log --oneline 9bd7a5f55.. -- kb/articles/research-program.md`; there were four on 2027-01-02.

## Where things stand

The full list, with evidence, is in [gaps.md](./gaps.md), draft 6.

- The operator named the need for most traced changes: 26 of 34. No change started from an automated pass alone.
- Seven experiments ran. No criterion, check or narrower scope passed, and nothing is adopted.
- Broad questions, such as "which step is missing?", warn on nearly every text.
- Fresh readers find many valid problems, but rarely the one the operator corrected.
- Telling readers the author's intent did not help.
- Giving a reviewer one paragraph leads it to the operator's sentence, but usually for another reason. Reviewing every paragraph would return over a hundred findings per article.
- One full run of the revision skill, on a copy, met one of 12 later needs in part.
- The cheapest proposals need no detector. They are small additions to `cp-skill-edit`.
- All of this rests on one article and one operator, and some labels are disputed.

**Open decisions:** twelve, listed under [Decisions for the operator](./gaps.md#decisions-for-the-operator). Six possible [next experiments](./gaps.md#next-experiments) wait on decision 3.

## How to resume

1. Read `gaps.md` down to "Tried and failed", then its decisions.
2. Ask the operator for any decisions they want to settle first.
3. To test new commits or another article, follow [RUNBOOK.md](./RUNBOOK.md). It covers building cases, choosing a test, launching, scoring and recording results. The scripts are in `tools/`.

## Boundaries

- No edits to the article or to shipped instructions from this workshop without the operator's word. Proposals stay here.
- Nobody commits except on the operator's request.
- Session traces are private. Retain only short quoted operator requests and paraphrase the rest. Do not copy trace files into the repository.
- Independent assessments run as separate Workjig workers (`commonplace-sub-worker`), not inside a coordinated conversation, because participants there can read each other's files.

## Operator's direction

- Mine git messages, session traces and `kb/workflow-state/data/`.
- Use Opus for most checks and for extensive searches. Use Sol (`codex-sol`) for replication, because Astra was near its usage limit on 2027-01-02.
- Experiments are allowed, for example to test whether a new instruction helps agents find the relevant changes.
- A premise to test, not to assume: articles need more attention to what human readers require, such as motivation that tells them where to put attention. Notes written mostly for agents often have similar needs.

## What closes the workshop

A list of gaps, each with its evidence and a disposition: a proposed change to a named procedure, gate or skill; an experiment result that supports or refutes a candidate instruction; or a recorded decision not to act. Adopted changes land in `kb/instructions/` or `kb/reference/`. The workshop is then deleted.

## Layout

- `gaps.md`: the current conclusions. Where another file disagrees, this one holds.
- `RUNBOOK.md`, `tools/`: how to run the tests on new cases.
- `experiments/01-` to `07-`: designs, inputs, replies and results. The table in `gaps.md` links each result. Experiments 2 and 4 hold many similar case and reply files; you need them only to check a score.
- `evidence/`: mined records of who asked for what, what changed, which reviews ran and what the procedures cover. Files ending in `-earlier` cover the first 27 commits. `gaps.md` lists their known errors.
- `proposals/`: five candidate texts. None is adopted, and each starts with a pointer to its current standing.
- `feedback/`: independent answers from Astra and Neon, with their briefs.
- `COORDINATION.md`, `fable-*.md`, `astra-*.md`, `neon-*.md`: the exchange between three persistent sessions on 2026-12-31. It is closed. Keep it as a record, and do not add turns or edit `COORDINATION.md` by hand.
