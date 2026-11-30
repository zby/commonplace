# Revision stops, publication holds, and worker failures through 2026-11-30

This inventory supports review of when Commonplace hands work back to the
operator and what happened afterward. The input was the local active v2
revision and rewrite records whose starts preceded 2026-11-30 14:20:34 UTC.
The checkout examined was `4cb61d34b`. Run identifiers below are UTC start
stamps. The inventory joins plans, reports, continuations, kept answers,
episode records, call ledgers, and publication records. Statuses such as
`overtaken` come from the read-only decisions listing and depend on the text
in the checkout at inspection.

| Evidence | Revise | Rewrite |
|---|---:|---:|
| Started runs | 11 | 1 |
| Revise reports | 10 | — |
| Plans that stop before editing | 3 | — |
| Recorded operator rulings on those stops | 0 | — |
| Held candidates | 1 | 1 |
| Held candidates with added validation warnings | 1 | 0 |
| Publications | 3 | 1 |
| Publications with operator-revised text | 0 | 1 |

Eight revision reports say `needs-continuation` and two say `completed`.
One revision lacks a terminal report. All ten reports have empty `stopped`
and `conflict` fields. An assessment stop is a proposal by a worker.
An overtaken proposal is an unanswered proposal whose target text changed
or disappeared. The listing gives it no operator reason or resolution.

## Every plan stop and its disposition

### Base model competences · 20261124T131431Z

Target was `kb/theory/base-llm-competences-for-autonomous-selection-based-learning.md`.
The assessor saw two reasons to stop. The Harness Evolution illustration
could mean a floor on the model running the learning loop, or a floor on
the model executing tasks. A separate frontier proposer diagnosed failures
and proposed changes in the study. The weaker task executors furnish
evidence about the second floor. The linked ingest retained no quotations.
The role report identified the below-floor sentence in
`kb/articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md`
as dependent on the disputed illustration.

The other defects reached nearly every paragraph. The claim of
irreducibility exceeded the cited relocation argument and conflicted with
the note's own scope. The independence claim was stated as fact from a
hypothetical example. Criterion revision changes the commitments it was
said to apply. Relevance routing involves semantic judgment. The threshold
for clearing a competence could mean some ability or reliable performance
on novel failures. The assessment also offered two optional choices about
moving the bootstrap method and revisiting title strength.

The plan contained zero passes. The assessor proposed a source-grounded
rewrite with a commission covering the dependent article's sentence,
followed by a quick pass for the deferred readability, glossary and
description findings. The episode records the choices as a rewrite, a
narrower plan, or ending the work. The stop answer remained pending and
was never kept. The listing shows `overtaken`, with empty reason and
resolution. Commit `306af6ec8` later qualified the theory note and aligned
the article with the conditional claim. This commit is evidence of changed
text. The run carries no recorded operator ruling on the proposed route.

### Bloat in agent-produced systems · 20261125T052330Z

Target was `kb/notes/how-do-we-fight-bloat-in-agent-produced-systems.md`.
The assessor read “Commonplace currently counters bloat with five partial
mechanisms” as either five operating practices or five principles the KB
holds. The readings imply different answers to whether the query can
retire. The value-gate bullet concedes a missing gate. The retirement
bullet promises an operative path whose triggers are still open. The
scaffolding source gives no retirement procedure.

The assessor proposed restructuring Current answer around practice,
theory and open problems. Six other issues were in the affected passages.
Two rewrite experiments were conflated. Additive changes were called
empirical without a record. Anchoring from recursive exposure was stated
as fact. Content preservation and transfer from a length penalty to
prompt-time brevity pressure were unsupported. A log conjecture needed
a location and the documentation sweep count was ambiguous. The role
report found no dependents. The proposed route was a multistage commission
followed by re-review and scoped fixes for terminology and readability.
The plan contained zero passes.

The episode records a narrower operator disposition. The operator clarified
that Current answer gives recommendations and agreed to replace the lead.
The session edited it by hand to “Our current answer is to follow five
principles”. A later approved source check applied local corrections to
C2–C5 and C7. The final follow-up revised the first Unsettled bullet, left
the conjecture and note where they were, and did no further prose polish.
The episode records warning-free validation and no fresh review. The
tracked diff in `34ad7469c` contains the revised lead and local changes.
No rewrite run or kept stop answer exists for this note. The listing
shows `overtaken`, with empty reason and resolution. The episode preserves
the operator's reason and the narrower work that actually happened.

### Statelessness and learning · 20261130T000942Z

Target was `kb/work/agent-statelessness-makes-routing-architectural-not-learned.md`.
The assessor found an ambiguous unit of explanation. If “the agent” is a
fresh model call, it still benefits from a previous lookup through the
search service, which undermines the title. If “the agent” includes that
service, the title follows from the boundary definition. The assessor
proposed rewriting around the mechanism: one component records the
outcome and another uses that record on the next task. The commission
would settle the unit, change the thesis, and add scope and links.
The role report found no live dependents. Operator questions included the
stale filename and whether the draft merits retention if only a
definitional claim survives. Title-only repair would leave the body's
boundary unsettled.

The plan contains zero passes and the operator item remains `pending`.
The live target still matches the start text for purposes of the decision
listing. No kept answer supplies a reason, resolution, or revisit
condition. The assessment gives its questions under “Stale qualifications
and claim questions for the operator”. The continuation detector expects
the heading “Claim questions for the operator”, so this run lists only
the plan stop even though the assessment poses additional questions.

## Warning holds and revised publication

### Base model competences revision · 20261124T131404Z

Four `fix-strategy-taxonomy` entries reached a candidate: undefined terms,
marginal-value redundancy, misleading link text, and description
discrimination. That last entry expanded the 166-character description
to 296 characters. The run held the combined candidate with a new schema
warning that the description should be at most 250 characters. The
episode records no manual edit and asks for a decision on the candidate
and its description. It separately asks the operator about the proposer
and executor evidence and the dependent article.

The candidate hash begins `2604746e800a` and the start hash
`2995eb9053be`. There is no publication record for this hold. The
decisions listing shows `overtaken` after the note changed. The sibling
stop run started from the same hash and took a different route. The first
assessment considered the core defects repairable with small local
corrections and scoped its passes away from them. The second judged the
dependent article and cumulative scope of the claim changes sufficient
to defer all passes. These are two assessor judgments over matching start
text.

### Archive reading rewrite · 20261130T134902Z

The disposition concerns
`kb/notes/can-an-agent-read-an-archive-larger-than-its-context-window.md`.
The earlier revision at `20261130T131003Z` planned zero passes and handed
three questions back. The rewrite then delivered a counterexample about
information that must cross a cut between independently processed
documents. The review judged the candidate `warn`. The cited sources
allow approximation as an option but gave no support for the candidate's
claim that approximation uses less state in this example. The review
suggested limiting the scope sentence to what the exact-input bound
establishes. The candidate itself added zero validation warnings. Rewrite
holds for operator publication even in that case.

The operator published revised text at 14:08:45 UTC. A byte comparison
of the retained `final.md` and `publications/1.md` gives exactly two
changed lines. The two replacement passages were:

- “Fix the question before mapping” became “Name the particular claim
  before mapping”. The option still allows accepting a stated error rate.
- “Approximate or probabilistic schemes, or a known distribution of
  documents, can use less state” became “This argument does not establish
  how much state is needed when errors are allowed.” The preceding
  qualification that the bound is for exact answers on every input stayed.

The second change addresses the review warning. The first makes the
question-narrowing option concrete. The record names the operator and
sets `revised: true`. It records no separate reason or resolution.
`revised.md` and `publications/1.md` have identical SHA-256
`716cca4cd76e9345f76cfd3400ea8adb61a07dd6d9db28bc0a54f378d04df22f`.
The reviewed `final.md` has SHA-256
`7c5e8a1cd482adb981c8ad4e85c4e12d2c2e8d9d76943aba38925ba2def74f49`.
The review targets the latter. No second candidate review is present.
The rewrite worker and reviewer both delivered on their first launch.

## Claim questions and work that did not run

Seven continuations carry a `claim-questions` item. All seven assessments
pose substantive questions. The implementation creates this item by
checking for nonempty text other than “None” under the expected heading.
Its stock wording or presence does not measure severity. The statelessness
assessment supplies an eighth set under a different heading.

| Full run | Questions and consequence |
|---|---|
| Base-model competences `20261124T131404Z` | Six proposed claim repairs include clarifying which model a competence floor applies to, qualifying irreducibility and independence, and settling criterion revision, relevance judgment and the threshold. The assessor preserved a scope for four mechanical or wording fixes. |
| Base-model competences `20261124T131431Z` | Similar claim issues reach the argument and dependent article. The proposed rewrite displaces local passes. |
| Credit assignment `20261124T133328Z` | Whether links bound implicit coupling, whether one replay establishes cause, whether automated debugging is overstated, whether workarounds fail for the stated reason, whether to relocate the stale filename, and whether to pair remedies with properties. The grounding fix published first. |
| Note valuation `20261125T052020Z` | Which valuation lenses operate, attribution of structural proxies, how clutter causes harm, what admission signals can see, what actually gates acceptance, whether standing queries belong in notes, and whether to add the learning-value quality bar. The assessor scoped all seven away from its passes. |
| Bloat `20261125T052330Z` | Current practice versus recommendations and the six evidence and placement questions above. The operator subsequently took up a subset by hand. |
| Statelessness `20261130T000942Z` | The agent boundary, the record-and-use thesis, and whether to keep or rename the draft. The plan stop contains the routing information. |
| Archive reading `20261130T131003Z` | Whether token fit suffices, what descriptions reveal about relevance, and whether 100-token summaries are assumed fixed. The assessor scoped away the affected passages and found no other eligible edits. |
| Splitting multi-claim documents `20261130T131532Z` | Readers can need different units, and the note could address the stronger one-idea-per-note position. The suggested local repair distinguishes section links for citation from separate records for independent changes. The episode says the adjacent-link warning was also left alone. |

There were zero pass states of `skipped` and zero `interactive-entry`
continuations. In the implementation these fields capture passes that
require a session or edits to other files. The observed patterns were
empty plans and queued direct passes. In credit assignment and note
valuation, `abstractions` reached `waiting` for operator answers and
`readability-and-flow` remained `pending` behind it. The latter is a
direct pass, so its place in the continuation describes sequencing.

The credit-assignment operator approved replacing “accretion plateau” in
the phrase about accelerating store bloat at 04:52:24 UTC on November 25.
The answer carried neither reason nor resolution. Sibling answers-mode run
`20261125T045238Z` published the approved wording automatically. The
first publication in `20261124T133328Z` was the earlier grounding fix.

The note-valuation operator rejected the proposal on “propagate value
from them down through answering notes and their subroutines” at
07:45 UTC on November 25. The kept reason reads “The operator preferred
the more direct alternative: reuse of answers to sub-questions.”
The operator approved replacing “demand-root coverage” with
“root-question coverage” at 07:47:51 UTC. That answer has no reason and
neither item has a resolution field. The episode records manual
implementation of the agreed wording. The direct readability plan then
published in `20261125T080149Z`.

## Worker and controller outcomes

Across the included revisions, call ledgers record 183 deliveries and one
attempt still labelled `running`. No attempt records a worker-authored
problem and no terminal revision report records a worker stop or write
conflict. The rewrite has two deliveries and an accepted first candidate.
Its accepted `warn` review is a judgment about the candidate.

Twenty-two controller validation rejections occurred in revision review
stages. A delivery can still fail the output contract. These are log
events, so two consumers of the same input can record the same defect.
The rejection events cluster as follows:

| Run | Rejected deliveries | Validation cause |
|---|---:|---|
| Base-model competences `20261124T131404Z` | 5 | Four review, role and synthesis titles of 101–111 characters exceeded 100. The complexity bundle also omitted `outcome` on connection inflation and framework decoration. |
| Base-model competences `20261124T131431Z` | 4 | Composition friction, premise decomposition, role, and compression synthesis repeat the four title rejection keys from the sibling run. |
| Credit assignment `20261124T133328Z` | 4 | The same four stages exceeded the title limit, by 6, 13, 6 and 16 characters respectively. |
| Note valuation `20261125T052020Z` | 3 | Missing `outcome` in complexity, compound-bullet and note-type outputs. Four connection-inflation finding levels also failed the `info` expectation. |
| Statelessness `20261130T000942Z` | 6 | Missing `outcome` in undefined terms and collection review. Four overlength review, role and synthesis titles. |

The totals are 16 title rejection events and six events with missing
`outcome`, including one that also had illegal finding levels. The four
duplicated title keys count twice in the event total. Each of these five
revision runs reached assessment and produced a report.

The credit-assignment fixed-plan run `20261125T050920Z` is the sole
missing terminal revise report in the cutoff. Its readability worker
wrote `candidate.md` and `result.md`, and its provider stdout records a
successful terminal result. The controller ledger still says `running`,
with empty finish timestamp, result and problem. The observation remains
`prepared`, without completed results. No publication or continuation
was recorded for that run. The surviving evidence shows the interruption
between worker output and controller acceptance. It does not identify the
cause of that interruption.
