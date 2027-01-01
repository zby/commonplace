# neon-1: outside-reader comparison of `0eea6adfe` and `9bd7a5f55`

Compared `kb/articles/research-program.md` at `0eea6adfe` and `9bd7a5f55` before reading any session traces or `evidence/` files, then checked the 43 gates in `kb/instructions/review-gates/`.

No prior Neon session logs on this article are available to this session (and `git log` back to `2026-12-26` shows no Neon commits on `kb/articles/research-program.md`).

## 1. Five changes that most help a human reader

1. **Connecting the two bets and naming what changes in a fixed-model system (opening).**
   - *What `0eea6adfe` failed to tell the reader:* Bet 1 claimed agents using a fixed model could direct inquiry without saying what in the system actually changes (work division, wiki organization, testing software). Bet 2 ("learning outside the model's weights could eventually matter more than further training") sat awkwardly beside the opening hypothetical ("Suppose we never trained another language model") without "Even if training continues...". And the text jumped straight to "Either bet could fail while the other holds" without ever stating why the two bets belong in the same research program.
   - *What `9bd7a5f55` fixes:* Names the non-weight parts agents can revise, scopes Bet 2 cleanly, and adds the reinforcement paragraph showing how written tests, autonomous reopening and rapid revision connect the two bets.

2. **Grounding *The Bitter Lesson* in knowledge organization and the human-attention bottleneck.**
   - *What `0eea6adfe` failed to tell the reader:* It assumed the reader knew what Sutton argues against (building human domain knowledge into systems for short-term gains). It stopped at "who writes the next entry?" without addressing the obvious follow-up: a sentence added to a wiki does nothing if humans still have to anticipate every link so the next agent finds it. And its closing line ("If a hundred agents produce a hundred reviews and a person still has to spot the important objection...") arrived with zero setup—the reader did not know what "reviews" meant or why a hundred agents were producing them.
   - *What `9bd7a5f55` fixes:* Summarizes Sutton's pattern, surfaces automated knowledge organization, grounds the review bottleneck in Commonplace's actual setup (one person, an unresolved frontier, parallel review agents reporting objections without editing), and gives a concrete progress measure ("more useful discoveries for the same human attention").

3. **Adding the program route and answering the "runs a million times" objection ("When might revising text beat further training?").**
   - *What `0eea6adfe` failed to tell the reader:* It argued that short-lived methods do not repay training ("too few uses remain"), which invites the immediate objection that a one-day test can still run a million times. It also omitted *programs* from the cost comparison even though section 3 had argued that "the program is part of what we know", and it did not open the section with the decision being weighed.
   - *What `9bd7a5f55` fixes:* Opens with the three-way choice, explicitly voices the million-uses objection, introduces the setup-cost vs. per-use-cost table (written instruction, model training, program), and bridges from single-method cost to what the team discovers with the resources saved.

4. **Separating "Discovering a new distinction" from "Finding a new use for a familiar distinction" ("Can agents improve their own research methods?").**
   - *What `0eea6adfe` failed to tell the reader:* It cited Javed & Sutton on *forming new concepts*, then offered only a story where an agent *reapplied a distinction humans had already written in the stool note*. An attentive reader spots the mismatch: reapplying an existing note does not answer the objection about discovering new concepts.
   - *What `9bd7a5f55` fixes:* Adds Sergey Levine's point about reconceptualizing earlier experience, splits the section into two explicit subsections, and adds the rehearsal-report regrouping story to show how wiki reorganization can surface a genuinely new distinction before returning to the booking-test reapplication.

5. **Anchoring the falsification criteria and making the three-team control unambiguous ("What would change our minds?").**
   - *What `0eea6adfe` failed to tell the reader:* "On autonomy" was abstract ("inquiry repeatedly stalls until a person questions the way the team is going about it"), leaving unclear where permitted human direction ("purposes, problems and objections") ends and bet-falsifying rescue begins. "On learning outside the weights" said all three teams "can write notes and programs during an investigation" without clarifying what the weights-only team loses between investigations, and compared text-only directly to weights-only rather than measuring each restricted team's drop from the unrestricted baseline.
   - *What `9bd7a5f55` fixes:* Anchors the autonomy boundary in the running example (giving agents the job of examining tests vs. supplying the insight about the missing warning), clarifies what the weights-only team cannot carry forward (reading new explanations or reusing new code), and states the baseline comparison clearly. (Adding the closing GitHub invitation and splitting out `research-programs-comparison.md` also helps external readers, though less centrally to the argument.)

*(Notable smaller change: adding two signpost sentences before the choir/stool story in "What do we gain by expressing discoveries in text?" so the reader knows the three gains to look for before reading the example.)*

## 2. Difficulties that remain in `9bd7a5f55`

1. **Hook vs. Bet 2 whiplash.** The opening sentence ("Suppose we never trained another language model") is a thought experiment for Bet 1, yet Bet 2 and the cost section rely heavily on "stronger starting models", "successive generations of stronger models", and model developers training on discoveries. It is logically consistent once traced, but a first-time reader has to mentally reset the premise between the hook and Bet 2.
2. **Heavy reliance on hypotheticals over current operation.** Almost every mechanism is carried by "suppose", "imagine", or "could". The only two concrete Commonplace episodes are the unpublished stool study (whose records do not say who invented the test) and the 21-local-repairs review (an autonomy failure). Outside readers still cannot tell what Commonplace's wiki and software actually do reliably today beyond parallel review agents.
3. **Unresolved scope gap in the 3-way cost table.** The text introduces programs with "For a check we can specify exactly", then uses the table to argue that training wins only at intermediate use counts. A sharp reader will ask: most research heuristics (spotting a misleading test, noticing an unstated assumption) *cannot* be specified as a deterministic program—for those, if they run a million times, the program route is unavailable, so the upper bound on training disappears.
4. **Ambiguous handicap and feasibility in the three-team test.** In "What would change our minds?", the weights-only team "can't read the team's new explanations or reuse its new code." Earlier the article argued that the scoring program *is* part of the test; blocking new code reuse could handicap the weights-only team's ability to evaluate or generate training signals, not just its text-retention channel. The passage also blurs an operational test Commonplace can run with a field-level thought experiment (Commonplace cannot train frontier models across successive generations).
5. **The choir/stool example is stretched thin.** Using one running example across five sections gives continuity, but by section 4.1 ("how promptly the assistant warns the choir... a singer still at home") it starts reading like an engineered toy domain rather than open-ended research, inviting doubt about whether the mechanism scales beyond simple checklist tasks.
6. **Fluid terminology for KB artifacts.** The text rotates through "entry", "wiki page", "note", "report", and "argument" without telling an outside reader what a Commonplace "note" actually is.

## 3. Existing review-gate coverage for the five changes

Checked all 43 gates in `kb/instructions/review-gates/` (accessibility, complexity, frontmatter, prose, semantic, sentence, structural):

| # | Change | Covered by existing gate? | Notes |
|---|---|---|---|
| 1 | Connecting the two bets + naming what changes in a fixed-model system | **Mostly no** | `semantic/underspecified-assertions` might catch the missing mechanism for what changes in a fixed-model system, and `semantic/internal-consistency` might catch the hook/Bet 2 tension. **No gate** checks whether two major claims in one piece are connected to each other (narrative unity / mutual reinforcement). |
| 2 | Grounding *The Bitter Lesson* in wiki organization + human-attention bottleneck | **Partially** | `accessibility/unidentified-references` covers explaining what Sutton argues against. `accessibility/undefined-terms` (loosely) covers the unintroduced "hundred reviews". **No gate** asks an author to anticipate an obvious reader counter-objection to an argument ("you automated writing, what about retrieval/organization?"). `semantic/completeness-boundary-cases` only targets enumerations, frameworks, or taxonomies. |
| 3 | Adding the program route + answering the "runs a million times" objection | **Partially** | `semantic/completeness-boundary-cases` and `semantic/internal-consistency` could flag omitting programs after section 3 introduced them; `prose/riddle-and-suspense` covers signposting the section's question. **No gate** checks whether a section anticipates the sharpest reader objection to its cost claim or bridges from a local model to the broader thesis. (`complexity/framework-decoration` can even bias against adding a table.) |
| 4 | Separating "Discovering a new distinction" from reapplying a familiar one | **Yes (detection only)** | `semantic/grounding-alignment` and `sentence/framing-mismatch` should detect that citing Javed & Sutton on concept formation and answering with reapplication of an existing note is a mismatch. However, they would naturally push a reviser to *narrow the framing*, not to add a new source (Levine) and construct a second story that answers the harder question. |
| 5 | Anchoring falsification criteria + clarifying the three-team control | **Yes** | Textbook `semantic/underspecified-assertions` (unresolved boundary between permitted human help and bet failure; ambiguous experimental control and comparison basis). No gate covers article-level audience packaging (closing call to action, splitting out comparison material). |

*(The smaller signpost change before the stool example IS directly covered by `prose/riddle-and-suspense`.)*

## 4. Critical check on the operator's premise and source grounding

### Strongest objection to the operator's premise

The premise—that articles (and notes) need added "motivation that tells the reader where to put attention in what follows"—risks misdiagnosing **missing argument steps** as missing **motivational scaffolding**.

Four of the five highest-value changes above were not attention-directing prefaces; they were substantive gaps in the argument itself (what changes inside a fixed-model system, how the two bets reinforce each other, why wiki organization matters under *The Bitter Lesson*, how programs answer the million-uses objection, and how wiki reorganization yields a new distinction). Where pure signposting *was* missing (before the stool story), an existing gate (`prose/riddle-and-suspense`) already asks for it.

If procedures respond by telling agents to add "motivation" for human readers, agents are likely to produce throat-clearing prefaces, rhetorical previews, and "why this matters" filler—colliding directly with `prose/redundant-restatement` and `sentence/stock-phrases`. In KB notes written primarily for agents, motivational framing is even riskier: it inflates token cost and dilutes the claim-first structure (`title-as-claim`, `description-discrimination`) that supports cheap retrieval and composition. What both articles and notes actually lack in the current gate set is **reader-objection anticipation** (what is the first counter-question a skeptical reader asks here?) and **structural unity** (why do these claims belong in the same document?), not generic motivational framing.

### Source-grounding check

Checked two claims added in `9bd7a5f55` against their cited sources:

1. **Cost table in "When might revising text beat further training?"** vs. `kb/theory/with-intermediate-setup-and-per-use-costs-training-wins-only-at.md`:
   - The core claim ("Under these assumptions, training can be cheapest only for an intermediate number of uses") matches the source note's derivation accurately.
   - **Gap found in compression:** The source note's `## Scope` section lists two load-bearing limits that the article drops beside the table: (a) *recognition cost* counts toward per-use cost—if a trained model flags an issue in the same pass more cheaply than recognizing when to call a program, "training beats the program at high volumes. There is then no upper limit from code"; and (b) *setup costs may span several versions*—one training run can teach many methods, so charging a full run per method overstates training cost. The article briefly mentions recognition two paragraphs later ("A model that spots a misleading score on its own..."), but presents the table's intermediate-uses bound without noting that recognition cost can eliminate the upper bound from code.
2. **Sergey Levine attribution** ("what we learn today can change how we understand an earlier experience") vs. `kb/sources/sergey-levine-general-purpose-robotics-2027.ingest.md`:
   - Checked and found accurate: the retained verbatim quotes (01:03:48) directly state both halves ("allows you to see something from the past in a new way" and "should come from weight updates").
