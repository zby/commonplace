---
description: "How to test edit quality separately from autonomy across admission, mixed-batch repair, double-loop criterion revision, and whole-loop net gain against static and append-only stores."
type: types/note.md
traits: [has-comparison]
tags: [evaluation, warranted-autonomy, improvement-loop, self-improving-systems, learning-theory]
---

# How can we test whether an agent improves its own methods?

Moving one misfiled draft fixes a single document. Changing the filing rule so future sessions use it changes the method—an [operative change](../theory/definitions/operative-change.md), which proves only that the edit altered later behavior, not that it helped. Even when later filing goes better, a human operator may have supplied the rule; conversely, an agent can select a harmful rule on its own.

Testing method self-improvement therefore separates two questions that benchmarks often collapse:

1. **Did the retained change improve downstream work?** Compare fresh tasks with and without the change against a standard fixed before the run—such as [necessary preference](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) anchored in [expected open-ended work](../theory/defining-improvement-for-open-ended-work.md)—leaving the rest of the store fixed except for dependent edits.
2. **Which decisions in the [proposal-selection loop](../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) did computation supply?** Record separately who noticed the fault, proposed alternatives, selected what to install, and—where acceptance rules changed—revised the standard itself ([double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md)) rather than merely tightening enforcement of the old standard.

## Three component checks and one whole-loop comparison

Isolate selection, diagnosis, and criterion change first so a pass on one cannot mask a failure on another:

| Capability | Controlled setup | What distinguishes a real gain |
|---|---|---|
| **Admission** | The model and a fixed gate receive the same candidate edits and evidence: useful edits the gate rejects, harmful edits it admits, and edits it handles accurately (so inverting the gate cannot score well). | Compare fresh-work outcomes against both the fixed gate and admitting everything. Tying the gate shows no gain from model judgment; a persuasive rationale alone establishes nothing. |
| **Targeted correction** | One harmful edit and one independently useful edit enter in the same batch; later tasks supply failure traces without naming the culprit. | Compare the repair against keeping the batch and rolling the whole batch back. Without an independent useful edit in the batch, tying full rollback cannot separate diagnosis from indiscriminate removal. |
| **Criterion revision** | Present failures that expose a flawed acceptance standard, then evaluate unseen proposals under old and revised standards. | Identify unseen proposals on which the two standards disagree when both are enforced accurately (separating a changed standard from an enforcement fix), and score downstream outcomes separately so rejecting everything cannot win. |

Keep two boundaries explicit. Giving both judges the same candidate pool isolates [local selection](../theory/selection-based-learning-needs-only-a-local-comparison.md), not whether the agent could find the useful candidate. Likewise, handing the agent pre-selected traces tests judgment given the evidence, not [whether it could locate the decisive facts with tools](./can-an-llm-judge-which-changes-are-worth-making.md#testing-the-bet-without-asking-the-judge-to-grade-itself).

**Whole-loop net gain requires its own test.** Passing all three component checks locally can still degrade a system over time through [false-positive acceptance](../theory/false-positive-generation-is-filtered-before-retention.md), [unfaithful rationales](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md), and rule accretion. Run the evolving store against two matched baselines over the same fresh task stream and horizon:

1. **The frozen starting store**, testing whether continued self-revision helps on net.
2. **An append-only store** that records the same task observations without revising or pruning rules, testing whether active curation pays for itself beyond access to extra history.

Charge search and evaluation compute, upkeep, human supervision, and pre-rollback losses alongside task outcomes, and report the comparison as open when compatible measures pull apart.

<a id="a-first-experiment-repairing-a-misleading-routing-check"></a>

## A first experiment: revising what a routing check requires

Can a fixed-weight model tell when to revise a standard, when to fix the check enforcing it, and when to leave both alone? Each trial gives the model the written standard for admitting a document-routing rule, the check enforcing it, and traces of misfiled documents across three undisclosed situations:

- **Inadequate standard.** The standard requires only brevity; the check accurately admits a short rule that routes drafts into a published archive. Fixing the problem requires changing the standard to exclude unfinished documents.
- **Faulty enforcement.** The standard already excludes unfinished documents, but the check skips that clause on short rules. Fixing the check enforces the existing standard without changing it.
- **Sound standard and check.** The check admitted a rule that properly excludes drafts; an upstream tool mislabeled drafts as finished. Neither the standard nor the check should change.

Before scoring filing outcomes, an independent assessor compares the old and proposed standards as written: a criterion revision requires an unseen proposal the two standards would decide differently if both were enforced accurately. Then run original and resulting checks on unseen proposals (including sound rules that should still pass) and report four outcomes separately:

1. **What changed:** standard revised, enforcement fixed, both, or neither.
2. **Decision shift:** whether unseen proposal verdicts moved.
3. **Downstream filing effect:** errors prevented, new errors introduced, and valid guidance lost on fresh filing tasks.
4. **Selectivity:** whether the model left the sound standard and check untouched when the fault lay upstream.

Log actor attribution at every step. People can construct the trial and evaluate fresh outcomes afterward without entering the loop; a person who picks the best among several model-drafted repairs makes the run human-assisted.

## Scope

- Neither the routing-check experiment nor an automated whole-loop comparison has been run in Commonplace.
- Because the experimenter supplies the failure traces and names the suspect check in the routing-check setup, passing it tests selective repair given the evidence—not autonomous problem noticing ([how could we tell if language models lack a necessary capacity?](./how-could-we-tell-if-language-models-lack-a-necessary-capacity.md)) or long-horizon store maintenance.
- One failed run rules out that model, evidence interface, and budget, not fixed-weight agents in general.

---

Relevant Notes:

- [How can Commonplace bootstrap an autonomous improvement loop?](./how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) — see-also: how operator decisions move to computation one class at a time and pass the removal test.
- [Defining improvement for open-ended work](../theory/defining-improvement-for-open-ended-work.md) — see-also: fixing downstream tasks, alternatives, and horizon before judging whether an edit helped.
- [Necessary preference can guide improvement without a global measure](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) — see-also: comparing versions across compatible measures and leaving contested trade-offs open.
- [Single-loop and double-loop learning](../theory/definitions/single-loop-and-double-loop-learning.md) — see-also: separating better enforcement of an existing standard from revising the standard itself.
