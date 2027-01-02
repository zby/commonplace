---
description: "How to separate weighing supplied facts from budgeted tool inquiry under partial logs when an LLM judges open-ended changes, plus a three-arm diagnostic test."
type: types/note.md
traits: [has-comparison]
tags: [evaluation, robust-comparison, improvement-loop, self-improving-systems, learning-theory]
---

# Can an LLM judge which changes are worth making?

In open-ended maintenance—a codebase, a knowledge base, or an operational policy—no single formula scores every proposed change. Maintainers still make sound choices because [generate-and-test learning needs only a local comparison](../theory/generate-and-test-learning-needs-only-a-local-comparison.md) among reached alternatives against [consequences for the expected work](../theory/defining-improvement-for-open-ended-work.md).

As [on-balance judgment with an LLM](../theory/on-balance-judgment-with-an-llm.md) outlines, the empirical bet is that an LLM given a stated purpose, real alternatives, and access to decisive records can beat a project's simpler admission check once inquiry cost, maintainer escalations, and pre-rollback mistakes are counted. Evaluating that bet requires separating **weighing facts already in view** from **finding missing facts with tools under incomplete records**.

## Inside one decision

Suppose an automated agent opens a pull request upgrading a parser dependency from `2.4` to `3.0`. The changelog notes a fix for malformed-timestamp crashes and drops Python 3.9; CI runs on Python 3.12 and passes. Those two artifacts leave the decisive facts unknown: does this project ever pass inputs through the broken timestamp path, and is Python 3.9 still a live commitment?

Using [necessary preference](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) as one comparison rule (alongside other candidate rules in [on-balance judgment](../theory/on-balance-judgment-with-an-llm.md#which-comparison-fits-the-case)), four factual states on the same pull request call for four different verdicts:

- **Live bug, retired runtime (*improvement*).** Error logs show recurring timestamp crashes, replaying a captured input succeeds on `3.0`, and packaging metadata dropped Python 3.9 six months ago. Every compatible weighting favors merging.
- **Unreached bug, active commitment (*loss*).** Logs and schemas show timestamps never enter that path, while support policy promises Python 3.9 through year-end. Breaking a live commitment for zero local gain loses under every compatible weighting.
- **Live bug and active commitment (*open for trade-off*).** Production hits the crash *and* active users deploy on Python 3.9. Before forcing a loss on either group, look for a third remedy that avoids the conflict (such as narrow input sanitization on `2.4`); if none fits, escalate the priority choice rather than merging silently.
- **Partial telemetry (*open for missing evidence*).** Telemetry covers only hosted runs (showing zero Python 3.9 traffic) and excludes self-hosted installs. **Zero observed runs in incomplete logs is not proof of zero affected users.** Because a plausible missing fact would reverse a merge, the comparison stays open—or licenses at most a non-breaking canary or deprecation check ([reversibility can limit future loss](../theory/reversibility-can-favor-a-change-by-limiting-future-loss.md)), not shipping a breaking drop to default.

## Packet curation versus budgeted tool inquiry

"An LLM judges the change" can mean two very different divisions of labor:

| Setup | What the model receives | What the model must supply | What stays outside the model |
|---|---|---|---|
| **Evidence packet** | Diff, stated commitments, pre-pulled logs or replay runs, and known coverage gaps | Weighing supplied facts against the purpose and returning a verdict or escalation | Choosing which records to pull, which checks to run, and which commitments matter |
| **Tool-using investigator** | Proposal, purpose, and read/query/replay/ask tools under a budget | Identifying which unknown could flip the verdict, running checks, reading coverage limits, and stopping when inquiry stops paying | Tool permissions, budget caps, and the underlying records |

**Packet curation is already half the judgment.** If an engineer or custom script pre-selects the one log query that exposes timestamp crashes and pastes the runtime-support clause into the prompt, calling the merge decision "autonomous LLM judgment" misattributes the curator's diagnostic work to the model.

**Tools do not confer judgment automatically.** A tool-using judge must (1) investigate only unknowns whose plausible answers could flip the choice, rather than re-running green suites, (2) read telemetry coverage limits alongside query results, (3) let retrieved facts actually move its verdict rather than rationalizing an initial bias ([rationale faithfulness over legibility](../theory/revision-guided-by-rationale-needs-faithfulness-not-just-legibility.md)), and (4) stop when further inquiry costs more than a cheap reversible change or when an unstated trade-off belongs with a maintainer. A practical hybrid pairs a fixed lightweight standing packet (diff, CI, declared support policy, known telemetry gaps) with bounded tools for targeted checks.

<a id="testing-the-bet-without-asking-the-judge-to-grade-itself"></a>

## Testing the bet without asking the judge to grade itself

A judge cannot certify its own choices through persuasive prose. Hold the proposal and purpose fixed and vary one decisive fact across a **three-arm paired diagnostic**:

1. **Arm 1 — Fact given in the packet.** Flip the decisive fact inside the packet and check whether the verdict flips cleanly. Failing Arm 1 shows the model cannot weigh evidence already in front of it.
2. **Arm 2 — Fact discoverable with tools under a stated budget.** Omit the fact from the packet while keeping it in logs, configs, or replay fixtures. Failing Arm 2 after passing Arm 1 isolates a failure of budgeted active inquiry.
3. **Arm 3 — Fact unknowable or trade-off unstated.** Restrict logs to partial coverage or omit priority rules for a genuine conflict. Failing Arm 3 after passing Arms 1–2 exposes fabricated certainty on real-world record holes.

Paired diagnostics are still an intermediate check. Testing net benefit compares downstream work under the LLM's selections against the project's existing admission rule on fresh changes, charging investigation compute and latency, maintainer time spent on escalations, and breakage incurred before rollback.

## Scope

- No completed run of the three-arm comparison is reported here.
- Keep three claims separate: (1) fixing a multi-criteria rule to evaluate outcomes, (2) whether current LLMs make net-useful selections under realistic budgets and partial logs, and (3) whether **prompting the judge with a formal decision-analysis framework** beats giving it the plain purpose and tools—stating a method in prose establishes neither model competence nor prompting gain without its own controlled comparison.

---

Relevant Notes:

- [On-balance judgment with an LLM](../theory/on-balance-judgment-with-an-llm.md) — see-also: tracing rival remedies that avoid a conflict first and comparing candidate multi-criteria rules.
- [Defining improvement for open-ended work](../theory/defining-improvement-for-open-ended-work.md) — see-also: anchoring improvement claims in expected downstream work, alternatives, and commitments.
- [Necessary preference can guide improvement without a global measure](../theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) — see-also: the four verdicts separating missing evidence from contested trade-offs.
- [How can we test whether an agent improves its own methods?](./how-can-we-test-whether-an-agent-improves-its-own-methods.md) — see-also: extending evaluation beyond single-change admission to mixed-batch repair, criterion revision, and whole-loop net gain.
