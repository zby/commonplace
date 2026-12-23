# Round 20 review of the three-note set

Read in order:

1. `kb/theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md`
2. `kb/theory/avoiding-a-risk-can-keep-us-from-learning-whether-it-was-warranted.md`
3. `kb/theory/automated-implementers-add-unneeded-guards-when-only-omissions-are.md`

All three pass `commonplace-validate` (0 failures, 0 warnings). **No must-change items.** The split into three notes works cleanly: Note 1 sets out the cost of caution, Note 2 sets out why we fail to learn when caution was unneeded (and four ways to learn more), and Note 3 isolates why automated implementers specifically lean toward adding unrequested guards.

## Repetition across the three notes

No substantive repetition needs cutting.

- **Visibility asymmetry** appears briefly in Note 1 (line 20: "we usually see our failures and not what we missed") and Note 2 (line 9: "When harm is easy to see and the cost of caution is hard to trace"), and at paragraph length in Note 3 (line 27: post-acceptance tracing of missing guards vs. lock maintenance). Note 1 and Note 2 need their one-line bridges to stand alone. Note 3's paragraph is not a duplicate of Note 2 (the lock-maintenance example now lives only in Note 3), though it is a secondary claim—as Note 3 itself notes on line 39, refuting it wouldn't refute the main claim. Keep it or trim it to two sentences; **optional**.
- **Trying vs. adopting** (Note 1 line 31 vs. Note 2 line 65) and **recording accepted risks vs. stating tolerances** (Note 2 line 75 vs. Note 3 line 43) are complementary rather than redundant. No cut needed.

## Where a newcomer slows down

All items below are **optional** (none blocks review gates or promotion):

1. **Note 2, lines 59–61 (`Collect evidence while staying protected`)**
   - *Problem:* Line 61 packs four conditions into two sentences ("Every reader must report correctly before being served, and the check must change nothing for readers. The new file must be readable and equivalent, and the publisher must not have promised anyone the newest version.") without marking which job each pair does. A newcomer pauses to sort out why equivalence and promises matter to the inference.
   - *Suggested fix:* Name the two jobs explicitly: the first two conditions are needed for the *inference* (so "no switch" means "no failure"), and the last two are needed to *stay protected* (so switching on demand doesn't break a reader or a promise).

2. **Note 3, line 23 (`Why the choice leans one way`)**
   - *Problem:* "This is a directional case of a broader conjecture, that [qualities an acceptance check barely distinguishes gain little from it]" is an abrupt abstraction bump in an otherwise concrete note.
   - *Suggested fix:* State the concrete contrast first and attach the link to it—for example: "A check that can't tell simple code from over-guarded code won't [select for simplicity](./weakly-discriminated-qualities-tend-to-be-underselected.md). Here the bias is stronger: the check gives the agent a reason to add a guard whenever one might be expected."

3. **Note 3, line 37 (`What would count against it`)**
   - *Problem:* "To test the effect of a project's reviews, we'd change the reviews the agent is told about." A newcomer may wonder whether project reviews only act through upfront instructions rather than through iterating against review feedback.
   - *Suggested fix:* "...change the reviews the agent is told about or iterates against."

## Verification of Note 3 against source ingest and snapshot

Checked against `kb/sources/sean-goedecke-what-requirements-dont-you-have.ingest.md` and `kb/sources/.snapshots/sean-goedecke-what-requirements-dont-you-have.md` (`### Working with LLMs`, lines 37–41):

- **Verbatim quotes (line 31):** Both quotes match the ingest and the snapshot word-for-word (including the curly apostrophe in "it’s not uncommon...").
- **Account of Goedecke's explanation (line 33):** Accurate. The snapshot says frontier models "have all gone through the purifying flames of RLVR: like high-achieving schoolchildren, they are obsessed with satisfying the Grader. On top of that, they have very little business context compared to an experienced human. That often manifests as them catching correctness or consistency 'bugs' that are really just hypothetical unsatisfied requirements." Note 3's summary ("models trained to satisfy a grader, and knowing little about the business, treat hypothetical requirements as bugs") is faithful and does not overclaim.

## Inbound links to Note 3

All four inbound library links resolve and represent Note 3 accurately:

- `kb/tags/goal-prioritization-README.md:51` — accurate summary, well paired with Note 2 right below it.
- `kb/theory/aiming-for-zero-failures-ignores-what-caution-costs-us.md:69` — accurate description (`contrasts: explains why coding agents in particular may be too cautious`). Minor optional point: Note 3 links back with `exemplifies` (line 59); `contrasts` here is defensible as narrower-case vs. general claim, so no change required.
- `kb/theory/avoiding-a-risk-can-keep-us-from-learning-whether-it-was-warranted.md:106` — accurate and crisp.
- `kb/theory/context-isolation-for-focus-conflicts-with-global-prioritization.md:24,82` — links accurately. Minor optional nit on line 24 (outside this three-note set): it writes "tests reward a present guard but rarely penalize an unneeded one", whereas Note 3 frames it as penalizing a missing guard while not penalizing an unneeded one. Close enough not to mislead; leave unless touching that note anyway.
