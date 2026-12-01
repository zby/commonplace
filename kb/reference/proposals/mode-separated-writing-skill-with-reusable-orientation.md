---
description: "Proposal: separate cp-skill-write into distinct new-write and edit paths, feed orientation a structured writer-assembled handoff, reuse in-context orientation reports, and keep raw reports out of write briefs"
type: reference/types/design-proposal.md
tags: [context-engineering]
---

# Mode-separated writing skill with reusable orientation

[`cp-skill-write`](../../instructions/cp-skill-write/SKILL.md) currently serves two materially different jobs—creating a new document from scratch and editing an existing document—through inline conditionals spread across Steps 1, 4, 5, 6, and 7. [Delegated pre-write orientation](./delegated-pre-write-orientation.md) proposes adding a reporter agent to Step 5 so new claims see constraining KB notes before drafting. Adding orientation onto the interleaved skill exposes four operational gaps: routine edits do not need the same orientation path as new writes; `cp-skill-write` runs under `context: fork` without a sub-agent tool, so internal delegation requires depth-2 nesting; repeated edits on one note would re-commission orientation unless an in-context report can be reused; and passing raw source prose to the reporter breaks the fresh framing that delegation is meant to buy.

This proposal structures `cp-skill-write` around separate **new-write** and **edit** paths, defines a compact structured handoff for the orienting reporter, reuses an orientation report already present in context (rerunning only on a claim or scope shift), and keeps raw orientation reports transient rather than storing them in [write briefs](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md).

The intended outcome is a writing skill where new claims get oriented once per settled scope with low handoff loss, iterative edits avoid redundant orientation calls, callers can orient before invoking a forked write skill, and write briefs retain their narrow authority as binding operator intent. The explanatory conjecture is that separating the two modes removes branching friction, that a structured claim-and-premises handoff gives the reporter concrete attributions to challenge without leaking source vocabulary, and that explicit context reuse plus scope-shift invalidation prevents both repeat orientation cost and stale reliance.

## Current state (as of 2026-12-01)

- [`cp-skill-write`](../../instructions/cp-skill-write/SKILL.md) mixes new-write and edit branches across Steps 1, 4, 5, 6, and 7. It declares `context: fork` and `allowed-tools: Read, Write, Grep, Glob, Bash, Skill`—it has no `Task` tool. Step 4 resolves audience, governing question/claim, reader update, and distinguishing scope from the user request and any sibling write brief. Step 5 runs only a title-term near-duplicate check plus a backlinks check in edit mode.
- [`cp-skill-write-multistage`](../../instructions/cp-skill-write-multistage/SKILL.md) already separates its procedure into Part A (rewrite an existing note) and Part B (write a new artifact), and includes `Task` in `allowed-tools`.
- [ADR 092](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) defines the write brief (`<stem>.brief.md`, `type: types/write-brief.md`) as an optional sibling sidecar holding binding operator intent (`Intent`, `Must keep`, `Must exclude`, `Reserved decisions`), validated bidirectionally by `commonplace-validate`. Notes whose commission is carried by their title and opening have no brief.
- [`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md) also declares `context: fork` with no `Task` tool. It stores gitignored, regenerable reports under `kb/workflow-state/data/current/connect/<collection>/` and uses a full claim-title scan (`rg -N --no-filename -m1 '^# (.*)' -r '$1'`), which currently measures 28.9 KB over `kb/theory/` (458 titles) and 12.6 KB over `kb/reference/` (267 titles).
- [Delegated pre-write orientation](./delegated-pre-write-orientation.md) is a live, unadopted proposal that adds a reporter step to `cp-skill-write` Step 5. It does not specify how a forked `cp-skill-write` delegates without nested sub-agent spawning, what structured handoff replaces raw source text, when an agent iterating on one note skips re-orienting, where raw reports live across turns, or how the writer handles a finding that conflicts with the user's commission.
- [Deterministic write-context assembly](./deterministic-write-context-assembly.md) is a live proposal covering the deterministic inputs (collection, type, mode, brief) while leaving semantic discovery out of the assembler. This proposal governs the writing skill's mode split and its semantic orientation boundary.

## Options

### 1. Keep an interleaved `cp-skill-write` with per-run orientation

Adopt [delegated pre-write orientation](./delegated-pre-write-orientation.md) directly inside Step 5 of the existing skill without splitting modes, defining a handoff packet, or adding context-reuse rules.

**Operativity path:** an edit to `cp-skill-write` Step 5 plus a reporter instruction, consumed by every writer invocation. Requires adding sub-agent delegation inside a `context: fork` skill (or dropping `context: fork`). Leaves iterative re-orientation cost, source-text leakage into the reporter, and conflict-with-commission handling unspecified.

### 2. Two explicit paths inside `cp-skill-write` with context-reused orientation (recommended)

Restructure `cp-skill-write` into two linear paths after Step 1 determines the mode, sharing Universal Mechanics, the Step 7 source guard, and Step 9 validation:

- **Path A — New document:** resolve collection, type, and target → resolve the commission (Step 4) → check whether an orientation report covering the current claim and scope is already in context; if not, orient for qualifying new claims → draft → guard named source dependencies → save → validate → suggest `cp-skill-connect`.
- **Path B — Edit existing document:** read incumbent and any declared `brief:` → resolve the requested delta against the brief and incumbent → run a backlinks lookup → skip orientation for local or claim-preserving edits; orient only when the edit introduces a new substantive claim or shifts scope, reusing any matching in-context report → draft while preserving untouched frontmatter and links and removing `user-verified` on substantive edits → run the delta source guard → save → validate.

Add four binding interface rules for orientation:

1. **Reuse before commissioning.** If an orientation report covering the current claim and scope is already present in loaded context (including one supplied by a parent session before invoking `cp-skill-write`), consume it and do not launch a new orienting run. Rerun orientation only when the claim or scope materially shifts.
2. **Writer-assembled structured handoff.** Do not require the user to fill out a rigid form. Instead, when orientation is needed, the writer (or calling parent) passes a compact four-part handoff: (a) governing question or target claim, (b) scope and explicit exclusions, (c) key premises and attributions the draft would make, and (d) kind of move (new theory claim, operational rule, source extraction, or narrowing). Omit raw source prose and keyword lists so the reporter decomposes concepts in a fresh frame and scans the full claim-title surface alongside concept searches.
3. **Conflict-with-commission boundary.** Distinguish two outcomes when a report surfaces a relevant note: when the note narrows or qualifies the claim *within* the settled commission, incorporate the constraint and cite the note; when the note directly contradicts the user's stated claim or already covers the commissioned contribution, stop and ask the operator before amending the commission or converting a new write into an edit.
4. **Transient reports, durable rulings.** Keep the raw orientation report transient—in conversation context, or as a gitignored, regenerable file under `kb/workflow-state/data/current/orient/` if it must span invocations. Do not store orientation reports or quotes in `<stem>.brief.md`. Promote only operator-agreed lasting boundary rulings (e.g., an exclusion a later editor could not infer from the finished note) into the brief's `## Must exclude` or `## Must keep`—a reporter finding alone does not authorize amending a brief—and record the constraining notes themselves as ordinary validated links in the finished artifact.

**Operativity path:** a structural revision of `cp-skill-write` plus the orientation reporter instruction (or pre-write mode of `cp-skill-connect`). Writers consume the two-path flow whenever `cp-skill-write` loads. A parent session can run orientation first and hand the report into a forked `cp-skill-write` without needing nested sub-agent spawning; direct invocation inside a harness that supports nested sub-agents can orient on demand. Reversal restores the single-path skill and deletes the reporter instruction; no authored KB artifact schema changes.

### 3. Split into separate `cp-skill-create` and `cp-skill-edit` skills

Apply the same orientation handoff, reuse rule, conflict boundary, and transient storage as Option 2, but expose new-write and edit as two top-level skills instead of two paths inside `cp-skill-write`.

**Operativity path:** replace or deprecate `cp-skill-write` with two skills (projected into installed projects through the package skill surface) and update references across `AGENTS.md`, `cp-skill-write-multistage`, and collection docs. Each skill can declare distinct frontmatter—for example, `cp-skill-create` could omit `context: fork` or declare `Task` while `cp-skill-edit` stays forked and tool-light. Reversal requires restoring the unified skill name and updating callers and skill stubs across consuming projects.

### 4. Store orientation findings in the write brief (`<stem>.brief.md`)

Persist orientation findings (paths, quotes, and bearings) inside a dedicated section of `<stem>.brief.md` so later sessions do not re-run orientation.

**Operativity path:** amend [ADR 092](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) and the `write-brief` type spec and schema to add an orientation section, and have `cp-skill-write` write and read it. Consumed by every skill and command that loads `<stem>.brief.md` (`cp-skill-write`, `cp-skill-write-multistage`, `commonplace-revise`).

This option carries three structural costs: it mixes advisory KB state into a file whose authority is binding operator intent; it pressures ordinary notes that need no brief into creating one; and it retains unvalidated copies of neighbor notes that drift as the KB evolves, duplicating what the note's own validated links already carry.

## Forces

- **Mode asymmetry.** New writes resolve target identity, establish a commission from scratch, guard duplicates, and orient against the KB. Edits start from an incumbent artifact, its existing links, and any `brief:`, and need backlinks protection and unchanged-passage preservation. Interleaving both branches hides which steps apply to edits and encourages either over-running orientation on minor edits or skipping it on scope-shifting edits.
- **Nested delegation under `context: fork`.** `cp-skill-write` runs as a forked skill without `Task`. Requiring internal sub-agent spawning assumes depth-2 delegation across harnesses. Letting `cp-skill-write` accept an orientation report already in context enables a clean parent-first topology (parent runs orientation → passes report to forked `cp-skill-write` → parent runs `cp-skill-connect` afterwards) while still allowing internal delegation where harnesses permit it.
- **Iteration cost versus staleness.** An agent revising a draft over several turns within one settled claim wastes tokens and latency if every write call re-orients. Conversely, reusing an orientation report after the claim or scope changes reproduces the original Case 5 miss, where pre-narrowing searches were never rerun. Reusing within a settled scope and invalidating on claim/scope change balances both, resting on [checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md).
- **Brief authority versus search cache.** Under [ADR 092](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md), `<stem>.brief.md` is binding intent, not a cache of KB state. Keeping raw orientation reports transient (context or `kb/workflow-state/`) and promoting only non-obvious boundary rulings into `## Must exclude` / `## Must keep` preserves brief integrity and avoids stale sidecar prose.
- **Caller friction versus reporter precision.** Demanding a multi-field commission from a human user slows routine writing, and user-supplied keywords inherit source vocabulary. Having the writer synthesize a compact four-part handoff from Step 4 (and optionally a 3–5 bullet pre-draft thesis sketch) gives the reporter concrete premises and attributions to test without burdening the user or pasting source prose.
- **Conflict authority.** Marking the report "advisory with no binding force" leaves writers torn between silently mutating the user's commission and ignoring a contradicting note. Separating *narrowing within commission* from *contradiction/coverage escalation* aligns orientation with Step 4's rule that current user direction prevails until amended.
- **Skill surface economy.** Commonplace already exposes `cp-skill-write`, `cp-skill-write-multistage`, `cp-skill-revise`, and `cp-skill-connect`. Because [skills are instructions plus routing and execution policy](../../theory/skills-are-instructions-plus-routing-and-execution-policy.md), differing prose steps alone do not justify a second skill name. Splitting `cp-skill-write` into two top-level skills (Option 3) adds routing surface and migration cost across installed projects; it earns that cost only when the invocation itself must select incompatible tool permissions or context isolation (`context: fork` / `Task`).

## Free choices

- **Question-only versus candidate-thesis handoff.** Whether orientation runs immediately after Step 4 (seeing only the governing question, scope, and exclusions) or after a 3–5 bullet pre-draft thesis sketch (seeing concrete proposed attributions before prose is written).
- **Cross-session persistence.** Whether raw orientation reports stay strictly in conversation context or also write a gitignored, regenerable file under `kb/workflow-state/data/current/orient/<collection>/<target>.orient.md` stamped with scope and commit.
- **Internal paths versus separate skills.** Starting with Option 2 keeps the door open to Option 3 later if frontmatter divergence (`context: fork` / `Task`) proves necessary across harnesses.
- **Exact trigger boundary for edit-mode orientation.** Which edit cues count as a claim or scope shift (e.g., adding a new section claim, changing the title/thesis, or reversing an attribution) versus a local edit that skips orientation.

## Feasibility and commitment scope

Option 2 changes only skill prose in `cp-skill-write` and adds at most one reporter instruction (or a pre-write mode of `cp-skill-connect`). No Python code, schema, validator rule, or tracked artifact format changes, so adoption is a reversible trial. Its main unresolved dependency is shared with [delegated pre-write orientation](./delegated-pre-write-orientation.md): retrieval efficacy of the reporter has not yet been demonstrated experimentally. A secondary feasibility check is harness behavior for caller-supplied orientation versus internal delegation under `context: fork`.

Option 3 has wider commitment scope because renaming or splitting a shipped skill affects user invocations, skill stubs in installed projects, and cross-references across instructions. Option 4 would require amending ADR 092 and the `write-brief` validator schema, which is harder to unwind once briefs accumulate orientation prose.

## Adoption criteria

- **Retrieval probe (prerequisite, refining the base proposal's probe).** On the Case 5 checkout (`785ffc64a`), run fresh reporters with tools using the full claim-title scan plus concept search, **without** pasting the lead article's prose. Compare a question-only handoff against a candidate-thesis handoff (3–5 bullet attributions). Require reliable surfacing of the constraining architecture notes before shipping orientation into `cp-skill-write`.
- **Execution-topology check (separate from retrieval efficacy).** Follow [Health check, Step 3](../../instructions/cp-skill-health-check/SKILL.md#step-3--check-delegation-agent-depth-and-isolation) from the proposed caller depth on active harnesses—not merely from a parent session or `allowed-tools` declarations—to verify whether a forked `cp-skill-write` can launch an orienting sub-agent directly or whether the caller-first pattern (orient before calling `cp-skill-write`, passing the report in context) must be the default route. Passing this check establishes only launch capacity and isolation, not retrieval efficacy. If incompatible execution policy is required between new-write and edit, reconsider Option 3.
- **Iterative-reuse check.** Confirm over a multi-turn write/edit session on one note that `cp-skill-write` reuses an in-context orientation report without re-commissioning it while the claim holds, and reruns orientation once the user narrows or shifts the claim.
- **Brief boundary check.** Confirm that adopting the revised skill does not add raw orientation quotes or search traces to `<stem>.brief.md`, and that only lasting boundary rulings enter `## Must keep` / `## Must exclude`.

---

Relevant Notes:

- [Delegated pre-write orientation](./delegated-pre-write-orientation.md) — compares-with: base proposal introducing the orienting reporter; this proposal restructures `cp-skill-write` around it, adds context reuse and structured handoffs, and resolves its `context: fork` and commission-conflict gaps
- [Self-orientation for small KBs](./self-orientation-for-small-kbs.md) — compares-with: follow-on threshold rule for small KBs; under Option 2, the below-threshold branch sits cleanly inside Path A and scope-shifting Path B edits
- [Deterministic write-context assembly](./deterministic-write-context-assembly.md) — compares-with: covers deterministic mode-aware assembly of fixed contracts and notes the same new-write versus edit mode asymmetry, leaving semantic orientation outside the assembler
- [Recorded revision of write briefs](./recorded-revision-of-write-briefs.md) — compares-with: Option 2 says which orientation findings merit a lasting brief ruling; this peer governs who approves a brief amendment and how that decision is recorded
- [ADR 092: Write briefs are optional sidecars named by a validated pointer](../adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) — decided-by: fixes the write brief's scope as optional, binding operator intent, ruling against using it as an orientation cache
- [Checking retained results trades cost against reliance risk](../../theory/checking-retained-results-trades-cost-against-reliance-risk.md) — rests-on: governs why in-context reuse within a settled scope saves work while cross-session persistence in briefs risks stale reliance
- [An insufficient summary precedes the source rather than replacing it](../../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md) — rests-on: explains why transient orientation reports carry paths and verbatim decisive quotes rather than bare summaries
- [An author should fix what the executor can't determine, not what it will](../../theory/fix-what-the-executor-cant-determine-not-what-it-will.md) — rests-on: grounds keeping caller inputs light and leaving concept decomposition and search routes to the orienting reporter
- [Skills are instructions plus routing and execution policy](../../theory/skills-are-instructions-plus-routing-and-execution-policy.md) — rests-on: establishes when Options 2 and 3 diverge—split skills when invocation-level permissions or isolation differ, not merely prose steps
- [Write](../../instructions/cp-skill-write/SKILL.md) — procedure: the skill whose interleaved new-write and edit steps Option 2 separates
- [Multistage write](../../instructions/cp-skill-write-multistage/SKILL.md) — procedure: existing precedent for splitting edit/rewrite (Part A) from new writes (Part B) inside one writing skill
- [Connect](../../instructions/cp-skill-connect/SKILL.md) — procedure: supplies the full claim-title recall surface and the gitignored `kb/workflow-state/data/current/` report pattern
- [Health check, Step 3](../../instructions/cp-skill-health-check/SKILL.md#step-3--check-delegation-agent-depth-and-isolation) — procedure: tests worker launch capacity and fresh-context isolation at the proposed caller's depth for the execution-topology check
