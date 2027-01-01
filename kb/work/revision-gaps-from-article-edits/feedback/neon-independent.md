# Independent assessment: Neon (fresh Workjig worker)

Brief: [brief-neon.md](./brief-neon.md). Assessed `gaps.md` draft 1. Run: `kb/workflow-state/data/current/sub-worker/f5a973a453b548e2917d500abb72cf4b`. Status `checkout-changed`.

# Independent assessment of `gaps.md`

Checked `gaps.md` against the three `evidence/` files, `kb/articles/research-program.md`, `research-program-at-bcb3d43f3.md`, `research-program.brief.md`, `kb/articles/COLLECTION.md`, `cp-skill-edit/SKILL.md`, `decide-items.md`, `readability-and-flow.md`, and the four cited gates.

## 1. Audit of G1–G8

1. **G1** (`gaps.md` §G1; `operator-requests-from-traces.md`; `kb/articles/COLLECTION.md:12,42-52`).
   *Problem:* Overstates absence as cause. `riddle-and-suspense.md:19` already requires an in-order whole read on examples, `COLLECTION.md:12` requires transitions (omitted from `## Review`), and Astra loaded `reader-perspective-pass.md` at 10:36 yet still introduced later defects (`6a946d65d`, `f7563c9bb`, `a3f630088`).
   *Change:* Narrow G1 to adding transition and bounded-motivation checks to `COLLECTION.md` `## Review`; note that loading a reader prompt alone was insufficient.

2. **G2** (`gaps.md` §G2; `change-ledger.md` #5–7, #15, #17).
   *Problem:* Diagnosis holds, but citations conflate defects with fixes: `0b6f4230b` removed `7d8ba2c55`'s rebuttal and introduced the assertion fixed by `44a441d2b`; `f7563c9bb` repaired `20e5541ca`/`065d56aa0`; repair `b6b777b84` is omitted.
   *Change:* Fix introducing/repairing pairs and include `b6b777b84`.

3. **G3** (`gaps.md` §G3; `research-program-at-bcb3d43f3.md:67-69` vs `research-program.md:67-69`; `research-program.brief.md:13`).
   *Problem:* Text check confirms `6a946d65d` cut `e168235f9`'s signpost, but `gaps.md` misstates `88d01292a`—that commit updated the brief (`research-program.brief.md:13`). Real brief drift occurred in `b2f686f4d` (widened bet 1 to "a research system"; brief still says "Agents using fixed models").
   *Change:* Cite `b2f686f4d` instead of `88d01292a`; keep brief updates limited to lasting requirements (`cp-skill-edit/SKILL.md:20`).

4. **G4** (`gaps.md` §G4; `operator-requests-from-traces.md`; `decide-items.md`).
   *Problem:* Putting the caveat limit in `decide-items.md` misses all four sessions where the operator typed it (`commonplace-revise` never ran).
   *Change:* Put the caveat limit in `cp-skill-edit/SKILL.md` and `fix-strategy-taxonomy.md`.

5. **G5** (`gaps.md` §G5; `redundant-restatement.md:24`; `local-redundancy.md:22`; `marginal-value-redundancy.md:28`; `readability-and-flow.md:29-34`).
   *Problem:* Unobserved (`commonplace-revise` never ran). Conflates `readability-and-flow` (a pass) with gates, and overstates hostility: those three gates already allow one-sentence transitions and article exposition.
   *Change:* Mark speculative; defer modifying passes and redundancy gates until `commonplace-revise` is tested on articles.

6. **G6** (`gaps.md` §G6; `operator-requests-from-traces.md` `50c6eabac`, `065d56aa0`).
   *Problem:* Context-dependent pull quotes in `065d56aa0` were a quality error, not maximalism, leaving one instance (`50c6eabac`).
   *Change:* Drop G6.

7. **G7** (`gaps.md` §G7; `research-program.brief.md:22`; `procedure-coverage-map.md` §1).
   *Problem:* Overlooks that `research-program.brief.md:22` already states the research-program boundary, but reviewers never receive the brief.
   *Change:* Supply sibling briefs to reviewers (and add a reader/genre line to `write-brief.md`) before designing routing fields.

8. **G8** (`gaps.md` §G8): Nothing wrong with the diagnosis or "no automation" call; keep missing-idea checks as optional pre-publication feedback.

## 2. Missed gap

9. **Live-drafting gap and orphaned flow pass** (`README.md`; `operator-requests-from-traces.md`; `kb/instructions/revise-note.md`).
   *Problem:* All 21 commits used `cp-skill-edit` plus ad-hoc `friction`/`critique`; `commonplace-revise` and all 34 catalog gates never ran because claims were still shifting and edits were additive. Meanwhile `revise-note.md` already checks cross-section flow and adds bridges, but no skill routes to it.
   *Change:* Target live-drafting checks in `cp-skill-edit` and route interactive flow checks to `revise-note.md`, rather than extending unused settled-claim passes.

## 3. Strongest objection

10. **Authorial judgment dominated** (`gaps.md` "The operator's premise"; `change-ledger.md`; `operator-requests-from-traces.md`).
    *Problem:* Six commits (`0eea6adfe`, `20e5541ca`, `88d01292a`, `89bd887ea`, `b2f686f4d`, `7115d37df`) required new ideas, claim shifts, or external framing; two (`50c6eabac`, `065d56aa0`) hinged on formatting taste and length. Astra ran whole-text rereads with `reader-perspective-pass.md` loaded and still missed or undid reader needs. G2's check could have prevented ~4–6 self-inflicted repairs and G1 ~3–4 local gaps (if run), leaving the operator to raise over half the needs while risking new additive findings to filter.
    *Change:* Frame proposals as cutting repair churn, not replacing authorial framing or length judgment.

## 4. Proposal ranking

11. **Benefit vs machinery** (`gaps.md` G1–G8):
    1. **G2 + G4** (reread + caveat rule in `cp-skill-edit`): tiny edit, hits the active workflow and largest preventable churn.
    2. **G3** (check git provenance before cutting; brief-update prompt): low machinery, stops silent reversals.
    3. **G7 lightweight** (pass brief to reviewers): low-moderate machinery, fixes genre-blind critiques.
    4. **G1** (`COLLECTION.md` `## Review` after experiment 1): moderate machinery, needs a length bound.
    5. **G8** (pre-publication fresh-reader check): manual, costly if overused.
    6. **G5** (`readability-and-flow` + 3 gates): highest machinery, unobserved need.
    *Drop:* **G6** (one real case; risks timid edits and extra round-trips).

## 5. Top-ranked instruction

12. **File:** `kb/instructions/cp-skill-edit/SKILL.md`, `## Save and validate` (after "Draft the candidate before writing."):

> Before saving, reread each changed passage with its neighbouring paragraphs—and full flow after heavy edits—as a reader who has not seen this conversation. Check:
> - **No conversation residue:** no sentence rebuts an earlier draft or answers the operator instead of the reader.
> - **No false implications:** edits do not state a supposition as fact, assert a false parallel, or overstate a source.
> - **Clear referents and order:** pronouns, labels, and problem-before-solution order remain unambiguous.
> - **Readable fixes:** when resolving review findings, reframe the claim instead of stacking defensive caveats.
>
> Fix defects found before validating.

## 6. Operator's premise

13. **Premise check** (`gaps.md`; `operator-requests-from-traces.md`; `procedure-coverage-map.md` §4).
    *Supports:* Human readers repeatedly needed orientation, transitions, referents, missing steps, and short motivation cues (raised in 3 sessions; once undone).
    *Limits:* Narrow motivation drove only 2 of 21 commits—behind misleading implications (5), missing ideas (4), outside-reader orientation (4), and pacing (4)—and length limits killed the verbose signpost (`e168235f9` → `6a946d65d`).
    *Fails to test:* Agent-reader needs. One human editing one article (and judging one note at 08:31) never tests LLM readers; `position-and-proportion-set-what-a-reader-retains.md` notes human cue evidence does not generalize to LLMs.
    *Change:* Qualify article motivation by length and mark agent-reader transfer untested.

