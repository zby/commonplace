# Keeping the article short: which claims move into theory notes

18 December 2026. The rule is the operator's. The rest is an agent's work (Claude Fable 5.2): a search of `kb/theory/` for notes that already carry each claim, and a proposal for what to link, what to write and what to leave. It was made while the draft was being written and has not been checked against the draft. Use it when the draft is revised.

## The rule

Operator, 18 December 2026: "the article should not get too long - so if we keep adding - we should also think what to remove - the standard procedure is to find claims that can be developed into standalone notes in theory collection".

So each addition to the article is paired with a removal. A claim that can stand alone goes into a note in `kb/theory/`. The article keeps one or two sentences and a link.

A claim qualifies for a theory note when it is a transferable claim about the design space and not a statement of what Commonplace chose. The [theory collection's placement test](../../theory/COLLECTION.md) decides. A statement of Commonplace's own choices belongs in `kb/reference/` or stays in the article.

No length is fixed. For comparison, the current lead article is 3,380 words and the other articles run from about 2,000 to 2,650. An agent's suggestion, not the operator's: aim for 2,500 and treat the current lead's length as the ceiling.

## Summary of the search

**Most of what the article needs to argue is already in notes. One new note is clearly worth writing, one is a small addition to an existing note, and one waits on another workshop.**

| Claim | Result | Action |
|---|---|---|
| 1. An open-ended learner's improvement cannot be specified in advance | Covered by three notes | Link. No new note. |
| 2. A record built by participants who keep learning does not show that its form suffices | Partly covered, through the notes on Naur | Add the general statement to an existing note, or write one short note |
| 3. The case for weight change is strongest as a claim about cost | The parts exist in four notes. The application to weights does not. | **Write a note.** The most useful of the five. |
| 4. A store that only appends plateaus | No note. Two standing questions and one note on maintenance capacity. | Link. No note until there is evidence. |
| 5. Techniques are compared by their costs | Neighbours exist. The conclusion is only in a workshop. | Wait for the decomposition workshop to place it. |

The search read note bodies, not only titles and descriptions. It read the openings of about twenty notes and did not read any in full.

## Claim by claim

### 1. An open-ended learner's improvement cannot be specified in advance

The article needs this to explain why the main question orients the work and is not under test.

Three notes carry it between them:

- [Defining improvement for open-ended work](../../theory/defining-improvement-for-open-ended-work.md) says what counts as better comes from the stream of work users expect, and that "the future task stream is a forecast unless the work is already scheduled".
- [Open-ended improvement must allocate search before decisive evaluation is available](../../theory/open-ended-improvement-allocates-search-before-evaluation.md) says the evidence that could judge a line of work often exists only after the work has been chosen and developed, and that more resources do not remove this.
- [System use is an initial selection environment when theory fit lacks a fixed oracle](../../theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) says fit is exposed through consequences spread across operation and time.

What none of them says is the last step: so a question about sustained improvement can guide work without being testable. That step is about how Commonplace states its program. It is one paragraph in the article with three links. **No new note.**

### 2. A record built by participants who keep learning does not show that its form suffices

The article needs this as the catch on the comparison with science and technology.

What the library has:

- The claim in favour. [The Bitter Lesson applies compute to design, not execution](../../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md) says "most human engineering, scientific, and institutional design" is retained in the localized forms. Its scope section lists Sutton and Javed's objection as open.
- The strongest outside case against, already worked through. The library ingests [Naur's "Programming as Theory Building"](../../sources/programming-as-theory-building.ingest.md) and has two notes that answer it. [One](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md) says Naur's failed handover tested one package of documentation and one way of consuming it, not every possible system of rationale, indexing and retrieval. [The other](../../theory/naur-equates-machine-execution-with-formulated-criteria.md) says his conclusion that only people can hold a theory needs a further premise.
- The distinction the claim rests on. [A fixed-model house must retain missing procedures for theory use](../../theory/a-fixed-model-house-must-retain-missing-procedures-for-theory-use.md) separates a retained theory from the capacity to use it.

What is missing is the general statement: human knowledge accumulated in localized forms together with participants who changed, so its success is evidence about the pair and not about the record alone. **Smallest fix:** add that statement to the scope section of the Bitter Lesson note above, beside the objection it already lists. A separate short note is the alternative if other articles need to cite it.

Collins on tacit knowledge in science is not in the library and would need an ingest.

### 3. The case for weight change is strongest as a claim about cost

The article needs this to state the opposing position at full strength and to show where the retention conjecture answers it.

The parts are in the library, written for other purposes:

- [Semantic work can be relocated but not eliminated](../../theory/semantic-work-can-be-relocated-but-not-eliminated.md) is the theory. A judgment that looks free at the point of use was paid earlier. It can be moved upstream in time, which is amortization, or off a loaded context, which is offloading. [Codification](../../theory/definitions/codification.md) is the limiting case: resolve the decision once and freeze it into a rule.
- [Oracle accumulation improves selection for later candidates](../../theory/oracle-accumulation-improves-the-selection-environment.md) gives the counterpart inside localized forms. A retained lesson "helps exactly the tasks that retrieve it", and delivery is best-effort. A retained check, once wired into validation, "runs against every candidate in its scope, whether or not anything remembered to look".
- [Recognition, not linking, is the hard problem](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md) says naming a recognized structure amortizes later recognition.
- [Soft degradation](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) gives the cost of loading more.

Put together, these say something none says alone. Training amortizes experience into the model so that it is active on every call. A retained note is paid for on each use and only if something retrieves it. A retained check recovers the always-active property, but only for what can be formalized. So one case for weight updates becomes a question of how much of what a learner needs can be compressed or codified, and at what cost.

*Corrected on 18 December 2026 after a reading by Astra.* An earlier version said the objection reduces to this. It does not. The cost case covers recognizing when a concept applies and applying it. It does not cover forming new concepts, which is what Sutton and Javed mainly claim. "Active on every call" is also not special to weights: instructions that are always loaded and checks that always run share it. The [commission](./commission-for-the-note-on-weight-updates-and-cost.md) carries the corrected claim.

**Write this note.** It is transferable: it applies to any system choosing where to keep what it learns. It turns a dispute about what weights can do into a comparison the memory research can address. And at least three other places need it: the articles revised in step 3, the note on forms evolving together, and the open objection in the Bitter Lesson notes. A working title, as a claim: *One case for continued weight updates rests on the recurring cost of using retained experience.*

### 4. A store that only appends plateaus

The article needs this as the mechanism behind the retention conjecture.

What the library has:

- An entry in [the open learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md): appending is local and cheap, while pruning, merging and retiring need distributed evidence and migration.
- Two standing questions: [how to fight bloat in agent-produced systems](../../theory/questions/how-do-we-fight-bloat-in-agent-produced-systems.md) and [how to value notes](../../theory/questions/how-do-we-value-notes.md).
- [Maintenance capacity must match harmful-artifact inflow](../../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md): stable quality depends on the capacity to prevent, detect and repair harmful retained artifacts keeping pace with their inflow.
- The scope section of the oracle accumulation note: "Accumulation is not free retention."

No note states the plateau as a claim, and nothing in the library measures one. The current lead article asserts it. The library's quality bar asks for a note once a mechanism is understood, and here the mechanism is still spread across questions. **No new note now.** The article states the plateau as part of a conjecture and links the maintenance-capacity note and the two questions. If the retention conjecture later gathers evidence, that is the time for a note.

### 5. Techniques for finding a better system are compared by their costs

The article needs this as the basis of the criticism conjecture.

What the library has:

- [Revising retained theory should take fewer samples than reconstruction](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md), a statistical conjecture about one comparison.
- [Rediscovery costs on recurring tasks can justify gated code reuse](../../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md), which frames reuse as an economic comparison.
- [Cost-sensitive formalisms for tentative-theory search](../../theory/cost-sensitive-formalisms-for-tentative-theory-search.md), an exploratory catalogue of formal models.
- [Credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md), which prices one technique.

The general statement, with the table of techniques and the split between what is paid before the work and during it, is only in the [decomposition workshop](../decomposition-and-search/techniques-for-finding-a-better-system.md). That workshop holds it until a worked case shows it changes a design decision. **Wait for that workshop.** Until then the article links the two conjecture notes above and states the criticism conjecture in one paragraph.

## If the article replaces the lead

Operator, 18 December 2026: "it could in fact replace the lead article too". Not decided.

The [lead](https://github.com/zby/commonplace/blob/33257abac00ca0fcec2e9d7fe180d13b00492633/kb/articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) is 3,380 words and lists 22 source notes. Its sections, with their lengths:

| Lead section | Words | In the new article | Carried by |
|---|---|---|---|
| Opening, with the bet and four bars | 543 | Replaced by the focus, the orienting question and the three conjectures | The article |
| One failure, two repairs | 714 | The concrete case. Keep, and shorten. | The article |
| What closes the loop | 477 | Two or three sentences | [The proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md), [local comparison](../../theory/selection-based-learning-needs-only-a-local-comparison.md) |
| What the base model must supply | 278 | One paragraph under transfer | [Base-model competences](../../theory/base-llm-competences-for-autonomous-selection-based-learning.md) |
| First argument: the Bitter Lesson | 366 | One paragraph on why this direction | The [two](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md) [notes](../../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md) on the Bitter Lesson and [the bootstrap condition](../../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md) |
| Second argument: retained hypotheses | 386 | One paragraph under criticism | [Revising retained theory](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) |
| What would refute the bet, and evidence | 229 | What counts against each conjecture | The article |
| Where to go next | 274 | Kept | The article |

Cutting the four middle sections to a paragraph each would take roughly 1,500 words down to about 400. That is the room the new material needs.

The lead's four bars line up with the three proposed conjectures. This was read from the lead's opening and suggests the replacement loses none of them:

| Bar in the lead | Conjecture |
|---|---|
| 1. Sustained growth without an accretion plateau | Retention |
| 2. New methods, abstractions and executable tools | Retention, through codification |
| 3. Targeted credit assignment and criterion revision without a scalar reward | Criticism |
| 4. Outgrowing the hand-crafted bootstrap | Transfer |

The difference is in status. The lead presents the bars as what a bet must clear. The new article presents the main question as orienting and puts the testable content in the conjectures.

## Not candidates for theory

The LLM wiki as the vehicle of the program, and the three conjectures as Commonplace's chosen stand-ins for the main question. Those are statements about what Commonplace does. They stay in the article or go to the [declared frame](../../reference/commonplace-declared-frame.md).

## How to apply it

When the draft is revised, for each section ask whether it argues a claim or only states and links one. Where it argues a claim that a note already carries, cut it to a statement and a link. Where the article grows, name what was cut to make room.

Order of work, as proposed:

1. Write the note for claim 3 through `cp-skill-write`. It needs orientation first, since it adds a substantive claim.
2. Add the general statement for claim 2 to the Bitter Lesson note through `cp-skill-edit`.
3. Revise the article against the tables above.

A new note costs more than the paragraph it replaces. Write one only if another article or note would also use it.
