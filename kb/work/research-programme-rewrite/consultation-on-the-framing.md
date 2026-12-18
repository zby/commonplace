# Consultation on the framing with two models (2026-12-18)

At the operator's request an agent (Claude Fable 5.2) sent one brief to two models through `commonplace-sub-worker`: `gpt-6.3-astra` ("Astra") and `gemini-4-neon-high` ("Neon"). The brief asked for a critical reading of a proposed framing, "What learning does the scientific process require of its participants?". Both answered. The framing and the brief were deleted from the workshop on the same day, once [the commission for the draft article](./commission-for-the-draft-article.md) carried what survived; commit `e309c0273` holds both. In short, the framing treated science and technology as an existing process of open-ended learning in localized forms, divided what its participants learn into six kinds, compared the slow change of people and the fast growth of the record to model releases and retained text ("two clocks"), and listed ten candidate conjectures, numbered as they are cited below. This file summarizes the answers and the agent's reading of them. The full answers are retained under `kb/workflow-state/data/current/sub-worker/`, in run directories `9b5b717ce54d402990acf098406357f4` (Astra) and `a1a6a1dc78c84243914aade9bfe9d707` (Neon).

Neither model was asked to agree, and neither did. **Both reject the framing as written and both keep science as a source of cases.**

## Where both agree

- **The strongest objection is the same in substance.** The framing could answer every question about passing on expertise and still leave the operator directing the research. Astra: "Who discovers and corrects a defective standard of success?" Neon: the framing treats a hybrid of people and records as separable and retreats "to the easiest slice whenever hard cases bite".
- **The "two clocks" comparison should be dropped.** People change within a career, cohorts overlap and teach each other, and a provider's release is not a response to this system's errors. Neon adds that the [declared frame](../../reference/commonplace-declared-frame.md#the-boundary) puts provider weights outside the boundary, so relying on releases moves the learning outside the frame.
- **The six kinds are wrong as a division.** They mix career stages, capabilities and sources of evidence. Both add a kind for calibrating trust. Both say the case of two agents using "localized forms" shows compliance with a definition, not competence on borderline cases.
- **The strongest case for weight change is about recognition, not concept formation.** Each stated it independently. Experience compiled into weights is active on every call before any retrieval runs. A frozen agent can miss that past experience matters even with an excellent archive, because nothing triggers the lookup. The library has a note on this: [recognition, not linking, is the hard problem](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md).
- **Conjectures 9 and 2 are worth pursuing first.** Conjecture 9 is that update decisions transfer one kind at a time. Conjecture 2 is that the limit on keeping up is cost of use. The ten were: (1) definable concepts suffice for knowledge work on text; (2) the limit on keeping up is cost of use, not expressibility; (3) craft is a small part of knowledge work on text; (4) pointing at a rule is cheap and bounding the effect of an edit is expensive; (5) copies go stale; (6) an append-only store plateaus; (7) codification pays; (8) recorded reasons get reused; (9) update decisions transfer one kind at a time; (10) stated units serve unforeseen questions.
- **The three recalled evidence items are real, and two were overread.** See below.

## Where they differ

| Question | Astra | Neon |
|---|---|---|
| The question to ask instead | "Which decisions that now depend on the operator's accumulated experience can agents with unchanged weights make, revise and carry over to unfamiliar work through retained claims, instructions and executable rules?" | None offered. The scope contracted silently from science to "knowledge work on text", dropping the physical experiment that keeps science self-correcting. |
| Conjectures 1 and 3 | Drop. Failed attempts cannot show a concept is undefinable, and "small" has no denominator. | Keep. They can fail. Pursue 3 early on existing failure traces. |
| Conjectures 5 and 6 | Keep if bounded by time, exposure to change and a measure of benefit | Drop as undisputed engineering truisms |
| Kinds to add | Testing, revising and abandoning distinctions | Unprompted recognition; unlearning and restructuring |
| When weight change is necessary | Only given limits that also prevent learning an adequate external detector, index or procedure. The big-world premise supplies no such exclusion. | Four separate arguments: always-active features, conflict with trained habits, regularities that cannot be put in words, tuning to one niche |

## The evidence items

The framing marked three items as recalled from memory. Both models named the same sources for the first two. The agent has not read any of these sources; agreement between two models is not a check.

- **Reproduction needing personal contact.** H. M. Collins, "The TEA Set" (1974), on building TEA lasers. Both: the framing reports it fairly. Astra: it cannot show that better instructions would never work. Neon: Collins later separated tacit knowledge that can be written down once noticed from kinds that cannot.
- **Fields after a leading researcher dies.** Azoulay, Fons-Rosen and Graff Zivin (2019). **Both: the framing overread it.** The study stresses gatekeeping through grants, journals and review, and the entrants were people who learn. It does not show that individuals adapt less than the process.
- **Knowledge surviving turnover.** No single source. Both point to Levitt and March (1988) and to Argote's work. Neon: that work shows heavy forgetting under turnover unless knowledge sits in technology or overlapping staff. Astra: coordinated habits can persist with no surviving documents, so the framing's list of what survives is unsupported.

Evidence the framing omitted, as named by the models:

- **Against.** Naur, "Programming as Theory Building" (1985): code and documentation do not preserve the theory needed to maintain a program after its authors leave. The library has [an ingest](../../sources/programming-as-theory-building.ingest.md) and two notes that answer it. Also Kuhn on exemplars, long-context degradation, and reversion to trained habits when local conventions conflict with common usage.
- **For.** FunSearch: a frozen model, retained programs and automated evaluation produced new mathematical constructions, with the criterion of success supplied from outside. The library [has an ingest](../../sources/mathematical-discoveries-program-search-large-language-models.ingest.md). Also Hutchins on distributed cognition, and proof assistants and checked software sustaining cumulative work across turnover.

## Conjectures the models proposed

All six can be examined in existing records. None needs two built arrangements.

From Neon, each stated as a limit that would count against the direction if found:

1. **Reversion to trained habits.** With the exact local rule loaded, a frozen model still reverts to its trained usage where the local convention conflicts with it.
2. **A residue of judgment that cannot be codified.** Turning repeated operator rejections into rules or checks leaves a set of new disagreements that does not shrink.
3. **A recognition gap.** Agents miss contradictions across artifacts, drift and chances to unify unless a person or a deterministic trigger pairs the artifacts.

From Astra, each with case boundaries and review periods set before scoring:

4. In a named class of delegated updates, agents detect and repair more downstream errors than the operator does first.
5. Across documented exceptions to earlier decisions, agents narrow the recorded reason more often than they repeat the invalidated recommendation.
6. Among recurring errors with complete traces and an applicable written correction, more occur with the correction absent than with it present.

## A further comment from Neon

The operator passed on a second comment from Neon, written in an interactive session after reading the plan, the framing and the brief. It is summarized here from the operator's paste; the full text is not retained.

**What it keeps.** Treating the main question as orienting and not as a conjecture under test, which it calls the fix for "the biggest structural flaw in the old note". Science as a referent with the catch stated first. The admission that Commonplace's own episodes include a person who learns.

**What it adds to the criticism.**

- **The framing shrinks localized forms to reading text.** It repeatedly describes the substitute for weight change as "reading what is retained". That omits the formal-symbolic half: tools, type systems, validators and scripts. The strongest answer to a growing context is not to read more notes on every call. It is to compress notes into better abstractions and to [codify](../../theory/definitions/codification.md) them into checks that run without spending context.
- **A sharper form of the opposing position: depth of composition under a bounded working memory.** When a concept rests on two earlier ones, a learner that changes absorbs the earlier two and keeps working memory free for the third. An agent with fixed weights loads their definitions each time and pays for finding them and for degradation, unless the retained forms compress or codify the lower layers. This connects step 1 to the memory research in step 2.
- **A missing kind of learning:** keeping what is retained coherent, retiring superseded assumptions and carrying corrections to what depends on them. Sutton raises this himself in the interview.
- **Two kinds of craft.** Skill at the laboratory bench is outside the reach of an agent that works on text anyway. The relevant kind is unstated judgment in writing and software, where the question is how much can be stated and codified once failures expose it.
- **Do not cite sources the library has not ingested.** Step 1 can pose the comparison without them.

**Four conjectures in place of ten.** Neon proposes these, keeping the old note's three and so its inbound anchor:

1. **Uptake and compression under bounded context.** Agents with fixed weights can adopt new concepts from explicit definitions and examples, provided reorganization and selective codification keep the context of each call within reliable bounds where an append-only memory plateaus. Counts against: well-formed definitions that are loaded and still not applied without changing weights, or costs of abstraction and codification that exceed the context saved.
2. **Criticism of content as a reduction in search cost.** Where approximate component rules hold, deriving candidate changes or constraints from a stated reason for a failure lowers total cost compared with generating variants and selecting by score.
3. **Fine-grained addressability against replacing the whole.** Stating assumptions and rules in separately editable units helps target repairs and preserve working commitments, bounded by the cost of coupling: pointing to a unit is cheap and bounding what an edit affects is expensive.
4. **Persistence across problems and revision of method against reconstruction.** Retaining tested explanations, reasons for failures and revised procedures lowers cost on unforeseen questions relative to reconstructing from traces, bounded by the costs of retrieval, degradation and stale copies.

## The agent's reading

- **Astra's replacement question is the bootstrap's question.** The [bootstrapping article](../../articles/bootstrapping-autonomous-selection-based-learning.md) already asks which operator decisions can move to computation, one kind at a time, and tests each by withholding the operator. So the consultation points back to what the project already does. The framing in terms of science adds cases and arguments. It does not replace that question.
- **Both objections land where the bootstrap says the hard part is.** The article names noticing the next problem, diagnosing it and judging which candidate is better, and it leaves revising the criterion as the last decision to move. The models say the framing does not touch these. That is correct.
- **The framing's real contribution is narrower than claimed.** It gives the opposing position a precise form: experience in weights is always active, and experience in text must be recognized as relevant before it helps. That is a claim about recognition and cost, which the memory research can address.
- **What to withdraw.** The "two clocks" section, the use of Azoulay and others as support, the claim about what survives turnover, and the six kinds as a division.
- **What to keep.** Science as a source of cases, including the cases against. Collins's later distinction between what can be written down once noticed and what cannot looks directly useful, and has not been read.
- **On Neon's further comment.** Its point about the formal-symbolic half is right and the agent missed it: the framing treated text loaded into context as the only substitute for a changing participant. Its form of the opposing position, depth of composition under a bounded working memory, is better than the one in the framing, because it is stated as a cost and the memory research can address it. Its four conjectures are a better base for the rewrite than the ten. Three cautions. Only the first states what would count against it; the other three need the same. Their clauses "where approximate component rules hold" and "bounded by" can absorb any contrary result unless the bound is stated. And none of the four touches what both models named as the strongest objection in the first round: who discovers and corrects a defective standard of success. That belongs to the orienting question, and the note should say so.
- **One difference to settle.** Astra ranked the transfer of decisions first among the candidates. Neon folds it into its fourth conjecture. The agent would keep it apart: it is the bootstrap's own measure of progress, not a claim about what retention buys.
