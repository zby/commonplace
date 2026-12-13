# Field · How far does a reviewer’s proposed fix reach?

## F1 · A one-sentence fix can hide a change of meaning

Before choosing between two fixes to a contradiction, try replacing the disputed term with what it means in each passage. Then try the same substitutions in a note that relies on it. Would either fix still answer that note’s question?

In [the 16 November case](../../../../log.md#open-observations) (`ccf47e62df54`), the note defined fit in terms of warranted claims but denied that fit implied warrant. Two reports questioned this. The premise reviewer marked it local: remove the qualifier or narrow what the note claimed about fit. The assessor estimated one claim decision and one or two sentences, but **stopped** for that decision. The operator rejected the proposed alternatives. The [rewrite](../../../../theory/a-claims-test-record-does-not-determine-its-fit-in-a-working-theory.md) separated truth, tests survived and fit. In `429c64926` the [note on system use](../../../../theory/system-use-provides-evidence-of-theory-fit-not-an-independent-test.md) likewise distinguished what use shows about truth from what it adds to the test record. That was the chosen repair, not proof that no smaller one could work.

## F2 · Nine linked passages need not mean nine broken claims

In the [19 November runs](../../../../log.md#open-observations) (`20261119T135157Z`, `20261119T184215Z`), both assessments recommended a rewrite and named nine dependents. The operator rejected both rewrites. The [narrowed argument](../../../../theory/context-isolation-for-focus-conflicts-with-global-prioritization.md#scope) allows some priority decisions to stay local (`4f401bac2`).

Try the exception against each use. A locally usable spending limit could qualify [Architecture’s statement of why separate views are required](../../../../tags/architecture-README.md#runtime-boundaries). It doesn’t undo [logging as an example of separating the work](../../../../theory/traversal-improvements-should-be-deferred-via-logging-to-avoid-mid.md). That’s a reason to check the first reading, not a verdict that the summary is wrong.

**No new rule.** [Current revision instructions](../../../../instructions/simplification-passes/revise-an-article-or-note.md#steps) already distinguish rebuilding the argument from changing what a live dependent relies on. Either can require stopping. A boundary clarification that preserves both, absent another stop reason, goes to the operator as a claim question while useful edits elsewhere can proceed. The instructions don’t show how reliably reviewers make that distinction.

---

## Intake audit

At `4d85b5e2d`: `kb/log.md` lines 56 and 60. Local records (not tracked): under `kb/workflow-state/data/review/runs/v2/revise/kb/theory/`, find each run ID, then `artifact/{assessment,stop-answers}.md`. F1 uses the old filename starting `a-claims-warrant`; see `reviews/artifact/reviews/{38bcfc04*,d1a486e2*}/results/*/review.md`. The answer was recorded retrospectively. Git preserves the repair and renames (`429c64926`, `c5fdff741`, `a11dbcf9c`), not the reviewers’ reasoning.

Conflict: the log compresses both reports into “local”. Only the premise report used that classification. The friction report questioned the central claim’s scope. Conversely, F2’s second `role/artifact/reviews/*/results/*/review.md` lists scope qualifiers as unused; the assessment considered a broader bundle of changes. Neither establishes nine invalidations. These are opposite risks, not two instances of the same error.

Skipped repeating 02/47 on diagnosis versus repair and 04 on preserving earlier successes. The useful addition is testing the specific inference each citing passage imports. Most effort went into reconciling three assessments with reports, decisions and edits. The term check entered the instructions in `98a6f6dce` (not yet live then); `1c4310baa` narrowed the stop trigger and `0428e644e` distinguished frozen records. No reruns.

Surprise: following an origin back to an open log item could suggest adding an existing check. One cheap addition to the guide: before recording a procedure gap, check whether the current instruction already covers it. No extra stage. Guide edits were outside scope; suggested route: Field F1 shared meanings, F2 exceptions and dependent claims.

**Later application question (withhold with key).** A reviewer proposes clarifying “ready” to mean parsed. One live note uses readiness to skip a required reconciliation check; another merely illustrates parsing. What would change your routing if the first note were a frozen historical record instead?

**Key.** Test parsed but unreconciled input. If the change removes a live guarantee, stop and name the affected use. The example alone doesn’t require that guarantee. Frozen history alone doesn’t trigger a stop; check separately for a change to the argument. Keep a local claim question out of prose passes.
