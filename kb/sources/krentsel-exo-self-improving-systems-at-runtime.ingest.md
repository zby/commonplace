---
description: "Exo agents cut model costs by revising their harness during work. The runtime protects the record of revisions but leaves open Commonplace’s question of which changes deserve reuse."
source: https://www.krentsel.com/assets/exo/krentsel-exo-preprint.pdf
captured: "2026-12-31"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 3bfb42b438b95f027b13b29fa240493241458bca65fc5df0d9cfb352f94b8c0f
ingested: "2026-12-31"
occasion: "Are the Exo and Commonplace research programs complementary?"
type: types/ingest-report.md
domains: [Exo, runtime harness adaptation, executor replacement, specialization cost]
learning_claims: true
tags: [learning-theory, self-improving-systems, continual-learning, improvement-loop, reflection, architecture, context-engineering]
---

# Ingest: Exo: An Architecture for Self-Improving Systems at Runtime

## Classification

This [systems preprint](https://www.krentsel.com/assets/exo/krentsel-exo-preprint.pdf) specifies runtime contracts, proves conditional preservation properties and reports comparative experiments. Alexander Krentsel, Sylvia Ratnasamy, Ion Stoica, Martin Casado and Ankur Goyal report on their own system, with affiliations at UC Berkeley, Andreessen Horowitz and Braintrust.

## Summary

Exo lets an agent use its ordinary coding tools to rewrite the program running its current task. An independent guardian controls activation. The design keeps execution history and prior artifact versions outside the editable program so a replacement can continue the task without erasing evidence of failed attempts. On AppWorld, against the same starting policy with editing disabled, Exo spent 61% less on model calls for held-out variants of familiar scenarios at the same observed 96.9% pass rate. Savings fell to 43% including learning and reflection. The paper also traces how repeated work can repay tool development within one long game objective. On less repetitive quests, Exo instead spent more per point than Codex or Pi.

## Contribution assessment (our opinion)

Long tasks make it expensive to finish a trial before revising how the agent works. Relative to the tool creation and periodic revision systems the authors discuss, the promising contribution is letting the acting agent replace even its own revision procedure without surrendering the execution record. The matched graded tasks make a credible case for efficiency gains from access to editing. They leave open whether the full freedom to replace the executor adds much over narrower tool editing, or whether agents become better at improving themselves.

## Quotes

> The agent can revise any policy code above the protected boundary, including its tools, model calls, compaction, and the procedures governing when and how it attempts further improvements.
> --- `kb/sources/.snapshots/krentsel-exo-self-improving-systems-at-runtime.md` @ `sha256:3bfb42b438b95f027b13b29fa240493241458bca65fc5df0d9cfb352f94b8c0f` — Section 4.1

> The agent can thus inspect and edit its own implementation during task execution, then request activation of the revised policy (Fig. 3(b)).
> --- `kb/sources/.snapshots/krentsel-exo-self-improving-systems-at-runtime.md` @ `sha256:3bfb42b438b95f027b13b29fa240493241458bca65fc5df0d9cfb352f94b8c0f` — Section 4.2

## Connections Found

The programs are complementary at the decision to put a change into use. Exo supplies a runtime where the agent can propose a repair during work, preserve the evidence and resume under new code. Commonplace asks [which decisions a check warrants](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md). Exo’s default guardian can reject a failed build, but cannot tell whether a diagnostic shortcut misses faults. The authors explicitly leave stronger checks open (§7). That gives the programs a shared experimental question: when does checking behavior before activation prevent enough later mistakes to justify the delay?

The paper also narrows the uncertainty around [the economics of gated code reuse](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md). AppWorld shows that savings can survive the cost of developing a specialization. The control retained memory and coding tools, but the treatment allowed context changes as well as reusable code. Neither the savings attributable to code alone nor the cost of checking it on fresh cases is known.

## Learning Claims (our opinion)

Exo exposes its executor source alongside a queryable history of actions, results, model costs and cache use. The agent can turn a repeated sequence of shell calls into a tool or change what later model calls see. For example, the combat policy kept only four earlier turn summaries in context while leaving older strategy in durable memory. The agent can thus revise how it uses the record without changing the record itself.

Against the [theory builder conditions](../theory/definitions/theory-builder.md), the evidence differs by step:

- **Localized content:** The combat tool states specific action rules, including when to retreat. Those rules are individually editable. The report gives less evidence that the agent separately states why each rule should work.
- **Consumption:** On held-out SREGym incidents the agent used its new incident snapshot tool first, changing which evidence it collected before diagnosis.
- **Content-directed criticism:** Repeated failed attacks prompted a change to skip stalled targets and retreat earlier. This suggests a diagnosis aimed at a particular rule. The authors’ account does not show the agent’s own argument against that rule or how it ruled out other causes.
- **Iteration:** The combat repair fed further work in the same run. The SREGym tool underwent five revisions before reuse. These sequences show that revised procedures shaped later rounds more clearly than they show later use of the reasons for revision.

The retained changes altered behavior within runs and across related tasks. Combat transfer on a fresh account used the specialized policy without further edits: evidence of use, not another round of revision. Improvement has separate support. On 20 unseen SREGym incidents from familiar fault families on different applications, the editable arm spent 35% less per incident than the same starting policy without editing. The authors report comparable correctness in additional runs. This supports more efficient diagnosis under those conditions, not a general capacity to revise better. The [fixed limits on learning](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) still matter: the agent can change when to propose edits but cannot change the protected acceptance rule. The experiments do not compare alternative rules.

## Extractable Value

1. **Test activation separately from promotion to wider reuse.** A change that builds could run in a disposable trial while an independent check tests its claimed scope before other tasks inherit it. Exo supplies the replacement point and retained history; Commonplace supplies a reason to compare the two decisions. The paper does not test this split. [experiment]
2. **Count repetitions inside a task.** When [comparing the cost of a note, training and a program](../theory/with-intermediate-setup-and-per-use-costs-training-wins-only-at.md#what-each-route-costs), count how often the team uses each version of a method before revising it. One long game objective can give a combat tool many uses. Conversely, across three runs per arm, distinct quests cost Exo $0.28 per point against $0.24 for Codex and $0.21 for Pi. The whole-harness comparison suggests counting recurring operations rather than tasks when estimating payback; it does not isolate repetition as the cause. [quick-win]
3. **Track prompt costs alongside tool calls.** On AppWorld, Exo moved the changing task list out of the standing prompt and built compact API documentation tools. Cached input share rose from 57.5% to 86.1%. A reuse study that counts only saved calls could miss cheaper inputs to the remaining calls. The paper does not isolate either edit’s effect. [quick-win]

## Limitations (our opinion)

Appendix A assumes every protected write passes through mechanisms the executor cannot edit. The authors say the broadly writable development configuration does not enforce that boundary. Even under complete mediation, preserved history cannot stop a hung executor or reverse external effects. Aggregate task scores do not certify individual replacements.

Appendix B reports one standalone and transfer pair per game objective and harness in its table. All arms retain history and sandbox state, and the harnesses differ beyond self-editing. The stronger AppWorld comparison uses three seeds in one task order, with variants of the same 50 scenarios. With a smaller model, Exo created tools but did not reuse them on held-out tasks and showed little cost difference. This limits transfer of the savings estimate without establishing a general model capability threshold.

## Recommended Next Action

Draft an experiment protocol for [gated code reuse](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md) comparing build-only admission with an independent fresh-case check for the same proposed helpers on recurring KB maintenance tasks, measuring total cost including checks and repeated errors on later tasks.
