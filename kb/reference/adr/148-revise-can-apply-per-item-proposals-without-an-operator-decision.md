---
description: "commonplace-revise --apply-proposals lets plain-wording and abstractions apply every change they would propose, with no stop and no operator decision recorded; the per-item stop stays the default"
type: reference/types/adr.md
status: accepted
---

# 148 — Revise can apply per-item proposals without an operator decision

**Status:** accepted
**Date:** 2026-12-22

## Context

`plain-wording` and `abstractions` return proposals and end the run until the operator decides each one. An automatic revision therefore cannot finish when either pass finds something. `cp-skill-develop` had no way to use them, although its commission already delegates editorial choices.

Marking every proposal `approved` would let the run finish, but the record would then be false. Later runs carry operator decisions over to identical proposals, and the decision record is the evidence for changing a pass's selection rules. Approvals nobody made would corrupt both uses.

## Decision

**The caller may waive the per-item stop for one run.** With `--apply-proposals`, `commonplace-revise NOTE` and `commonplace-revise try` run a `per-item` operation once. The worker applies every change it would have proposed.

**No operator decision is recorded.** The run writes no proposals and no answers file. The edit result lists the changes, the run's report says `apply-proposals`, and the decision record shows only an automatic publication.

**The stop stays the default, and the other stops and checks are unchanged.** The worker still receives the operator's earlier decisions, and is told not to repeat a rejected or deferred change unless the text now answers the operator's reason.

**Develop applies the same passes in its own session.** Invoking it is the delegation. It records the changes in its private run as automatic, before independent review.

## Considered alternatives

**Generate an answers file with every item approved.** Rejected: it records approvals the operator did not give.

**Add an `automatic` decider to answers files.** Rejected: an answers file means an operator decision to every consumer, and each would have to learn to exclude these items. It would also need a second worker call.

**Set `decision: none` on the two passes.** Rejected: that removes the stop from every run, including those where the operator wants to choose.

**Add separate automatic copies of the passes.** Rejected: the selection rules would drift apart.

## Consequences

The waiver is consumed through the `automatic` input of the edit route, which selects the worker's task, and through the instructions that develop reads. An automatic revision can now run through both passes without waiting.

The operator sees these changes only in the pass's report and the uncommitted diff. A reverted automatic change leaves no rejection, so a later automatic run may make it again. That the worker respects earlier decisions is an instruction, not a code check.

The waiver covers `per-item` edit operations only. It does not cover review findings, plan stops, held candidates, rewrites or claim changes, and it is not evidence that either pass's selection rules are reliable.

---

Relevant Notes:

- [ADR 137 — Revise publishes without a publication stop](./137-revise-publishes-without-a-publication-stop.md) — extends: the earlier step that removed the whole-text approval and kept the per-item stop
- [ADR 134 — Stops record the operator's answers in one typed file](./134-stops-record-the-operators-answers-in-one-typed-file.md) — depends-on: why an answers file must hold only operator decisions
