# Material for the draft article

18 December 2026. Assembled by an agent (Claude Fable 5.2) for the writer of the draft. Read [the commission](./commission-for-the-draft-article.md) first. That file says what the draft must do, keep and exclude. This file holds what the writer needs to know: the proposals the draft is written on, a suggested outline, the opposing position, the evidence and a reading list.

Everything here is input. The operator's fixed points are in the commission, not here.

## Proposals the draft is written on

Write the draft with these, and say in the draft that they are proposals. The operator was asked whether to accept them and has not answered.

### The LLM wiki as the vehicle of the program

The root README describes Commonplace as "an LLM wiki you and your agent maintain together, in Markdown and Git", after [Karpathy's description](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f). Proposed: present the wiki as what the program runs on.

- It is a record in localized forms: notes, instructions and checks.
- People use it for their own work, so [real use supplies the problems](../../theory/system-use-selects-theory-fit-without-a-fixed-oracle.md).
- It keeps its review instructions beside its notes. Use can therefore change the method and not only the content.
- It is useful without any learning, so the program does not depend on its conjectures succeeding.

The wiki is also a small case of the process the operator named. It has a retained record and participants. The agents' weights are fixed. The operator keeps learning.

### Three conjectures

Each is tied to something the wiki does.

1. **Retention.** What the wiki retains can be kept usable as it grows. Reorganizing notes into better abstractions and [codifying](../../theory/definitions/codification.md) repeated judgments into checks keep the cost of each use within reliable bounds, where a store that only appends plateaus.
   - *Counts against it:* cost of use that keeps growing with size despite reorganization; loaded, well-formed definitions that are still not applied; reorganization that costs more than it saves.
2. **Criticism.** A stated reason for a failure, directed at a stated part, makes the next improvement cheaper to find than generating variants and selecting by score.
   - *Counts against it:* recorded reasons that later changes do not use; changes derived from a reason that are reverted as often as changes that were not.
3. **Transfer.** The decisions about what to change can move from the operator to agents one kind at a time, including kinds that had not already stabilized.
   - *Counts against it:* the kinds of update that pass the removal test stop growing, or stay confined to decisions that had already stabilized. This is the failure condition of the [bootstrapping article](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap).

The open alternative: treat transfer as the measure of progress and not as a conjecture, leaving two.

Where they come from. The old research note has three conjectures: criticism, addressability and persistence. Retention merges persistence with a consulted model's conjecture on uptake and compression. Criticism merges the old criticism and addressability conjectures. Transfer is the bootstrapping article's conjecture. Merging criticism with addressability drops the old note's distinction between criticizing a theory as a whole and criticizing a part.

Two cautions from the consultation apply to the wording. A clause such as "where approximate rules hold" or "bounded by coupling cost" can absorb any contrary result unless the bound is stated. And each conjecture compares two arrangements, while the evidence has to come from existing records, which nobody has shown can carry such a comparison.

## A suggested outline

The order and the examples are suggestions.

1. **What Commonplace is.** An LLM wiki and a research program. One concrete case early helps: the [bootstrapping article](../../articles/bootstrapping-autonomous-selection-based-learning.md) uses a packaging tool that turns out to read the README, and a routing rule that misfiles drafts.
2. **The focus,** from the declared frame. Why localized forms: a stated rule can be pointed at and edited. What that does not give: knowledge of how the rules combine.
3. **The main question, and why it only orients.** Use the operator's reasoning. An open-ended learner's questions cannot be listed in advance, so its improvement cannot be defined in advance either.
4. **Science and technology as the nearest existing case, with the catch stated first.** They accumulate in localized forms, and their participants keep learning. So the record does not show that localized forms suffice. The question is which of the participants' contribution has to stay in a participant who changes.
5. **The opposing position, in its strongest form.** See the section on the opposing position.
6. **The wiki as the vehicle.**
7. **The three conjectures,** each with what would count against it.
8. **What evidence exists and what it cannot show.** See below.
9. **What the program does not address.** Both consulted models named the same strongest objection: the program could explain how expertise is put into text and still leave the operator directing the research. One put it as "Who discovers and corrects a defective standard of success?" That is the far end of the transfer conjecture. Say so plainly.
10. **Where to read next.**

## The opposing position

State it fairly and at full strength. The library's source is an [interview with Sutton and Javed](../../sources/sutton-javed-why-ai-models-stop-learning.ingest.md). They accept that context can change what a model does and deny that this suffices: "So context can be in the state, too. It could be both, but you still need to be able to update the weights." Their premise is in the [big world paper](../../sources/big-world-hypothesis.ingest.md): the world is far more complex than any agent, so an agent must keep adapting to the part it meets. The ingest notes that this is a reason to keep adapting and not a reason the adaptation must be in weights. It also notes that the interview reports no methods or results.

The two consulted models each found a stronger form, about cost and not about forming concepts:

- **Recognition.** Experience in weights is active on every call. Experience in text helps only if something triggers its use. A frozen agent can miss that past experience matters even with an excellent archive. The library's note: [recognition, not linking, is the hard problem](../../theory/recognition-not-linking-is-the-hard-problem-in-knowledge-systems.md).
- **Depth.** When a concept rests on earlier ones, a learner that changes absorbs the lower layers and keeps its working memory free. An agent with fixed weights loads their definitions each time and pays for finding them and for [degradation inside one call](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).

One consulted model added the limit on this argument: weight change is necessary only given limits that also prevent learning an adequate external detector, index or procedure.

The answer available to the program is not "read more notes on each call". It is the retention conjecture: compress into better abstractions, and codify into checks that run without spending context. Do not describe the alternative to weight change as reading text only. That drops the formal-symbolic half of localized forms.

## Evidence

**What exists.**

- **The map of existing designs.** The [agent-memory landscape](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) draws on 243 analyses of other systems. It shows which mechanisms exist. Its counts cannot show how much memory helps.
- **Explanations of limits.** [Context efficiency](../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md), [soft degradation](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) and [the four requirements for using memory](../../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md). These are arguments about why designs fail, not measurements of Commonplace.
- **Episodes from using Commonplace.** [Commonplace as a reflective system](../../theory/evidence/commonplace-as-a-reflective-system.md) and [a revision that used theory-guided search](../../theory/evidence/commonplace-revision-used-theory-guided-computational-search.md). In the second, the operator made the decisive selections.
- **One outside result named in the consultation.** FunSearch: a frozen model, retained programs and automated evaluation produced new mathematical constructions, with the criterion of success supplied from outside. The library has [an ingest](../../sources/mathematical-discoveries-program-search-large-language-models.ingest.md). Read it before using it.

**What it cannot show.** The episodes come from one system with a person who learns inside the boundary. They can show that a mechanism operates. They cannot show that agents could sustain it alone. No test of the three conjectures is running.

**The strongest outside case against the program is in the library.** Naur's "Programming as Theory Building" argues that code and documentation do not preserve the theory needed to maintain a program after its authors leave. The library has [an ingest](../../sources/programming-as-theory-building.ingest.md) and two notes that answer it: [his failed handover tested one package of documentation and one way of consuming it](../../theory/naurs-compiler-case-tests-one-documentation-and-consumption-system.md), and [his conclusion that only people can hold a theory needs a further premise](../../theory/naur-equates-machine-execution-with-formulated-criteria.md). Use them. *Corrected on 18 December 2026: an earlier version of this file said Naur was not ingested.*

**Do not cite** sources the library has not ingested. Collins on tacit knowledge in science was named in the consultation, bears against the program and is not ingested. If the draft needs it, mark the place and say an ingest is required.

## Reading, by purpose

Read the first group in full. Use the rest as needed.

**Start here.**

- [The declared frame](../../reference/commonplace-declared-frame.md): the focus, the boundary and the objective.
- [The old research note](https://github.com/zby/commonplace/blob/33257abac00ca0fcec2e9d7fe180d13b00492633/kb/theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md), 2,350 words: what the program said before. Its sections on three conjectures, evidence and scope are the nearest thing to reuse.
- [The bootstrapping article](../../articles/bootstrapping-autonomous-selection-based-learning.md), 2,250 words: transfer, the removal test and the failure condition.
- [The consultation record](./consultation-on-the-framing.md): what three critical readings said.

**For the retention conjecture.**

- [The readable-artifact loop](../../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) and [forms evolving together](../../theory/treat-continual-learning-as-representational-form-coevolution.md).
- [Rules can support questions we have not yet thought to ask](../../theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md).
- [Localized retention pays where change is sparse](../../theory/localized-retention-pays-where-change-is-sparse-in-a-matching.md).
- The entry on the accretion plateau in [the open learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md). That file had uncommitted edits by the operator on 18 December; read it, do not edit it.

**For the criticism conjecture.**

- [Techniques for finding a better system, and what each costs](../decomposition-and-search/techniques-for-finding-a-better-system.md): the operator's conclusion that techniques are compared by their costs. In those terms the conjecture says that deriving a change from a stated reason costs less in total than trying variants, for some class of problems.
- [Addressable theory](../../theory/definitions/addressable-theory.md) and [reflection buys addressability](../../theory/reflection-buys-addressability.md).
- [Credit assignment without a chain rule](../../theory/credit-assignment-without-a-chain-rule-is-a-debugging-problem.md).

**For the transfer conjecture.**

- [Computationally directed self-improvement is a reallocation](../../theory/computationally-directed-self-improvement-is-a-reallocation.md): the removal test.
- [Warranted autonomy is bounded by oracle domain](../../theory/warranted-autonomy-is-bounded-by-oracle-domain.md).
- [Methodological and computational closure](../../theory/methodological-and-computational-closure-track-different-changes.md): codifying a decision against delegating it.
- [A bootstrap fits the Bitter Lesson only if learning outgrows it](../../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md).
- [Defining improvement for open-ended work](../../theory/defining-improvement-for-open-ended-work.md).

**For the larger setting.**

- [The Bitter Lesson selects production methods, not representational forms](../../theory/the-bitter-lesson-selects-production-methods-not-representational.md).
- [The epistemic stance](../../reference/epistemic-stance.md): the Popperian tradition the library assumes.

**In this workshop.**

- [Material from the draft description](./material-from-the-draft-description.md): three questions about what changes in a deployment (subject, method, criterion), what is criticized, and learning by doing.
- [Decisions carried from the focus workshop](./decisions-carried-from-the-focus-workshop.md): the operator's reasoning on form and inspection, and guidance on words such as "readable".
