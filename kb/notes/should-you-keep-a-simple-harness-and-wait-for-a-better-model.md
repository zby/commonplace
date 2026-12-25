---
type: types/note.md
description: "A reply for discussions proposing a minimal harness and waiting for better models: separates what upgrades absorb from what stays external, and generic runtime from deployment content."
traits: [has-comparison, has-external-sources]
tags: [architecture]
connected: "2026-12-08"
---

# Should you keep a simple harness and wait for a better model?

Keeping a minimal harness and waiting for stronger models is a sound strategy for one part of an agent system and a mistake for three others. Stronger models routinely retire scaffolding built around yesterday's weaknesses. That observation does not imply that everything outside the model disappears, or that waiting is more faithful to the Bitter Lesson.

## What waiting gets right—and where the Bitter Lesson reading slips

The strategy is right when the problem is fixed and the extra structure only patches current model limits. On a fixed workload, [scaling absorbs scaffolding](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md): step-by-step prompting, retry loops, and narrow checklists lose value as models hold goals longer and follow principles directly. Avoiding heavy, hard-to-reverse scaffolding for today's gaps also avoids [costly structural entrenchment warranted only by current-task fit](../theory/current-task-fit-alone-does-not-warrant-costly-entrenchment.md).

Waiting is not, however, a purer application of the Bitter Lesson. [The Bitter Lesson selects production methods, not representational forms](../theory/the-bitter-lesson-selects-production-methods-not-representational.md): it contrasts human-supplied task competence with search and learning, not external artifacts with model weights. Waiting for a frontier release does not remove human design—architectures, data mixes, and training setups remain human-designed [general production machinery](../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md). It moves design out of your deployment and into the model lab. That can be a sensible engineering trade-off when your tasks stay inside a general capability curve, not a general proof against maintaining local structure.

## Four harness functions that age differently

Instead of debating whether models have permanent capability limits, sort harness work by *why* it sits outside the model. [Why a harness function is external predicts its fate across upgrades](../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md) states this as a theory claim with its refutation conditions; the table is the short version:

| Function | Why it sits outside the model | Effect of a stronger model |
|---|---|---|
| **Capability-gap scaffolding** (checklists, rigid decompositions, retry scripts) | Compensates for short reliable horizons or weak instruction following | Absorbed on fixed tasks; recurs only when deployments assign harder work at the [deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) |
| **World interface and execution** (tool execution, shell, filesystem, persistence, effect semantics) | A model maps context to output; acting, persisting state, and running exact checks sit in a [runtime outside model interpretation](../theory/code-complements-weight-prompt-with-symbolic-operations.md) | Does not disappear, though the interface can stay small and generic |
| **Independence and authority** (decorrelated checks, governed records, permissions and approval boundaries) | Error correction needs [checks whose failures are decorrelated from the generator's](../theory/error-correction-works-above-chance-oracles-with-decorrelated-checks.md); [reproducing a record in weights does not confer authority](../theory/parametric-reproduction-cannot-replace-an-authoritative-record.md) | Does not disappear; rarer errors and stronger autonomy can raise the stakes of independent checks |
| **Deployment-specific knowledge** (local decisions, conventions, failure history, project tools) | Exists only in one environment and changes on the deployment's cadence, not a pretraining cycle | Persists outside general weights; [fixed-weight deployments can adapt it between releases](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md) |

Only the first row is directly eroded by model upgrades on a fixed task. [Model upgrades obsolete retained artifacts by function rather than uniformly](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md), and even under unbounded context, [authority-bearing constraints and symbolic codification](../theory/system-definition-artifacts-are-crystallized-reasoning-under-context.md) (committing rules to executable code or checks, per [codification](../theory/definitions/codification.md)) survive after scarcity-driven heuristics melt. A self-reported upgrade redesign illustrates the same split: the author of [claude-workstream-kit](../sources/claude-workstream-kit-fable-agent-scaffolding.ingest.md) retired multi-phase checklists, compliance scripts, and sync layers after moving to stronger models while keeping durable project decisions in project files (`workstream.md` and `ACTIVE.md`) and retaining human-authority closure gates requiring cited evidence.

## Will harness evolution end at one simple harness?

The question splits in two—matching the separation between a [general agentic substrate and family-specific production knowledge](../theory/agentic-substrate-needs-family-specific-machinery-to-be-a-factory.md):

- **The generic runtime mechanism** (loop, tool execution, filesystem or state store, context assembly, permissions) may plausibly settle into a small, standard interface—the "simple harness"—for the second and third functions above. Orchestration need not be part of it: [the practical scheduler is the host language](../theory/the-practical-scheduler-is-the-host-language.md), so orchestration programs are content run on a returning model call. What the mechanism does need, once evolution moves into content, is a store for retained procedures in both prose and code, with paths to codify and to relax them and rules for admission and retirement. Whether current coding-agent harnesses are actually converging on one fixed design remains an open empirical question, not an established result ([separating scheduling, context assembly, and external state](../theory/agent-runtime-analysis-should-separate-scheduling-context-state.md)).
- **The deployment content** (project decisions, local checks, failure traces, conventions, and reusable scripts) cannot settle while environments, goals, and assigned task difficulty keep changing. Evolution does not stop; it shifts out of generic runtime code and into the maintained content that runs on top of it.

Once the generic runtime is thin, the real choice is **keep versus regenerate each run**. A stronger model with a simple harness can re-derive more from scratch. Retaining deployment content still pays when the content must be authoritative rather than merely plausible, or when [rediscovery and re-verification costs on recurring tasks exceed maintenance and retrieval costs](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) (see also [store-versus-recompute economics for model-facing values](../theory/llm-recompute-cost-inverts-the-store-vs-recompute-default.md)). Fixed-benchmark evidence also shows that the payoff of retained harness updates shifts non-monotonically across model tiers: in [Harness Updating Is Not Harness Benefit](../sources/harness-updating-is-not-harness-benefit.ingest.md), mid-tier models gained the most from updated harnesses while stronger models gained less under a ceiling effect (on SWE, Qwen3-235B gained 19.3 percentage points versus 4.4 for Qwen3-32B and 2.6 for Opus 4.6). That is a concrete reason to re-check retained procedures after switching models—using [operational signals for relaxing candidates](../theory/operational-signals-that-a-component-is-a-relaxing-candidate.md) to separate optional sequences from real requirements and handoff bugs—while keeping in mind that fixed benchmarks leave changing deployment workloads open.

## When "simple harness + wait" is the right bet

Choosing to wait is a real strategy, not a default excuse, when it meets the conditions for [productive deferral](../theory/productive-deferral-requires-option-evidence-and-convergence.md): you know what upgrade or test would change your design, delaying does not lose an unrecoverable record or option, and you have a trigger to revisit the choice. In practice, weigh these factors toward a minimal harness and waiting:

- task difficulty is fixed or saturating, rather than expanding with each release;
- errors are cheap to catch or regenerate, and outputs carry no institutional authority;
- tasks rarely recur in the same deployment context, so maintained artifacts will not repay upkeep;
- the proposed structure would be expensive to reverse and only patches a known model weakness.

No single factor settles it. If outputs carry authority, or waiting would lose a record that cannot be rebuilt, that outweighs the others: keep the record and the checks even if the rest of the harness stays minimal.

Invest in durable external content—records, checks, conventions, and promoted tools—when decisions carry authority, local state and history cannot be derived from general priors, recurring tasks pay repeated rediscovery costs, or your deployment keeps pushing into harder, longer-horizon work.

## Scope

- This reply separates *functions* that resist absorption from *carriers* that hold them today. Saying a function stays external does not prove that today's prose files, harness layout, or hand-authored rules are permanent; [carriers can change or migrate even while the underlying function persists](../theory/the-bitter-lesson-selects-production-methods-not-representational.md#what-happens-to-the-checklist-when-the-model-learns-the-rule).
- Whether the generic runtime interface converges, how much external structure frontier deployments keep needing across model generations, and where the keep-versus-regenerate boundary settles all require longitudinal comparison across upgrades rather than fixed-benchmark snapshots.

---

Relevant Notes:

- [Why a harness function is external predicts its fate across upgrades](../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md) — see-also: the theory claim behind the four-function table, with its refutation conditions, the mechanism/content conjecture and the procedure-store requirement.
- [Will better models make review checklists obsolete?](./will-better-models-make-review-checklists-obsolete.md) — see-also: companion reply applying the same functional split specifically to checklists versus open-ended critique.
- [Scaling absorbs scaffolding at fixed task difficulty, not at the deployment frontier](../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) — see-also: fuller argument and paired benchmark evidence on why fixed-task absorption does not settle frontier demand.
- [Model upgrades obsolete notes by function rather than uniformly](../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md) — see-also: detailed functional breakdown of which retained artifacts erode or survive across model upgrades.
- [The bitter lesson selects production methods, not representational forms](../theory/the-bitter-lesson-selects-production-methods-not-representational.md) — see-also: fuller Bitter Lesson analysis separating production method from representational form and fixed general machinery.
- [System-definition artifacts are crystallized reasoning under context scarcity](../theory/system-definition-artifacts-are-crystallized-reasoning-under-context.md) — see-also: unbounded-context thought experiment separating scarcity-driven heuristics from authority-bearing constraints and structural codification.
- [An agentic substrate becomes a software factory through family-specific production machinery](../theory/agentic-substrate-needs-family-specific-machinery-to-be-a-factory.md) — see-also: formalizes the split between general agentic substrate and reusable family-specific production knowledge.
- [Rediscovery costs on recurring tasks can justify gated code reuse](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) — see-also: economic comparison of retaining checked artifacts versus regenerating procedures each run.
- [Productive deferral requires a preserved option, discriminating evidence, and a convergence rule](../theory/productive-deferral-requires-option-evidence-and-convergence.md) — see-also: test separating disciplined waiting for better models from ungrounded postponement.
- [Operational signals that a component is a relaxing candidate](../theory/operational-signals-that-a-component-is-a-relaxing-candidate.md) — see-also: helps separate optional sequences that can be relaxed after an upgrade from required constraints or handoff bugs.
- [Ingest: Claude Fable 5 Made Most of My Agent Scaffolding Obsolete](../sources/claude-workstream-kit-fable-agent-scaffolding.ingest.md) — evidenced-by: self-reported redesign retiring checklists and compliance scripts while keeping durable project files and human-authority closure checks.
- [Ingest: Harness Updating Is Not Harness Benefit](../sources/harness-updating-is-not-harness-benefit.ingest.md) — evidenced-by: fixed-benchmark cross-pairings showing non-monotonic harness-benefit across model tiers, motivating re-evaluation of retained procedures after model switches.
