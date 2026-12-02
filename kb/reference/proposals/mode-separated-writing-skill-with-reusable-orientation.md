---
description: "Proposal: open choices remaining after the cp-skill-write mode-split and pre-write orientation trial — evaluating delegation versus self-orientation, default thesis-sketch handoff, and cross-session report persistence"
type: reference/types/design-proposal.md
tags: [context-engineering]
---

# Mode-separated writing skill with reusable orientation

Commits `4bfe9fa9d` and `5ee4e5803` shipped a reversible trial of mode separation and delegated pre-write orientation in [`cp-skill-write`](../../instructions/cp-skill-write/SKILL.md) and [`orient-before-writing.md`](../../instructions/orient-before-writing.md). The shipped behavior is now described directly in those instructions and in root `AGENTS.md`. This proposal holds only the **undecided remainder**: whether delegated orientation earns its cost over in-writer self-orientation, whether a pre-draft candidate-thesis sketch should become the default handoff, whether raw orientation reports should persist across sessions under `kb/workflow-state/data/current/orient/`, and whether `cp-skill-write` should stay one two-path skill or split.

The intended outcome is to settle those open parameters from live use (or a discriminating probe) before promoting the trial to an ADR or rolling back delegation. The explanatory conjecture behind the shipped trial is that drafting misses happen when writers never read constraining notes in another vocabulary, and that a reporter starting from a structured handoff without source prose reaches notes that source-vocabulary searches miss.

A follow-on proposal, [self-orientation for small KBs](./self-orientation-for-small-kbs.md), covers making self-orientation the chosen route below roughly 100 notes rather than only a fallback. A separate successor proposal, [lifecycle split for write and revise](./lifecycle-split-for-write-and-revise.md), considers moving edit mode out of `cp-skill-write` into `cp-skill-revise` on top of the `connected:` mark and `commonplace-note-hash` shipped in `cc4ef8bce` (whose open recurring-sweep remainder lives in [connected incorporation mark and connect-report freshness](./connected-incorporation-mark-and-connect-report-freshness.md)).

## Current state (as of 2026-12-02)

- **Adopted (as a trial):** commits `4bfe9fa9d` and `5ee4e5803` split [`cp-skill-write`](../../instructions/cp-skill-write/SKILL.md) into Path A (new document) and Path B (edit existing document), added [`orient-before-writing.md`](../../instructions/orient-before-writing.md) with a 4-part structured handoff and in-context reuse, granted `Task` to `cp-skill-write` (for Claude Code; `agy` ignores `allowed-tools` and delegates via `invoke_subagent`), aligned [`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md)'s write/connect boundary sentence, and added a routing cue in `AGENTS.md`. No ADR has been written yet.
- **Unverified trial status:** the trial shipped ahead of its original retrieval probe and Claude Code depth-2 (`Task` inside `context: fork`) verification. On 2026-12-01, a planned retrospective Case 5 probe was cancelled because current writers no longer reliably reproduce the original baseline miss; evaluation therefore depends on live use or a fresh discriminating case.
- **Motivating episode (Case 5, 2026-11-24):** an agent (Gemini 4 Neon) extracted a theory note from the lead article (commit `d7b028047`) in conversation without loading `cp-skill-write`, assigning rollback, replay, and bookkeeping to the frozen LLM. Its pre-narrowing searches in article vocabulary never opened [Semantic work can be relocated but not eliminated](../../theory/semantic-work-can-be-relocated-but-not-eliminated.md) (present among 24 hits) or found [Scheduler–LLM separation exploits an error-correction asymmetry](../../theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md); concept queries (`bookkeeping`, `scheduler`) reached both. The operator narrowed the note in `872cf794e` (now `base-llm-competences-for-autonomous-selection-based-learning.md`).
- **Case 5 replays (`785ffc64a`, workshop `kb/work/replaying-operator-rulings/case-5-harness-offload-competences/`):** fresh tool-free writers given the two architecture notes produced full harness/model separation in 4 of 5 drafts across Opus and Sol; baseline writers 0 of 5; a topic-specific component-attribution rule 10 of 10 (rejected by the operator as too specific for writing/theory instructions). Replays supplied the notes and did not test autonomous retrieval.
- **Collection scale (as of 2026-12-01):** description plus filename bytes measure roughly 111 KB for `kb/theory/` (466 files), 59 KB for `kb/reference/` (268 files), and 22 KB for `kb/instructions/` (127 files). Full claim-title scans (`rg -N --no-filename -m1 '^# (.*)' -r '$1'`, excluding briefs) measure 28.9 KB over `kb/theory/` (458 titles) and 12.6 KB over `kb/reference/` (267 titles).
- [ADR 092](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) keeps `<stem>.brief.md` strictly as optional binding operator intent; the shipped trial keeps raw orientation reports transient and excludes quotes/traces from write briefs.
- [Deterministic write-context assembly](./deterministic-write-context-assembly.md) remains a complementary live proposal covering deterministic authoring inputs while excluding semantic discovery.

## Options (open remainder)

### 1. Keep the shipped trial defaults

Retain the current `4bfe9fa9d`/`5ee4e5803` behavior: delegated orientation via `orient-before-writing.md`, optional 3–5 bullet pre-draft thesis sketch, strictly in-context transient reports (no workflow-state file), and two internal paths inside `cp-skill-write`.

**Operativity path:** no further skill change; formalize in an ADR once live use confirms delegation value and harness depth-2 behavior.

### 2. Promote candidate-thesis handoff to default and/or persist reports in `kb/workflow-state/`

Make a 3–5 bullet pre-draft thesis sketch the default handoff in `cp-skill-write` Step 5 (so concrete attributions are exposed before prose is drafted), and optionally write gitignored, regenerable orientation reports under `kb/workflow-state/data/current/orient/<collection>/<target>.orient.md` when work on one draft spans sessions.

**Operativity path:** targeted prose edits to `cp-skill-write/SKILL.md` Step 5 and `orient-before-writing.md`. Reversible in one commit; no tracked artifact format changes.

### 3. Fall back from delegation to in-writer self-orientation (or duplicate guard only)

If live use shows delegated reporters miss constraining notes, fail depth-2 launch reliably across harnesses, or deliver no better claims than in-writer title scans, drop delegated orientation from `cp-skill-write` Step 5 and keep either in-writer title-scan orientation or the cheap duplicate guard only. Mode separation (Path A vs. Path B) stands independently on its own mode-asymmetry warrant.

**Operativity path:** edit `cp-skill-write/SKILL.md` Step 5 (and remove `Task` if unneeded), delete or archive `orient-before-writing.md`, and align `cp-skill-connect/SKILL.md` and `AGENTS.md`.

### 4. Split `cp-skill-write` into separate skills

Replace the two internal paths in `cp-skill-write` with separate top-level skills—either `cp-skill-create` / `cp-skill-edit`, or create-only `cp-skill-write` plus expanded `cp-skill-revise` as developed in [lifecycle split for write and revise](./lifecycle-split-for-write-and-revise.md).

**Operativity path:** skill-set and manifest/caller migration across `cp-skill-write`, `cp-skill-revise`, `cp-skill-write-multistage`, `cp-skill-review`, `AGENTS.md`, and installed project stubs.

*(Rejected earlier and kept out of the live trial: storing raw orientation findings in `<stem>.brief.md`, which mixes advisory KB state into binding operator intent under ADR 092.)*

## Forces

- **Fresh framing versus launch overhead.** Delegation keeps opened candidate notes out of the drafting window and strips source prose from search framing, resting on [an insufficient summary precedes the source rather than replacing it](../../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md) for why reports carry verbatim decisive quotes. Whether delegation beats in-writer ~29 KB claim-title scanning in practice remains unmeasured.
- **Question-only versus candidate-thesis handoff.** In Case 5, the bare commission never named `rollback`, `replay`, `bookkeeping`, or `scheduler`, so concept queries reached the constraining notes only once those attributions appeared in a thesis sketch. Making the sketch mandatory adds a small pre-draft step and light anchoring risk; keeping it optional leaves question-only runs weaker on concept search.
- **In-context reuse versus cross-session staleness.** In-context reuse avoids repeat searches across iterative turns, while persisting orientation reports under `kb/workflow-state/` introduces staleness risk as the KB changes ([checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md)).
- **Harness execution topology.** Claude Code's `context: fork` + `Task` depth-2 behavior has not been verified via [Health check, Step 3](../../instructions/cp-skill-health-check/SKILL.md#step-3--check-delegation-agent-depth-and-isolation) from a forked writer; `agy` ignores `context: fork`/`allowed-tools` and delegates via `invoke_subagent(TypeName="research")`. If Claude Code blocks depth-2 spawning, Option 1 falls back to self-orientation unless the caller runs orientation first or `cp-skill-write` drops `context: fork`.
- **Skill activation boundary.** Case 5 drafted inline without loading `cp-skill-write`. Because autonomous skill activation from prose routing cues is weak ([skills are instructions plus routing and execution policy](../../theory/skills-are-instructions-plus-routing-and-execution-policy.md)), conversational extractions still depend on explicit invocation or the `AGENTS.md` cue firing.

## Free choices

- Whether a 3–5 bullet pre-draft thesis sketch becomes the default handoff or stays optional.
- Whether raw orientation reports stay strictly in context or write a gitignored file under `kb/workflow-state/data/current/orient/`.
- Reporter model selection and entry cap beyond concise prioritization.
- Which collections beyond `theory` and `reference` trigger orientation by default.

## Feasibility and commitment scope

All remaining choices edit only skill/instruction prose (`cp-skill-write/SKILL.md`, `orient-before-writing.md`) except Option 4, which changes the public skill boundary and is evaluated in [lifecycle split for write and revise](./lifecycle-split-for-write-and-revise.md). The shipped trial has low reversal cost because no tracked artifact schema or Python code depends on it.

## Adoption criteria (to promote the trial to an ADR or revise it)

- **Execution-topology check (separate from retrieval efficacy):** run [Health check, Step 3](../../instructions/cp-skill-health-check/SKILL.md#step-3--check-delegation-agent-depth-and-isolation) from a forked `cp-skill-write` invocation on Claude Code (and any other active `context: fork` harness) to verify whether depth-2 `Task` launches succeed or silently fall back to self-orientation.
- **Live-use / fresh-case retrieval evidence:** observe at least two real claim-bearing writes where an existing KB note constrains or narrows the planned claim; record whether delegated orientation surfaced it, whether a candidate-thesis sketch was needed, and whether delegation outperformed in-writer self-orientation. If reporters reliably miss or never beat self-orientation, choose Option 3.
- **Iterative-reuse and brief-boundary check:** confirm in live multi-turn use that writers reuse matching in-context reports until claim, scope, or key attributions shift, and never place raw orientation quotes or search traces into `<stem>.brief.md`.

---

Relevant Notes:

- [Lifecycle split for write and revise](./lifecycle-split-for-write-and-revise.md) — compares-with: successor proposal considering moving Path B out of `cp-skill-write` into `cp-skill-revise` with graph-neighborhood orientation
- [Connected incorporation mark and connect-report freshness](./connected-incorporation-mark-and-connect-report-freshness.md) — compares-with: companion proposal whose `connected:` mark and `commonplace-note-hash` shipped in `cc4ef8bce`, leaving only the recurring connect sweep open
- [Self-orientation for small KBs](./self-orientation-for-small-kbs.md) — compares-with: follow-on threshold rule making self-orientation the chosen route (not only a fallback) below ~100 notes
- [Deterministic write-context assembly](./deterministic-write-context-assembly.md) — compares-with: covers deterministic mode-aware assembly of fixed contracts while excluding semantic orientation
- [Recorded revision of write briefs](./recorded-revision-of-write-briefs.md) — compares-with: governs operator approval and recording when a lasting boundary ruling is promoted into a write brief
- [ADR 092: Write briefs are optional sidecars named by a validated pointer](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) — decided-by: keeps write briefs strictly as optional binding operator intent, ruling out storing raw orientation output there
- [Checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — rests-on: governs in-context reuse versus cross-session persistence staleness
- [An insufficient summary precedes the source rather than replacing it](../../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md) — rests-on: explains why orientation reports carry paths and verbatim decisive quotes rather than bare summaries
- [Skills are instructions plus routing and execution policy](../../theory/skills-are-instructions-plus-routing-and-execution-policy.md) — rests-on: governs autonomous activation limits and when diverging execution policy justifies separate skills
- [Write](../../instructions/cp-skill-write/SKILL.md) — procedure: carries the shipped trial of Path A/B and Step 5 orientation
- [Orient before writing](../../instructions/orient-before-writing.md) — procedure: the shipped read-only reporter instruction
- [Connect](../../instructions/cp-skill-connect/SKILL.md) — procedure: post-write graph placement whose write/connect boundary was aligned with the trial
- [Health check, Step 3](../../instructions/cp-skill-health-check/SKILL.md#step-3--check-delegation-agent-depth-and-isolation) — procedure: verifies caller-depth worker launch capacity and isolation for the execution-topology check
