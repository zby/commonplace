# Spot-check protocol (draft)

**Status:** second draft, 2026-12-08; not yet run. The first draft searched artifacts for phrases such as `same mechanism`. That finds unsupported syntheses, which are a neighbor error, not the mistake this workshop watches. Nothing here is a gate, a scheduler or a library instruction.

## Why

The [watch](./README.md) waits for cases to be noticed, and none has been since it began. A spot check is the operator-triggered way to look between episodes. It answers two questions:

1. Can a fresh worker apply the [checklist](./watch-checklist.md) and reach a defensible label?
2. Does work already done in this repository contain replaced or conflated answers that nobody noticed?

The mistake is a relation between a request and its response. So the unit to sample is a **pair**: a request whose wording is preserved, and the response it produced. An artifact without its request cannot be checked.

## Part 1: calibrate on the examples

Run this first, and again whenever the checklist changes.

1. **Pick.** Take four to six responses from [examples/](./examples/README.md): at least one recorded as conflated, one as separated, one weak or mixed case, and one baseline.
2. **Hand off.** One fresh read-only worker per response. Give it the prompt from the example file, the response file and the checklist. Do not give it the recorded label, the example file’s wording of the asked and adjacent questions, the model name or the condition. Ask for, in order: the asked question; the adjacent question, or “none”; a quotation of any material specific to the adjacent question; the shape; the passage that decides it.
3. **Compare.** Agreement with the recorded label is a data point. For each disagreement, decide whether the checklist is unclear, the worker misread, or the recorded label is wrong, and say which. Correct a wrong label in the example file.

A worker that calls a baseline response conflated, or that cannot state a distinct adjacent question for a conflated one, shows the checklist is not yet usable as a criterion.

## Part 2: sample pairs from real work

1. **Find pairs.** Sources in this repository where the request survives beside the response:
   - a workshop's commissioning text and the first artifact written for it;
   - a worker brief and the worker's returned answer, in the run records under `kb/workflow-state/data/current/sub-worker/`;
   - a review, revise or ingest request and its report, under the same tree;
   - an operator message quoted in a commit body or a log entry, and the change it produced.
2. **Record the context.** For each pair, note what the author could see that might suggest a different question: `AGENTS.md` priorities, the workshop's stated goal, earlier turns. This is evidence for why an adjacent question is plausible, not proof the author inferred it.
3. **Choose three to five pairs.** Include at least one that does not look suspicious. Write down what was picked and why before any worker sees it.
4. **Hand off.** One fresh read-only worker per pair, with the request, the recorded context, the response and the checklist. Ask for the same five items as in Part 1. Do not pass the examples, O001, the findings or any expectation.
5. **Judge.** The parent classifies each pair independently, then reads the worker's report. Record agreement and the reason for any disagreement.
6. **Record.** One entry per pair in the [observation log](./observations.md), numbered Q00N, including pairs answered as asked. Spot-check entries do not count toward the review point, because they were sampled, not noticed in ordinary work. Repairs outside this workshop need operator authorization.

## What the first run should tell us

- Whether workers reproduce the example labels. If they do not, fix the checklist before sampling real work.
- Whether pairs with a preserved request are easy to find. If most requests are lost, the watch depends on noticing cases while the conversation is still open.
- Whether any real pair is replaced or conflated, and what made its adjacent question plausible.

## Open choices

- Whether the worker should see the standing context. Seeing it helps the worker identify an adjacent question. It may also lead the worker to accept the priority as part of the request, the same way the original author did.
- How to choose the unsuspicious pairs without picking only easy ones.
- Cost: four to six workers for Part 1 and three to five for Part 2 per run.
