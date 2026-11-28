---
type: agentic-system-analyses/types/agentic-system-workflow-report.md
description: "Gemini DemoLab deep research from a broad request through delegated evidence gathering, gap handling, and report delivery."
run-id: AAS-2026-11-28-demolab-36e18f16e5b5-01
reviewed-boundary: "6a5e364114af46a31afd64f833a41e3d83271da6"
---

# Gemini DemoLab workflow report

## Workflow account

The shipped `deep-research` skill prescribes a path from a broad question to a cited report. It is representative because it specifies not just parallel work but what workers return short of completion and what the lead does with incomplete or conflicting evidence. This account rereads the pinned `skills/deep-research/SKILL.md` already registered under SRC-1. It traces doctrine/design, not an observed run. It starts with a user request in a host that has activated the skill; activation and tool dispatch are outside DemoLab's boundary ([RT-RTE-skill-installation](runtime.md#rt-rte-skill-installation), [RT-ABS-local-dispatch](runtime.md#rt-abs-local-dispatch)).

1. **Turn the request into assignments.** The lead clarifies scope only when genuinely ambiguous and uses one quick search if the topic is unfamiliar. For a broad question it plans three to five non-overlapping tracks, with a lower cap of two to three for slow or high-thinking models. The lead asks the host to run `research` workers concurrently, using `browser` for a track that needs full-page reads of live or authenticated pages. Each worker gets its own angle, time frame, source scope and budget of at most eight to twelve searches or tool steps ([RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation); SRC-1: `skills/deep-research/SKILL.md`). Role selection does not establish access to authenticated pages or a particular context-isolation policy. If subagent tools are unavailable, the lead executes the tracks itself; that fallback changes who does the work, not what evidence the lead needs ([RT-RTE-direct-research](runtime.md#rt-rte-direct-research); SRC-1: `skills/deep-research/SKILL.md`).
2. **Return evidence even when a track cannot finish.** The lead tells workers to verify claims against primary sources, rather than treating search snippets as sufficient, and to include exact quotations or raw outputs for key numbers. At the budget limit, a worker should return verified partial findings and remaining gaps rather than keep searching. A partial return is thus usable evidence plus an explicit limit, not approval of the whole track. Neither the budget nor the evidence rule is a shipped executable gate (SRC-1: `skills/deep-research/SKILL.md`; [RT-ABS-local-dispatch](runtime.md#rt-abs-local-dispatch)).

   > Keep evidence primary: tell subagents to verify claims against primary sources rather than search snippets, include exact quotes or raw outputs for key numbers, and return partial verified findings plus remaining gaps when they hit their search budget instead of looping.
   > --- `skills/deep-research/SKILL.md`

3. **Recover without waiting for every track.** The lead reads results as they arrive. If most workers finish and one track stalls, the lead is told to cancel that worker and move on. One targeted follow-up pass is reserved for important gaps. A fresh verification worker is reserved for high-stakes or data-heavy reports ([WF-RTE-escalated-verification](#wf-rte-escalated-verification)). These are separate conditions: a stall does not itself require another search or a verifier. The text supplies no stall timer or way to confirm cancellation. It also does not give the verifier a required packet, independent answer key or approval right; the lead still owns synthesis (SRC-1: `skills/deep-research/SKILL.md`).

   > If most subagents finish and one track stalls, cancel the stalled worker and move on. Run one targeted follow-up pass only if important gaps remain, and spawn a fresh verification subagent only for high-stakes or data-heavy reports.
   > --- `skills/deep-research/SKILL.md`

4. **Deliver with gaps visible.** The lead composes a report with a two-sentence top-line summary and clickable inline citations. Source conflict or missing data calls for a brief Unresolved section, not a mandatory retry or a block on delivery. When the session artifact directory is available, the prescribed delivery is the report there plus a short chat pointer and key decisions. In headless runs the skill prescribes a direct reply. It does not specify another fallback for a failed write or a missing directory in an interactive session. The text supports these delivery instructions, not successful writes, recipient access or claim accuracy (SRC-1: `skills/deep-research/SKILL.md`).

   > Synthesize: write the final report to the session Artifact Directory Path when available, or reply directly in headless runs, using Simplified Technical English, inline clickable citations, a 2-sentence top-line summary, and a brief Unresolved section whenever sources conflict or data is missing. When writing an artifact, keep chat output to a short pointer and key decisions.
   > --- `skills/deep-research/SKILL.md`

## Shared records

### Components

none declared in this member

### Operative objects

none declared in this member

### Routes

#### WF-RTE-escalated-verification
Label: Fresh verification worker for selected reports
Part of: [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

This is the separately conditioned verification handoff within the supplied research route, not the initial workers' primary-source checks or the important-gap follow-up. In open-request research the lead decides whether the report is high-stakes or data-heavy and asks the host to spawn a fresh verification worker. The source names no required verification method, reference answer, human sign-off or verifier veto. The lead owns synthesis; the skill does not specify how a verifier's disagreement changes what the lead admits. SRC-1: `skills/deep-research/SKILL.md` (quoted in step 3).

- Immediate return: uninspected — the skill calls for a verifier but does not define its output or how the lead receives it.
- Later read-back: inapplicable — the handoff is for the current report, with no later reuse prescribed.
- Delegated visibility: uninspected — the instruction says fresh, but does not specify what findings, claims or sources the worker sees or whether the host isolates its context.
- Selection predicate: The lead classifies the report as high-stakes or data-heavy; no computation or threshold for that judgment is specified.
- Invalidation or expiry: uninspected — the verification instruction gives no separate stopping or invalidation rule.
- Activation or effect: Requests an additional verification worker; no observed spawn, rejection or change to the report is established.
- Evidence limits: Prose supports the dispatch condition and role, not a verification protocol or its effectiveness.
- doctrine conclusion status: claimed
- operation conclusion status: uninspected

### Claims

none declared in this member

### Evidenced absences

none declared in this member

### Behavioral-authority paths

none declared in this member

## Annotations

#### On [RT-RTE-research-delegation](runtime.md#rt-rte-research-delegation)

Workflow decision roles: The worker decides what it can return as verified at its budget limit; the lead decides whether unfinished work deserves another pass and what the finished report leaves unresolved. A partial return or stalled track is not a reason to treat missing evidence as verified. Delivery can proceed with disclosed gaps; the separate verification handoff is [WF-RTE-escalated-verification](#wf-rte-escalated-verification).
