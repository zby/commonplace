---
description: "How a per-job cutoff can exclude every retry from review, and why a repeated request gives a maintainer a lead even before its cause is known."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [observability, improvement-loop, goal-prioritization, self-improving-systems, learning-theory, continual-learning, architecture]
---

# Local repairs can hide a case for changing a shared rule

When a maintainer chooses what to investigate by the cost of recovery **per job**, cheaper local repairs can take a shared rule out of review. Suppose the maintainer investigates every job that spends at least three extra tool calls on recovery and skips the rest. If each job’s total falls from three extra calls to one, none qualifies, even if hundreds of jobs still repeat the same work.

## Which retries could one edit prevent?

Imagine six agents checking links, one manual per job. Each agent tries to open a file at an obsolete path, gets the new path in the error message and finishes the check with one retry. For each request, the tool records the path and the exact line in the manual or instruction that supplied it.

Suppose the maintainer groups retries by the **path that failed** and investigates any path that cost at least three retries across the six jobs. The maintainer can count matching requests before reading the lines that prompted them.

- **One shared rule.** All six requests fail on the same path. The six retries prompt the maintainer to check where the agents got it. All six records point to the same instruction for locating the list of approved links. Correcting that path could spare all six retries next time.
- **Six unrelated errors.** Each manual links to a different file that moved. No path costs more than one retry, so none prompts investigation. Editing the shared instruction would spare none of these retries.

Both cases cost six retries. The total alone cannot distinguish them. Applying the cutoff to each job first leaves nothing to group, even with the same [records available for diagnosis](./diagnostic-richness-constrains-outer-loop-learning-quality.md).

Matching paths are a reason to look, not proof of a shared cause. Six manuals could each contain the same obsolete link. Without a record of which line supplied the path, the requests alone could look just like those in the first case.

## A shared instruction in Commonplace

Agents use the [Commonplace](../reference/README.md) framework to maintain knowledge bases, including this one. In one analysis, the framework’s automatic audit skipped all 18 attempts by delegated agents because of the log format. At the time, the audit supported only logs from the Pi agent runtime. The agents used Claude Code.

A separate investigation found 20 permission refusals in the recorded tool calls. The agents recovered from each refusal on the next call. Ten refusals involved changing directories before running Git. Investigators attributed that pattern to a shared instruction to enter the source directory and revised the command rules. The records leave open whether the agents would have used the same commands anyway and whether the revision saved work.

The Git history records the audit gap and counts at `286c606fe` (`b-audit-diagnosis.md`, “Evidence from the parcha stream”) and the diagnosis and revision at `a0c12bcd3` (hidden-failures review, item B, option b).

## Scope

The comparison can wait until the jobs finish. A [review of recovered incidents](../instructions/review-recent-logs-for-hidden-failures.md) can give a maintainer counts and examples to investigate without letting one job block another. Commonplace likewise [keeps its analysis audit advisory](../reference/adr/121-audit-analysis-traces-without-gating-publication.md).

A single report could also prompt a maintainer to check the shared instruction. Grouping and tracing retries takes work, and even a correctly identified change may cost more than it saves. If the manuals are about to be retired, checking a replacement rule against every manual may cost more than the remaining retries.
