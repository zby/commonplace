# Proposal: placement for the two retyped standing instructions (revised after Experiments 1–3)

> **Pointer added 2027-01-02:** untested and awaiting decision 1; see gap 1 in [gaps.md](../gaps.md).

**Status:** **Untested by Experiments 1–3.** Corrected against `kb/theory/COLLECTION.md:93-95`.

On 2026-12-31 the operator retyped two instructions across multiple sessions:
1. Limit caveats when fixing review findings (4 sessions).
2. Reread for flow after heavy edits (3 sessions).

## Correction: existing caveat rules in collection contracts

An earlier draft of this proposal claimed `kb/theory/` lacked a caveat-limiting rule. That was wrong:

- `kb/articles/COLLECTION.md` line 16: *"Do not use excessive defense-in-depth lawyer language… Put each material qualification beside the claim it limits, state it once, and move on."*
- `kb/theory/COLLECTION.md` lines 93–95: *"Don't defend against objections you've already closed."* and *"Admit real gaps instead of hedging around them. Precision means an agent can't misread the claim — it does not mean stacking qualifications against every conceivable pushback."*

**What this changes:** Having the rule in `COLLECTION.md` did **not** stop agents from stacking caveats when fixing review findings across four sessions on 2026-12-31. The gap is not absence from collection contracts; it is absence at the **fix surface** (`cp-skill-edit` and `fix-strategy-taxonomy.md`), or weak behavioral uptake of collection-level prose rules during iterative fixes.

## Audit of `kb/instructions/revise-note.md`

- **What it already says:** Steps 3–4 cover whole-note flow breaks, logical gaps, unsupported transitions, cohesion failures, and adding bridging sentences. It does **not** contain a rule limiting caveats when fixing review findings.
- **Routing gap:** No skill routes to `kb/instructions/revise-note.md`. Across `kb/instructions/` and `src/`, the only reference is `kb/instructions/simplification-passes/README.md:18`. Neither `cp-skill-edit`, `cp-skill-automated-revision`, nor `cp-skill-review` points to it.

## Proposed placements and exact sentences

### 1. Limit caveats when fixing review findings

- **Primary (interactive edits):** `kb/instructions/cp-skill-edit/SKILL.md`, `## Save and validate`:
  > When fixing a review finding, prefer reframing or scoping the claim cleanly over stacking defensive caveats; state each material limit once.
- **Secondary (structured finding fixes):** `kb/instructions/fix-warnings/fix-strategy-taxonomy.md`, under `## Steps` (after step 3):
  > Prefer reframing the claim or stating a material limit once over stacking defensive caveats that degrade readability.

### 2. Reread for flow after heavy edits

- **Primary:** `kb/instructions/cp-skill-edit/SKILL.md`, `## Save and validate`:
  > After heavy edits or restructuring, reread the whole argument in order for flow and cohesion, or follow [Revise Note](../revise-note.md).

## Strongest reason not to adopt

Both sentences are **untested**, and `kb/theory/COLLECTION.md:95` + `kb/articles/COLLECTION.md:16` already show that prose rules against caveat stacking fail to prevent it in practice. Adding them to `cp-skill-edit` adds standing context to every minor edit without evidence that moving the same advice from `COLLECTION.md` to `SKILL.md` changes agent behavior—and "prefer reframing" risks tempting an agent fixing a small warning to silently alter a settled claim's scope, violating `fix-strategy-taxonomy.md`'s `## Preserve` rule.
