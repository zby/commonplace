# Theory building and selection-based learning

Posed 2026-12-15 by the operator, in conversation with an agent (Claude Fable 5.2). The goal and the fixed points below are the operator's direction. The working hypotheses are the agent's proposals and await adoption.

## Question

Commonplace's research program is stated in terms of [selection-based learning](../../theory/definitions/selection-based-learning.md), but the system Commonplace builds is more specialized than that definition. How should the KB state the specialized system, and what work do "theory building", "theory builder" and "reflective" do in that statement?

The operator expects the answer to change more than one artifact. That is why this is a workshop and not an edit to the main article.

## Fixed by the operator

- **Selection-based learning stays as the base definition.** It is broader than what Commonplace builds, and that is intended. This workshop does not reopen it.
- **The main line is the article** [Continual learning with fixed model weights](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md). Work on the theory-builder term is secondary to it.
- **Inventing a concept that compresses the knowledge base is something Commonplace wants.** Such a concept should be proposed and selected like any other change.
- **Reflection connects to theory building.** The operator holds this as an intuition and has not stated the connection.
- **The boundary decides which features the system has.** Commonplace is built by bootstrapping and relies on operator interventions. The current system with the operator inside the boundary is to be called a selection-based learner and a theory builder. The technical system without the operator need not have every feature of either. Added 2026-12-15. This agrees with the definition's rule that every claim names its system boundary, with the theory-builder checks, which place "Commonplace today" inside as reflective and not autonomous because "operators performing internal operations are inside", and with the main article, which says human maintainers still sit inside the boundary for both search and selection.
- **The theory builder may be redefined to align with selection-based learning** (2026-12-15). The older definition is not a fixed input. The operator also pointed out that learning is relative to a declared future, so "later occasion" is read over a horizon, not ruled once. The horizon defaults to the system's whole future, or until the system removes the change on purpose, and is declared only when readings conflict. The definition of selection-based learning now says so, and places a product inside the system only when the system stores and later consumes it.
- **Whether to keep "theory builder" is undecided.** The operator agrees that Commonplace's learner is a theory builder and doubts that the term illuminates anything. Public interest in theory building after the late-2026 mathematics announcements is a reason to reconsider, not a decision.

## What would close it

1. A statement of the specialized system as the base definition plus named further commitments, placed where the main article and the definitions can both use it. The statement names its boundary: which commitments hold only with the operator inside, and which the technical system has alone.
2. A decision on "theory builder" and "theory building": keep, redefine, demote to a class of changes, or retire. The decision must come with an account of the dependents listed below.
3. A stated relation between reflection and theory building, or a recorded finding that none holds beyond what the definitions already say.
4. The resulting library edits made, or a list of them with an owner. Then this directory is deleted.

A partial result is useful. Item 1 alone would let the main article proceed.

## Working hypotheses (agent proposals, not adopted)

- **H1. Species statement.** Commonplace builds a reflective selection-based learner over addressable theories. Each word adds one commitment: selection-based is the base; [addressable theories](../../theory/definitions/addressable-theory.md) say what is retained and make examination of content possible; [reflective](../../theory/definitions/reflective-system.md) says the system's own method and criteria are among those theories. Two further commitments in the main article are separate: changes live in localized forms, and an LLM evaluates without a single score.
- **H2. Theory building is a change to explanatory content.** It names a change to the premises, scope or claims of a retained theory. Introducing a concept is one such move. Narrowing a scope, dropping a premise, and merging two rules under one reason are others. The contrast is a change that adds a case, an exception or a patch and leaves every explanation as it was. This is a process sense, and it differs from the mathematical usage in [orientation.md](./orientation.md), which names the product: new definitions. *Revised 2026-12-15 after the first check below. The earlier wording defined theory building as introducing a concept and tied it to the accretion plateau in the article's first bar; that tie is withdrawn.*
- **H3. Pursuing a concept and adopting it need different evidence.** Compression progress and interest are reasons to work with a proposed concept. The KB has so far used compression progress that way, to decide [where to investigate, not which rule to adopt](../../theory/unexpected-simplicity-as-a-heuristic-for-compression-progress.md). Adoption rests on what the concept added when it was used on a real question before adoption, compared with the old vocabulary. That is evidence of one use. In the terms of the note on rejection it is a run of the candidate before adoption, not a forecast of how often the concept will help. Explanatory reach remains a conjectured criterion for adoption with no evidence yet. *Revised 2026-12-15 after the second check below. The earlier wording called compression and reach forward-looking tests.*
- **H4. Reflection and theory building meet in one named loop.** The system criticizes its stated account of what one of its own criteria or methods should achieve, revises that account, and later runs use the revision. Two nearby cases are not this loop. A system that explains why its review criterion fails and then reviews as before has built an explanation that nothing consumes. A system that adjusts a threshold from feedback has changed its method by direct update, with no theory criticized. The theory-builder definition agrees that the connection "is not kept up automatically". A claim that Commonplace is reflective in this sense must name the method or criterion that takes part. The review gates under `kb/instructions/review-gates/` are a candidate; whether their revisions come from criticism of a stated account has not been checked. *Revised 2026-12-15 after the third check below. The earlier wording inferred the connection from the fact that retained theories are what later runs consume.*
- **H5. The system-kind definition may be redundant.** The four theory-builder conditions and the reflective qualifier may be covered by H1's terms. The agent proposed retiring the definition before counting its dependents. The count below makes that proposal expensive, and the revised H2 moves "theory building" back toward the definition's process sense, so the checks give no support for retirement. It needs a fresh judgment.

**Status after the reading of 2026-12-15.** [reading.md](./reading.md) checks these hypotheses against the library. It finds that H5 fails, that H1, H2 and H4 need restating in terms the library already has, and that H3 is untouched. The hypotheses above are left as written until the operator rules on the candidate cases that reading lists.

## Three checks on the proposed wording

These checks were added by an agent from a sibling workshop and address the first wording of H1 to H4. H2, H3 and H4 above were rewritten in response. H1 still needs the third check applied: its word "reflective" is only as good as the named loop in H4. The checks stay as the record of why the wording changed.

- **H2: distinguish the process from one possible product.** The [decoder counterexample](../findings-and-theory/direction-trial/second/what-a-guard-can-still-tell-us.md) improved the [guard explanation](../../theory/a-guard-against-a-conjectured-requirement-removes-the-experiment-that.md) by narrowing its claim. Would that count as theory building if it required no new concept? The article’s first bar allows pruning and refactoring within an existing vocabulary. Its second asks what new capabilities the system acquires. Neither follows from counting new terms.
- **H3: distinguish reasons to pursue a concept from reasons to adopt it.** A proposed distinction may suggest a new question. Working out an answer with it *before adoption* can show what it adds over the old vocabulary. That is already evidence of one use, not a forecast of how often the distinction will help.
- **H1 and H4: name the causal connection.** A system can explain why its own review criterion fails without changing how it reviews. Conversely, it can adjust a threshold from feedback without criticizing a theory. The two meet when the system criticizes its stated account of what the criterion should detect, revises it, and later reviews use the revision. State which method or criterion participates in that loop.

## Dependents of "theory builder" (counted 2026-12-15)

The [wording migration handoff](./wording-migration-exclusions.md) lists 22 files left untouched for this work, including four whose ownership needs confirmation. This is a coordination list, not a request to rewrite every file. Where a claim concerns better later work, write “improvement” rather than “learning”.

Files containing the term, outside `kb/work/`, `kb/workflow-state/`, `kb/reports/` and `kb/sources/`:

| Location | Files | Note |
|---|---|---|
| `kb/agentic-system-analyses/retained/` | 803 | The analysis records carry a field per theory-builder condition. |
| `kb/agentic-systems/` | 59 | |
| `kb/theory/` | 46 | Includes the definition, its checks, and the note stating Commonplace's aim. |
| `kb/tags/` | 8 | Includes the `theory-builder` tag head. |
| `kb/articles/` | 8 | Three articles have the term in their title. |
| `kb/reference/`, `kb/instructions/`, analysis types and instructions | 9 | `agentic-analysis-records.md` defines evidence requirements for conditions 1 to 4 and for the reflective and autonomous qualifiers. |

The term is also in the vocabulary table of `AGENTS.md`. The analysis method uses the four conditions as an evidence schema for external systems. That is a use the main article does not replace: it classifies other people's systems, where the article states a bet about ours.

Two notes carry a banner saying they were written before selection-based learning was defined and that the relation "has not been worked out": [the theory-builder definition](../../theory/definitions/theory-builder.md) and [Commonplace builds a theory builder and tests whether it learns](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md).

## Inputs already in the library

- [Selection-based learning turns on rejection, not on covariance or replication](../../theory/selection-based-learning-turns-on-rejection-not-covariance.md) — written 2026-12-15. It separates three kinds of evidence an evaluation can use: outcomes after adoption, runs on stored cases, and examination of content. H1 to H3 rest on that separation.
- [Fernando et al. 2012](../../sources/fernando-selectionist-evolutionary-approaches-brain-function.ingest.md) and [Darden and Cain 1989](../../sources/darden-cain-selection-type-theories.ingest.md) — the two sources behind that note.
- [Reflection makes retained lessons second-order](../../theory/reflection-makes-retained-lessons-second-order.md) and [Theory building has distinct precedents](../../theory/theory-building-has-distinct-precedents.md) — read; see reading.md.
- [reading.md](./reading.md) — what the library already says about the two definitions, reflection, the boundary and the article series, with a condition-by-condition mapping.
- [substitution-test.md](./substitution-test.md) — a first fruitfulness test: each use of "theory builder" in the theory notes read with "selection-based learner" in its place.
- [orientation.md](./orientation.md) — how "theory building" is used outside the KB in December 2026, with the verification status of each source.

## Background only — not actionable in this cleanup

The following ideas motivated the wording checks. They add no tasks or closure conditions. The article and definitions can be settled without adopting any of these proposals.

The [first findings trials](../findings-and-theory/two-hour-conclusions.md) made unfinished ideas easier to recover but did little to develop the original leads. The [conjecture store proposal](../conjecture-store/README.md) addresses a related problem: how to keep a conjecture available until evidence turns up that bears on it. The guard case illustrates why counting promotions would miss some of the payoff. The new finding was valuable because an old claim lost support.

The [conversation inquiry](../conversation-as-research/README.md) asks whether replying to someone elicits a judgment about what is worth pursuing. Its session histories also suggest [reusable intellectual moves](../conversation-as-research/three-earlier-conversations.md), such as giving two alternatives the same capabilities and asking what difference remains. Knowing a move and recognizing when to use it are different accomplishments.

The [targeted rollouts proposal](../targeted-rollouts/README.md) would give investigators an operator’s problem and room to try several moves before competing for more effort. Even a full revision could count as one move. The hope is that a promising beginning may be hard to recognize, yet a consequence derived a few steps later may be easy to assess. If experience with those choices eventually changes how the system selects investigations, the system has learned something about its own method. Whether it did so by building and criticizing an explanation or by adjusting selection frequencies is precisely the difference at issue in H4.

## Not done, and known limits

- Campbell's "Evolutionary Epistemology" (1974) was identified as the source most likely to bear on selection by criteria applied before use. It is not freely downloadable and was not read. Nothing here may be attributed to it.
- The reading of 2026-12-15 covered the theory-builder definition in full, its check cases, the reflection and precedents notes, and parts of the program note and the articles. [reading.md](./reading.md) lists what was and was not read. The 46 theory notes that use the term were not read.
- No library file was changed for this workshop.

## Bookkeeping

- Evaluation boundary: claims about external usage rest on `orientation.md` and inherit its limits. Claims about the KB should cite the file read.
- Commits for this workshop carry `Workshop: kb/work/theory-building-and-selection-based-learning`.
- The operator delegated the two [theory-builder tag wording fixes](./wording-migration-exclusions.md#tag-wording) to this workshop. Include them in the resulting edits or name their owner. Do not change the tag name or membership criteria. Changes to the vocabulary table and analysis record schema are outside this workshop.
