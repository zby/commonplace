---
description: "Proposal: deliver small review briefs directly and capture the final reply in the Workjig adapter, keeping run and launch IDs for audit without asking the model to copy them."
type: reference/types/design-proposal.md
tags: [architecture, commonplace-architecture]
---

# Sub-worker checks without copying run or launch IDs

For a check with one short brief and one answer, the caller already knows which attempt should receive the brief and where its answer belongs. Today the model has to reproduce those addresses to do the work. A wrong address can prevent a review before the reviewer sees the question.

Consider passing the brief directly to the harness and collecting its final reply. The Workjig adapter would read and write the launch files on the model’s behalf. This would remove the need to copy either identifier without merging the records or changing who may inspect the checkout. The proposed first step is a reversible trial on one harness, not a change to all Workjig jobs.

## Current state (as of 2027-01-01)

[Commonplace’s one-shot check](../commands.md#commonplace-sub-worker) creates a run directory. Within it, Workjig records a logical call and gives each process launch its own directory. The run groups the work; the launch identifies the attempt that produced particular logs and outputs. A failed attempt must remain distinguishable from a later successful one.

In one Antigravity check, the model opened the task prompt. It then supplied the wrong path to the file reader. The launch record and tool arguments show the splice:

```text
run ID            45c3f02a41b94c49a6cc515882f9575a
launch ID         9e0c43407e164591a6293861cb5c85ff
ID in brief read  9e0c43407e164591a6cc515882f9575a
```

The reader reported a missing file. The sandbox denied a subsequent directory listing. The process exited successfully but left no `answer.md`, so Workjig recorded an incomplete launch. Other checks succeeded under the same permissions. This episode shows how an incorrect tool argument can prevent delivery. It does not establish how often that happens or that path length caused it. Allowing directory listings would address the attempted recovery, not the failed read.

## Keep the files, change who addresses them

Commonplace would select direct delivery only for a public-safe, read-only check on a harness with a verified final-reply channel. Workjig would still reserve the launch and retain its inputs. The adapter would handle two independent operations:

1. **Deliver the question.** Supply the instructions and delimited brief as the initial request, not a pointer to `prompt.txt` or `inputs/brief.md`. The reviewer still uses repository paths to inspect the named material. Keep the checkout as its working directory. Bound the brief by the harness’s actual input limits and avoid shell interpolation. An oversized brief takes the existing file route before launch, never a truncated request.
2. **Collect the answer.** Ask for exactly one terminal reply identifying either an answer or a blocker. The adapter binds the harness’s final reply to the reserved attempt and materializes the corresponding answer or problem file. It must not infer an answer from progress messages, tool output, arbitrary stdout or a zero exit code. Missing, ambiguous or malformed replies do not count as delivery. Preserve the raw evidence and report the failure without silently starting another attempt.

Inlining only the brief would prevent the observed misread but still leave the model copying the output path. Capturing only the reply would leave the failed read untouched. A complete trial needs both directions, including the blocker path.

The existing [verification rules](../../instructions/verify/SKILL.md) still govern the caller. Preserve the brief and request identity, model evidence, launch accounting, checkout-change reporting and any answer accompanying a checkout change. A different delivery protocol must not reuse an old result as evidence that the new route worked. No extra command permissions, checkout writes or delegation follow from changing delivery. The caller still judges the answer’s substance.

## Alternatives

- **Keep the present protocol.** It already works for multiple files and does not depend on a harness-specific reply format. Prefer it if addressing failures are rare enough that maintaining another adapter path costs more than the failed checks.
- **Shorten paths.** [Worktree-relative worker paths](./worktree-relative-worker-paths.md) remove a repeated prefix in analysis jobs. Here the run and launch directories are both below the checkout root. Relative paths or a short launch number still leave the model copying a run ID.
- **Give each launch stable file names.** A launcher could expose the checkout at `/workspace` and only that attempt’s files at `/task`, for example. The model could use `/task/inputs/brief.md` and `/task/outputs/answer.md` even for multi-file work. This needs a private mapping per launch, not one shared alias that concurrent checks can redirect. Changing the working directory alone risks losing repository-relative lookup and project instructions. Prefer investigating this option if several file-based workflows need it or a harness cannot expose a reliable final reply.

## What would justify adoption?

Start with Antigravity if its final event can distinguish a complete reply from an interrupted one. Its event stream exposes a response field, but the failed check returned an empty response with a success status. The field’s existence is not enough. The adapter would need to demonstrate a complete answer and an explicit blocker, then reject empty, partial and conflicting replies. Two concurrent checks with distinct briefs must each retain only their own answer. A checkout change must still surface even when delivery fails.

Compare matched checks under the same model and permissions. Count lost briefs, missing or misdirected answers, unusable replies and total cost per usable review. Check that the initial request and required tool arguments contain no generated task addresses. That establishes removal of the copying step even if neither sample happens to show a splice. It does not establish a net reliability gain.

Adopt only for the tested harness and brief range if the route preserves those safeguards and the reduction in failed work justifies its maintenance cost. If the harness cannot establish reply completeness, keep file delivery. Reverting the trial would change how future calls launch, not how existing records are read. This proposal authorizes neither implementation nor paid runs.
