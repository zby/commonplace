---
description: "Operational checklist of 11 agent-memory requirements—capture, import, traces, extraction, access modes, activation, promotion, alignment, lifecycle, authority, and effect evaluation—for auditing or designing a memory system"
type: types/note.md
traits: [has-external-sources]
tags: [agent-memory, context-engineering, learning-theory]
---

# Checklist for Agentic Memory Systems

Use this checklist when designing, auditing, or comparing an agentic memory system. It expands the 11 operational requirements derived in [Designing a Memory System for LLM-Based Agents](../theory/designing-agent-memory-systems.md) into concrete failure modes, real-system illustrations, and audit questions. The items are organized by memory operation rather than implementation layer—a system may satisfy them through files, databases, runtime services, prompts, skills, review workflows, or learned policies. Where deeper theory already exists, each section links to `kb/theory/` rather than re-deriving it here.

## Create memory directly

Write useful artifacts while understanding, provenance, and caveats are still live in context instead of forcing every lesson through post-hoc trace mining. Direct creation is not blank-page capture: destinations should expose creation contracts, templates, and validation at write time, routing each item by [representational form](../theory/definitions/representational-form.md) (natural-language, symbolic, or distributed-parametric) and [behavioral authority](../theory/definitions/behavioral-authority.md) (consumer, channel, and force; see [axes of artifact analysis](../theory/axes-of-artifact-analysis.md)). Direct capture fails when notes are accurate but unfindable, instructions steer wrongly, or checks freeze temporary workarounds.

- Are context, provenance, caveats, and intended use captured while still live?
- Do destinations expose creation contracts and validation before promotion?
- Can a future agent find and apply the artifact without replaying the originating session?

## Import external knowledge

When authoritative project knowledge already exists outside the memory substrate (repos, docs, tickets, archives), provide an import path that converts it into internal form. Import is not raw copying—it is condensing plus [constraining](../theory/definitions/constraining.md) into the receiving system's types, links, provenance, and trust markers, staging large or contested material in a [workshop](../theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) first. [sift-kg](../agent-memory-systems/reviews/sift-kg.md) illustrates what import involves in a document-to-graph pipeline: schema choice, per-stage artifacts, source provenance, deduplication, and reviewable merges while keeping source files outside the graph.

- Is import conditional on external project knowledge actually existing?
- Does imported material retain source evidence, limitations, and internal artifact contracts?
- Can imports be re-run or updated as internal knowledge changes?

## Preserve evidence without loading history

Keep enough raw session evidence for audit, debugging, rework, and later extraction without making history the acting agent's default context ([session history should not be the default next context](../theory/session-history-should-not-be-the-default-next-context.md)). Text-heavy traces are cheap to store, whereas media payloads, telemetry firehoses, secrets, and regulated multi-user streams require redaction and selective capture before broad logging. Session lifecycle (commit, checkpoint, archive, retry, abandon) is part of the requirement: [OpenViking](../agentic-system-analyses/retained/volcengine--openviking/runtime.md#rt-rte-session-commit) queues extraction asynchronously on session commit (commit means evidence is archived, not yet extracted), while [WUPHF](../agentic-system-analyses/retained/nex-crm--wuphf/memory.md#mem-rte-memory-brief) illustrates read-side clipping by appending a brief of selected snippets rather than full history.

- Does the system separate capture and retention from ordinary context loading?
- Are secrets, payload volume, privacy, and user scope governed before extraction?
- Can failed or interrupted sessions be resumed, audited, or re-extracted from checkpoints?

## Use trace extraction as meta-learning

Mine session logs after the fact for lessons not captured during the live session or visible only across runs, but stratify candidates by **oracle strength**: explicit corrections carry both negative and positive signal; silent failures (retries, fallbacks, warnings) are weaker; preferences and procedures emerge across runs; discoveries and broad syntheses have the weakest immediate oracle. Without signal stratification, weak discoveries gain the same apparent authority as verified fixes. Extraction also needs **evolution** (updating, splitting, merging, or re-tagging old memory rather than only appending), as in [A-MEM](../sources/a-mem-agentic-memory-for-llm-agents.ingest.md), [Hindsight](../agentic-system-analyses/retained/vectorize-io--hindsight/memory.md#mem-rte-observation-consolidation), and [Cludebot's dream compaction](../agentic-system-analyses/retained/sebbsssss--cludebot/memory.md#mem-rte-dream-compaction). Keep readable-artifact promotion separate from trained distributed-parametric policies such as [AgeMem](../agentic-system-analyses/retained/2601-01885v1/memory.md), which belong only where feedback oracles are strong ([codification and relaxing](../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md)).

- Does extraction distinguish strong corrections from weak-oracle discoveries and keep candidate status explicit?
- Can new evidence revise or consolidate nearby old memory instead of only appending?
- Are learned parametric memory-management policies restricted to domains with strong feedback?

## Serve multiple consumers

Acting agents, schedulers, reviewers, learning loops, governance processes, maintainers, and work in flight jointly exercise incompatible **access modes**. A surface here means an access mode—always-loaded control constraints, triggered push activation, pull search with evidence-sufficiency signaling, live work state, or audit replay—not necessarily a separate database; one git-backed file tree can host several access modes when records carry the required fields and delivery routes. Separate **access-mode losses** (pull-only search cannot supply unprompted activation, and rank-only search hides weak evidence) from **record-schema losses** (unstructured flat stores drop provenance, priority, and work dependencies). Keep active work distinct from retrospective recall ([active work state is not retrospective memory or chat history](../theory/active-work-state-is-not-retrospective-memory-or-chat-history.md)) and use progressive-disclosure pointers so the context engine cheaply decides what *not* to load ([agents navigate by deciding what to read next](../theory/agents-navigate-by-deciding-what-to-read-next.md)). In [Cludebot](../agentic-system-analyses/retained/sebbsssss--cludebot/epistemic.md#epi-rte-confidence-consumption), one shared recall pipeline adapts delivery across two consumers (advisory hedging text for its response service; a score and sufficiency flag for its MCP client), yet neither forces abstention nor calibrates epistemic warrant—so sufficiency signals need calibration or an independent check. Extra views add drift and routing cost; when one consumer queries structured records and knows what to ask, one pull interface suffices.

- Does the system support pull search, push activation, sufficiency signaling, live work state, and audit replay where needed?
- Do records preserve provenance, priority, status, and dependencies behind shared read paths?
- Are evidence-sufficiency signals calibrated rather than treating top similarity as warrant?
- Can the context engine cheaply decide what not to load?

## Activate behavior-changing memory

A stored lesson only matters operationally if it fires before the agent repeats the mistake ([knowledge storage does not imply contextual activation](../theory/knowledge-storage-does-not-imply-contextual-activation.md); [fixed review rules must identify when incident lessons apply](../theory/fixed-review-rules-must-identify-when-incident-lessons-apply.md)). Choose a [consumption path](../theory/definitions/behavioral-authority.md#scope) suited to the occasion. Options include always-loaded constraints, on-reference loading, on-invoke skills/tools, on-situation typed cues (trigger condition, lesson, source pointer, authority, consequence weight), or symbolic checks/guardrails. Entering context does not establish **behavioral faithfulness**: under causal perturbation, [LLM Agents are not Always Faithful Self-Evolvers](../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md) found agents "consistently depend on raw experience" while often disregarding or misinterpreting condensed experience. [Synapptic](../agentic-system-analyses/retained/appcuarium--synapptic/epistemic.md#epi-rte-benchmark-judgment) illustrates two testing gaps: testing whole profiles rather than individual guards, and computing exclusion verdicts that [publication never applies](../agentic-system-analyses/retained/appcuarium--synapptic/runtime.md#rt-clm-target-filtering). Self-contained docs and runnable doctests from Gao and Chen's [trace study](../sources/from-agent-behaviour-to-agent-friendly-documentation.ingest.md) remain untested hypotheses until shown to change behavior.

- Does behavior-changing memory activate before risky actions without wasting ambient context?
- Does the system verify behavioral uptake on the context the agent actually receives, per item rather than only per bundle?
- Are noisy, redundant, or harmful cues demoted or retired?

## Promote only when value exceeds cost

Being true or useful once does not earn durable storage. Promotion adds review, update, invalidation, connection, retirement, consultation, and context costs—plus behavioral risk for [system-definition artifacts](../theory/definitions/system-definition-artifact.md)—so promotion requires a value gate separate from [validity](../theory/choosing-what-to-learn-requires-both-validity-and-learning-value-gates.md). Keep candidates cheaper and less authoritative (e.g. a triaged observation inbox) until **marginal future retrieval or activation value** exceeds net cost relative to keeping (triage backlog, context decay, repeated failures) or discarding. For unprompted use, the consumption path needs an independent trigger ([promotion selects for unreliable activation](../theory/promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md)), and workarounds for [measurable, widespread model failures](../theory/measurable-widespread-model-failures-and-upstream-fixes.md) face shorter benefit horizons.

| Signal profile | Fate or destination | Bar & rationale |
|---|---|---|
| Low recurrence, low consequence, below holding cost | **Discard** | Prevents clutter and review drag. |
| High volatility or unclear mechanism | **Candidate inbox** or **existing domain work surface** (issues, tests, design docs) | Avoids freezing fast-changing facts; keeps domain artifacts authoritative. |
| Explanatory value, low authority, uncertain retrieval | **Note, ADR, index, or provisional low-authority tier with retirement review** | Low behavioral risk; non-use in a review window is evidence against retrieval value, not proof of zero value for rare items. |
| Recurring work pattern needing judgment & activation | **Procedure, skill, runbook, or checklist** | Adds instruction authority and staleness risk; weigh review bar against omission risk. |
| Recurring, stable rule with deterministic predicate | **[Codified](../theory/definitions/codification.md) symbolic check** (schema, validator, test, linter, script) | Removes reinterpretation and can yield negative net maintenance cost; [spec mining](../theory/spec-mining-as-codification.md) applies recurrence + stability here. |
| Stable, compact rule with high frequency *or* high consequence of a miss | **Always-loaded policy** | Spends context every session; rare safety rules qualify by consequence. |

These destinations are parallel, not one linear gradient: a mechanical check can enforce an unchanged rule. Both prose and code can [constrain](../theory/definitions/constraining.md) a decision by narrowing or ranking permitted choices or settling a disputed boundary. An index that only improves retrieval does none of these. Promote behavior-changing material into an authoritative source and render compiled views from it.

- Does triage choose among promote, keep, and discard (and triage the inbox) rather than promoting every valid observation?
- Does the bar scale with destination authority, consultation/context cost, and behavioral risk (admitting rare, high-consequence rules to always-loaded policy)?
- When activation value is claimed, what triggers the consumption path, and when should the team review or retire the artifact?

## Keep compiled views aligned

Distinguish retained surfaces by **lineage** and **behavioral authority**: what is authoritative versus derived, and what summarizes versus shapes behavior. A rebuildable index must not become policy, and external artifacts (tickets, reports, dashboards, source files) may remain the true authority behind condensed views. Every behavior-changing derivative—cues, prompt excerpts, checklists, lint rules, generated reminders—needs source-of-truth rules: provenance, source version or hash, generation time, owner, and regeneration or staleness-marking rules. Ordinary reference summaries need only lightweight provenance; automatically loaded or enforcing surfaces need stricter staleness enforcement (failing checks or blocking stale loads) than on-demand views. Direct edits to compiled views must flow back to the source or stay unactivated as proposed changes (or, for urgent live fixes, carry a visible stale mark and bounded reconciliation step). [Synapptic](../agentic-system-analyses/retained/appcuarium--synapptic/runtime.md#rt-clm-target-filtering)—a CLI tool compiling session transcripts into assistant instruction files—illustrates compiled-view drift: publication counts guards excluded by per-model verdicts, yet writes already-saved narratives without regenerating them. See [always-loaded context mechanisms](../theory/always-loaded-context-mechanisms-in-agent-harnesses.md).

- Can every behavior-changing derivative name its authoritative source, derivation path, and regeneration rule?
- Does staleness enforcement tighten for automatically loaded or enforcing surfaces over ordinary summaries?
- Are direct edits to compiled views reconciled back to source or held unactivated/visibly stale rather than becoming silent policy?

## Retire, redact, supersede, relax

Learning is incomplete without forgetting and revision: every stale artifact competes for attention, search rank, review time, or behavioral authority ([context efficiency](../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md)). Support redaction before trace extraction, explicit candidate/accepted/superseded/retired states, periodic inbox triage, consequence-tempered decay, retirement tests for ineffective or noisy cues, and relaxation of brittle rules that exclude useful alternatives. Where domains need "what was true then?" in addition to "what is current?", treat time as a query dimension. Lifecycle metadata works only when processes act on it: [Graphiti](../agentic-system-analyses/retained/getzep--graphiti/memory.md#mem-clm-withdrawal-scope) marks edges invalid without filtering basic search to current facts by default; [cass-memory](../agentic-system-analyses/retained/dicklesworthstone--cass_memory_system/memory.md#mem-obj-feedback-events) wires candidate-to-deprecated transitions and decay; [REM](../agentic-system-analyses/retained/satyammistari--rem/memory.md#mem-abs-memory-withdrawal) defines `active`/`superseded` columns without wiring an update path.

- Does lifecycle metadata actually drive filtering, retirement, and relaxation processes?
- Are sensitive traces redacted before extraction or reuse?
- Are ineffective cues and brittle codified rules retired or relaxed, and temporal queries supported where needed?

## Make authority explicit

Name who—or which process—may **read, write, promote, activate, enforce, revise, and retire** memory. Because [the boundary of automation is the boundary of verification](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md), authority must scale with risk: automated processes capture traces and propose candidates, while humans or reviewed workflows govern durable [knowledge artifacts](../theory/definitions/knowledge-artifact.md) and high-authority [system-definition artifacts](../theory/definitions/system-definition-artifact.md). In team or multi-agent systems, specify private, team-visible, canonical, pending, and operational scopes: [WUPHF](../agentic-system-analyses/retained/nex-crm--wuphf/memory.md#mem-rte-scoped-notes) copies private notes to shared storage while keeping the local copy, whereas [cq](../agentic-system-analyses/retained/mozilla-ai--cq/runtime.md#rt-rte-local-drain) deletes the local entry on transfer even though remote reads still await approval—causing lessons to vanish mid-promotion. Shared or regulated systems also need enforced read access, tenancy, and audit provenance: [SAGE](../agentic-system-analyses/retained/l33tdawg--sage/runtime.md#rt-rte-targeted-recall) filters authorization on REST targeted recall (full transport uninspected), [OpenViking](../agentic-system-analyses/retained/volcengine--openviking/runtime.md#rt-clm-scoped-retrieval) relies on backend filter enforcement, and [Hindsight's](../agentic-system-analyses/retained/vectorize-io--hindsight/runtime.md#rt-clm-tenant-check) default tenant check does not authenticate callers.

- Are read, write, promotion, activation, enforcement, revision, and retirement separately assigned by risk, form, and consumption path?
- Are private, team-visible, pending, and canonical memory states cleanly separated during transfer?
- Is tenant/access enforcement verified rather than merely declared?

## Evaluate memory by effects

Never count "memory written" as learning; evaluate whether retained memory improves downstream tasks, answers, artifacts, or behavior across 12 separable dimensions: **direct retrieval**, **navigability**, **contract fitness**, **activation**, **behavioral uptake**, **context efficiency**, **lineage alignment**, **evidence sufficiency**, **temporal correctness**, **work-surface fit**, **lifecycle health**, and **promotion economics**. QA retrieval can pass while activation or uptake fails ([Self-Evolvers](../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md)). [Memento-Skills](../sources/memento-skills-let-agents-design-agents.ingest.md) demonstrates reporting route hits and downstream judged success separately so routing quality is not confused with task impact (while leaving causal uptake as an additional layer). Use held-out retrieval tests, WITH/WITHOUT activation comparisons, lineage/provenance audits, lifecycle reviews, sufficiency gates, and temporal checks.

- What future capacity was each retained artifact supposed to improve, and is that change observed in downstream behavior?
- Are discovery, activation, behavioral uptake, and final task outcome measured separately?
- Can the system detect memory that exists yet is unused, stale, misleading, or weakly supported?

---

Relevant Notes:

- [Designing a Memory System for LLM-Based Agents](../theory/designing-agent-memory-systems.md) — see-also: parent synthesis deriving the design pressures behind these 11 requirements
- [Agent memory coverage](../reference/agent-memory-coverage.md) — evidenced-by: how Commonplace's shipped surfaces realize these requirements and where gaps remain
- [Trace-learning techniques in related systems](../agent-memory-systems/trace-learning-techniques-in-related-systems.md) — see-also: historical survey of trace-mining systems across artifacts, policies, and procedures
- [Large Language Model Agents Are Not Always Faithful Self-Evolvers](../sources/llm-agents-are-not-always-faithful-self-evolvers.ingest.md) — evidenced-by: causal-perturbation evidence that present condensed memory can fail to drive behavior
- [Memento-Skills](../sources/memento-skills-let-agents-design-agents.ingest.md) — evidenced-by: measurement split between routing hits and downstream task success
