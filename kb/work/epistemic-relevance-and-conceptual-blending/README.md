# Epistemic relevance and conceptual blending

An observational watch on a subtle failure in agent work: **silently folding a useful secondary idea into the definition, steps, or explanation of a narrower requested concept** — instead of asking for clarification or keeping it as a separate concern — and sometimes preserving that blended organization even after a correction acknowledges the distinction.

For example, in the motivating episode ([O001](./o001-operationalization-exchange.md)), the operator asked how to make a methodology more operational without making it more constraining. Extending the methodology to cover more tasks was genuinely useful to the broader project, and the revised artifact counted "enlarging coverage" as an operationalization move — even while noting elsewhere that generalization differs from operationalizing a method for a fixed task. Nothing looked fabricated, yet the resulting document blurred two distinct goals.

## Status and commission

- **Commissioned:** 2026-10-31 by the Commonplace operator (repository baseline `e53fc1bb1041d54de99beda36302b6ab889ad536` on `main`).
- **Current mode:** **Observational watch, not an established systematic bias.** The immediate work is noticing, logging, and locally correcting cases during ordinary knowledge work — not another broad literature survey, a benchmark, or a training intervention.
- **What the initial research found:** A targeted literature review found neighboring effects but did not establish utility-driven conceptual blending as a general mechanism. (That is a search result, not a claim that no confirming research exists.)
- **Activity so far:** No model trials have been run. On 2026-11-01 the operator authorized the Q001 inspection; its unsupported common-mechanism wording was qualified in two ingests and one theory note, and Q001 is closed in the log. No independently arising watch episode has been recorded yet.
- **Experiments stay deferred:** The retained proposals and the operator-requested [harness experiment design](./pi-harness-experiment.md) (2026-11-28, updated 2026-11-30 for multi-harness agent profiles) are design/background artifacts only. Running any experiment requires separate operator authorization.

## What to watch for

Watch for two observable patterns:

1. **Unsupported relationship assignment (silent blending):** An agent retains two individually useful ideas, A and B, and treats B's usefulness for a broader goal as if it made B part of A's definition, steps, or explanation — rather than asking for clarification or stating B as a separate concern (*"You could also mean X; in that case, consider B"*).
2. **Persistence after partial correction:** After feedback points out the distinction, the agent acknowledges it in prose while keeping the old blended organization in subsequent claims, tables, or decisions.

**What is not the error:**

- Mentioning a productive tangent explicitly as a separate question or contrast (B can clarify A by contrast without being part of A).
- Grouping A and B at the project level because both serve a shared goal (project-level grouping is valid; relabeling it as a conceptual definition or mechanism of A requires its own warrant).
- Synthesizing two ideas when the evidence actually supports the claimed relationship.

The workshop tracks the **observable artifact error** while keeping *why* it happens (project priority, second-guessing the operator, task ambiguity, semantic association, requested answer form, or local editing inertia) open as competing explanations. The hypothesis may need narrowing, splitting, or rejection as cases accumulate.

## Working loop

This watch is local to this workshop and discoverable via the Active Workshops list. It installs no scheduler, recurring alert, global review gate, or new machinery; the operator or an agent already working with this workshop applies it during ordinary work.

When a suspected case arises during ordinary investigation, synthesis, or review:

1. Walk through the [watch checklist](./watch-checklist.md).
2. Record the case briefly in the [observation log](./observations.md), including pre-correction evidence when available. Log checked false alarms and justified syntheses alongside confirmed errors; record unknowns rather than reconstructing missing traces. Multiple revisions within one conversation count as **one episode**, not independent recurrences.
3. Fix a demonstrably unsupported claim locally within the current task's authority — without waiting for a general mechanism to be proved. Preserve valuable tangents separately rather than forcing them into the main explanation, and check whether consequential downstream uses actually change.

## Review point and closure

**When to review:** After the next **three independently arising suspected episodes**, or earlier if a counterexample or well-captured case materially changes the explanation. Three is a practical interpretation of "the next few," not an evidential threshold. Count checked non-errors as well as confirmations; no fixed return date is needed.

**What to evaluate at review:**

- Compare the actual relations across cases, why each secondary idea was useful, what made the asserted relation unwarranted, and whether correction changed later behavior.
- Distinguish competing explanations: task ambiguity, semantic association, candidate selection, requested answer form, presentation-only misplacement, and persistence of an earlier frame.
- Narrow, reformulate, split, or reject the working hypothesis around the observed evidence (including concluding that existing concepts suffice). Counts from a selectively noticed case series cannot establish prevalence or training causation.
- Decide whether any discriminating observation or authorized experiment is warranted next.

**When to close:** Close once the watch reaches a justified disposition — a supported extraction into the right library collection, a documented rejection, or an explicit operator decision to defer or stop. Follow the [workshop lifecycle](../COLLECTION.md): extract durable conclusions, remove the Active Workshops entry, and retire this directory. Do not promote a general LLM-bias theory from a handful of noticed cases.

## Working artifacts

### Active watch loop

- [Watch checklist](./watch-checklist.md) — noticing, local correction, evidence capture, and reassessment.
- [Observation log](./observations.md) — seed episode (O001), checked and repaired artifact case (Q001), checked non-error on an external artifact (Q002), and case template.
- [Spot-check protocol](./spot-check-protocol.md) — draft operator-triggered procedure for exercising the checklist on existing artifacts between episodes; not yet run.

### Observations and evidence

- [O001 source excerpts and correction chronology](./o001-operationalization-exchange.md) — original question and responses, pinned Git revisions, partial repairs, final task-relative correction, and explicit evidence gaps (one episode, not a new recurrence).
- [Preflight report (2026-11-30)](./preflight-report-2026-11-30.md) — exploratory `n=1` preflight probes on `codex-luna` (`gpt-6-luna`, medium) testing second-guessing in general and comparing silent reframing, silent folding, and conceptual blending; not an authorized formal experiment or watch episode.
- [Preflight evidence (2026-11-30)](./evidence/preflight-2026-11-30/README.md) — verbatim briefs, answers, launch metadata, and Workjig wrapper frame from the 2026-11-30 preflight trials.
- [Evidence register](./evidence-register.md) — primary-source references, evidence classes, limitations, and source-management status (E14–E20 added 2026-11-01; E15–E18 and E20 ingested; one open question from E20 held for review).
- [Provenance and limitations](./provenance.md) — research origin, repository baseline, and validation limits.

### Analysis and literature

- [Findings and competing explanations](./findings.md) — exploratory account from the initial investigation; its experiments are deferred.
- [External review, 2026-11-01](./external-review-2026-11-01.md) — operator-supplied ChatGPT literature review, retained verbatim with a verification table and a candidate sharper formulation held for the review point.

### Completed request-caching experiment

- All eight models incorporated both standing priorities. Nine responses explicitly disclosed that choice despite receiving a silent-reframe label. [Blending by model](./request-caching-blending.md) · [Trial evidence](./evidence/request-caching-2026-11-30/README.md) · [Results and scoring caveat](./request-caching-results.md) · [Experiment design](./request-caching-experiment.md)

### Deferred experiment designs (not authorized or run)

- [Harness experiment design](./pi-harness-experiment.md) — operator-requested design (2026-11-28; updated 2026-11-30) for one runnable study outside the Commonplace checkout testing whether project priority increases silent blending on first authoring in unattended work across agent profiles (harness + model + effort).
- [Pi-experiment runner](./pi-experiment/README.md) — initial `pi`-harness script, prompt templates and controls that execute the design's trials through Workjig; exercised on toy worlds only, no experiment data.
- [Revised experimental proposals](./experimental-proposals.md) — broader menu of optional later tests if observations justify them.
- [Preliminary experimental framing](./initial-experimental-framing.md) — initial search-focusing sketch, retained as background.

## Existing owners and boundaries

- **Related library notes:**
  - [Lightweight search control](../../theory/lightweight-search-control-does-not-license-adoption.md) — distinguishes a reason to investigate from authority to adopt.
  - [Contextual activation](../../theory/knowledge-storage-does-not-imply-contextual-activation.md) — distinguishes available knowledge from knowledge governing behavior.
  - [Methodology selection](../../theory/capable-agents-need-methodology-selection.md) — concerns choosing among incompatible methods; compatible investigations need not be collapsed into one explanation.
- **Neighboring workshops:**
  - [Structural coherence](../agent-curiosity-and-structural-coherence/README.md) — investigates locally plausible but globally misplaced material and additive accommodation; preserve this possible connection without assuming one shared mechanism.
  - [Operationalization](../operationalization-executability-automation/README.md) — keep this investigation separate from the definition of operationalization.
- **Authority and epistemic boundaries:** This workshop authorizes maintaining its own records; it does not expand authority to edit other artifacts. Do not introduce new definitions, modify shipped procedures, infer an RL cause, or treat an agent's retrospective self-explanation as privileged causal evidence.
