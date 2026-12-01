---
description: "Proposal: before drafting a new claim, cp-skill-write delegates to a reporter that returns quoted notes which constrain, contradict, narrow or already cover the claim"
type: reference/types/design-proposal.md
tags: [context-engineering]
---

# Delegated pre-write orientation

The ordinary writing skill searches the KB before drafting only to avoid duplicates. Link discovery runs afterwards, in `cp-skill-connect`. Linking after drafting cannot repair a claim built without knowledge the KB already holds: connect asks "what should this point to?", not "what should this say?". This proposal adds an orientation step between settling the commission and drafting. The writer delegates it to a reporter agent. The reporter's question is: **which existing notes constrain, contradict, narrow, or already cover the intended claim?** It searches the concepts the claim depends on rather than its title terms. It returns a short report with verbatim quotes, so the writer's context stays small. The step reruns when the commission's scope changes.

The design is sized for this KB, where every main collection holds hundreds of notes. A follow-on proposal, [self-orientation for small KBs](./self-orientation-for-small-kbs.md), covers KBs small enough for the writer to orient without a sub-agent.

The intended outcome is fewer claims that a later operator ruling must narrow because a note already in the KB said so. The explanatory conjecture is that such misses come from not reading the constraining notes, and that a reader searching the claim's dependency concepts reaches notes that a search in the source's vocabulary misses.

## Current state (as of 2026-12-01)

- [`cp-skill-write`](../../instructions/cp-skill-write/SKILL.md) Step 5 runs a title-term `rg` near-duplicate check over the target collection, plus links already loaded or named by the user. It explicitly assigns all other discovery (description scans, body search, tag traversal, link following) to [`cp-skill-connect`](../../instructions/cp-skill-connect/SKILL.md), which runs after drafting and writes a link-candidate report.
- History: until 2026-04-12 the skill said "Search first … Read the closest matches" before writing. Commit `7eb616d58` replaced that with reading destination `dir-index` files; `f90b92efe` (2026-06-06) dropped those reads for size (about 137 KB for the notes index) and left the title-term check. Both cuts cited cost and the write/connect boundary. Neither considered that pre-write search shapes the claim; the original text also framed search as duplicate avoidance and linking.
- **One observed case.** On 2026-11-24 an agent (Gemini 4 Neon) extracted a theory note from the lead article (commit `d7b028047`) that assigned loop functions such as rollback, replay and bookkeeping to the frozen LLM. Its only searches were a duplicate check in the article's own vocabulary (`accretion|chain rule|append-only|sub-symbolic|amortiz|capability floor|local patch` over `kb/theory/`) and a filename filter, both run before the operator narrowed the claim to "what competences the LLM needs". No search followed the narrowing. [Semantic work can be relocated but not eliminated](../../theory/semantic-work-can-be-relocated-but-not-eliminated.md) was among 24 hits (it matched "amortiz") but was never opened. [Scheduler–LLM separation exploits an error-correction asymmetry](../../theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md) matched nothing; it is linked from the `computational-model` tag head, which the agent did not read (it read four other tag heads for tagging). Queries on the claim's concepts reach both: `bookkeeping` finds both among 28 theory files, `scheduler` among 59. The operator ruled the competence list too broad because the harness can supply these functions; commit `872cf794e` rewrote the note (now `base-llm-competences-for-autonomous-selection-based-learning.md`).
- Replays of that commission (workshop `kb/work/replaying-operator-rulings/case-5-harness-offload-competences/`, KB inputs pinned at `785ffc64a`): fresh tool-free writers given the two notes produced full harness/model separation in 4 of 5 drafts across Opus and Sol; baseline writers did so in 0 of 5. A topic-specific component-attribution rule produced it in 10 of 10, but the operator rejected that rule as too specific for writing or theory instructions. The replays supplied the notes; they did not test whether any search procedure finds them.
- Collection scale, measured as description plus filename bytes over all `.md` files: `kb/theory` 466 files, about 111 KB; `kb/reference` 268, about 59 KB; `kb/instructions` 127, about 22 KB. A writer cannot scan these in full without crowding its drafting context.
- [Deterministic write-context assembly](./deterministic-write-context-assembly.md) is a live proposal that deliberately excludes source discovery and LLM judgment from the assembler. Orientation is exactly that excluded semantic step, so the two are complementary.

## Options

### 1. Keep the duplicate guard only

No change. **Operativity path:** none. Writers keep searching in title or source vocabulary; constraining notes reach the draft only when the user names them or connect's later report prompts a revision. Cheapest per write; leaves the observed failure in place.

### 2. Restore pre-write search in the writer

Reinstate a "search first, read the closest matches" step, reworded to ask the orientation question and search dependency concepts. **Operativity path:** an edit to `cp-skill-write` Step 5, consumed by every writer that loads the skill. Simple and reversible. At this KB's scale the writer either scans tens of KB of descriptions in its own context or falls back to a few targeted searches, which is where the live agent missed. It also keeps the search in the writer's own framing (see Forces).

### 3. Delegated orientation (recommended)

After the commission is settled, the writer delegates orientation to a reporter agent, giving it the commission and the intended claim. The reporter breaks the claim into the concepts it depends on, searches titles, descriptions, tag heads and bodies for them, and reads the candidates. It returns a short report. For each relevant note it gives the path, the decisive sentence quoted verbatim, and its bearing: constrains, contradicts, narrows, or covers. A "none found" report lists the queries run. The writer reads the report and opens one or two notes when the quote is not enough. The step reruns when the commission's scope changes.

**Operativity path:** an edit to `cp-skill-write` Step 5, plus either a reporter instruction or a pre-write mode of `cp-skill-connect`. The writer consumes the report as advisory input with no binding force. Reversal removes the step and the reporter instruction; no authored artifact depends on it.

## Forces

- **Delegation buys a fresh framing as well as context economy.** A writer orienting itself searches in its own vocabulary, which is the source's vocabulary, as in the observed case. A reporter starts from the commission and the claim, not from the source text.
- **Handoff loss.** A summary can drop the sentence that matters, so the report carries verbatim quotes and paths, and the writer can open the source. This rests on [an insufficient summary precedes the source rather than replacing it](../../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md): a report that cannot license a stop adds cost ahead of reading the note.
- **Applicability and cost.** Orientation targets new claims in `theory` and `reference`. Edits and settled local changes do not need it. It adds one agent per qualifying write.
- **Timing.** Orientation runs after the commission is settled, because its query is the claim. It must rerun after a narrowing; in the observed case the only searches preceded it.
- **Boundary with connect.** Connect keeps post-write graph placement. Orientation shapes the claim and does not produce links, though its findings can become link candidates.

## Free choices

- Whether the reporter is a pre-write mode of `cp-skill-connect` or a separate role.
- Report shape beyond path, quote and bearing, such as a cap on entries.
- Which collections and modes trigger orientation by default.
- Whether the reporter runs on the same model as the writer.

## Feasibility and commitment scope

The option uses existing tools: scoped `rg`, file reads and sub-agent delegation, which `cp-skill-connect` already uses. It changes skill text and adds at most one instruction. Adoption is a reversible trial, not an entrenched interface; no authored artifact or command depends on the report. The unresolved obstacle is retrieval: no evidence yet shows that a reporter finds the constraining notes when they are not supplied.

## Adoption criteria

- **Retrieval-only probe.** Run three to five fresh reporters with tools on a checkout pinned at `785ffc64a`, given the Case 5 commission and the pre-extraction lead article from the case materials. Count how many surface either of the two notes. If they miss as the live agent did, the reporter design must change before adoption.
- **Writer arm.** Give fresh writers the reporter's actual report and score harness/model separation as in the replays, against the supplied-notes and baseline results.
- All of this rests on one observed case. A second case where a pre-existing note would have changed a claim would strengthen the warrant; a probe in which reporters reliably miss would argue for Option 1 or a different retrieval method.

---

Relevant Notes:

- [Self-orientation for small KBs](./self-orientation-for-small-kbs.md) — extended-by: the follow-on that drops the sub-agent where the writer can scan the whole scope
- [Deterministic write-context assembly](./deterministic-write-context-assembly.md) — compares-with: covers the deterministic authoring inputs and explicitly leaves out the semantic discovery that this proposal adds
- [An insufficient summary precedes the source rather than replacing it](../../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md) — rests-on: why the report carries verbatim quotes and paths instead of summaries
- [Context isolation for focus conflicts with global prioritization](../../theory/context-isolation-for-focus-conflicts-with-global-prioritization.md) — see-also: the trade-off in moving orientation into an isolated reporter context
- [Write](../../instructions/cp-skill-write/SKILL.md) — procedure: the skill whose Step 5 the options change
- [Connect](../../instructions/cp-skill-connect/SKILL.md) — procedure: the post-write discovery step that keeps graph placement under every option
