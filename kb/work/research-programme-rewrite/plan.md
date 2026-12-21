# Carry the research program into the companion articles and navigation

**Resume at [step 3](#3-revise-the-articles).** Work one article at a time. Start by asking what readers need from it that the lead does not already supply. Retain, revise, combine or retire it on that basis. A planned review does not itself settle that choice.

## 1. Write the statement of the research program

Complete. The [lead article](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) replaces the old lead and theory note. Use the [declared frame](../../reference/commonplace-declared-frame.md#research-focus) and the [operator’s decisions](./decisions-carried-from-the-focus-workshop.md) when checking companions.

- The main question guides the work. The three narrower hypotheses concern retention, criticism and improving inquiry. All remain untested. Track which decisions move from people to agents separately from whether later work improves.
- Distinguish progress at fixed weights from the value a stronger model can recover from earlier records. Keep [the recurring cost of using a lesson](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) separate from the ability to form a concept.
- The wiki is one realization. Commonplace currently includes the operator in its own development. Another installation can serve as a reference without revising itself. Describe the mechanisms rather than giving the system a new short name.
- Keep articles short. When adding an argument, ask what it replaces and whether a link to an existing explanation would serve readers better.

## 2. Connect memory research to learning how to represent knowledge

Complete for this rewrite. The [short synthesis](./why-the-program-needs-memory-research.md) distinguishes what to retain, how to present one discovery and how to improve those choices for later discoveries. The [memory guide](../../agentic-systems/topics/memory.md) connects design alternatives to costs and evidence. The [lead replacement](./brainstorming/memory-map.md) illustrates the choices; it did not test which method works best.

Keep the comparison here rather than adding a theory note. The [utility question](../agent-memory-design/2026-12-21-utility-of-agent-memory.md) belongs to Agent Memory Design. The [build-dependency experiment](./decisions-carried-from-the-focus-workshop.md#the-declined-test) remains declined.

## 3. Revise the articles

- [x] Move [retaining a theory rather than just the fix](../../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) from `kb/articles/` into `kb/notes/`, and restore [theory builder](../../theory/definitions/theory-builder.md) as a definition in `kb/theory/definitions/`.
- [x] Move [bootstrapping an autonomous improvement loop](../../notes/how-can-commonplace-bootstrap-an-autonomous-improvement-loop.md) from `kb/articles/` into `kb/notes/`, incorporating representation and indexing changes ([ADR 140](../../reference/adr/140-tag-heads-are-selective.md)) alongside the removal test.
- [x] Move [testing whether an agent improves its own methods](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) from `kb/articles/` into `kb/notes/`, tightening the protocol and pruning unrun probe notes.
- [x] Retire the three September theory-builder companion drafts (*An Automated Software House as a Second Test of a Theory Builder*, *Testing Whether a Theory Builder Learns*, and *Which Existing Self-Improving Systems Are Theory Builders*) with ProperDocs redirects to [software house](../../theory/definitions/software-house.md), the [method-testing note](../../notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md), and the [theory-builder topic guide](../../tags/theory-builder-README.md).
- [x] Move [model judgment](../../notes/can-an-llm-judge-which-changes-are-worth-making.md) from `kb/articles/` into `kb/notes/`, aligning it with [on-balance judgment](../../theory/on-balance-judgment-with-an-llm.md) and trimming duplicate examples.
- [ ] Check [automated review](../../articles/what-an-automated-reviewer-should-measure.md) for narrower wording changes or placement.
- [ ] Update the [catalogue](../../articles/README.md). Decide whether older filenames still serve readers. Commit any relocation separately from edits.

### Remaining checks on supporting notes

- [ ] Verify whether the [FunSearch ingest](../../sources/mathematical-discoveries-program-search-large-language-models.ingest.md) supports the claim about scoring intermediate constructions before the record was broken. Retain supporting evidence or narrow the [reachability note](../../theory/generate-and-verify-reaches-any-finite-configuration.md).
- [ ] Read [LLMs can’t jump](../../sources/llms-cant-jump.ingest.md) and [its reply](../../sources/hot-take-llm-can-jump.ingest.md) before citing them in the [generator argument](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md). Check that they address the same distinction between a generator and a larger search procedure.
- [ ] Check the [Bitter Lesson note](../../theory/the-bitter-lesson-applies-compute-to-design-not-execution.md#scope) for the limit of the historical analogy: people kept learning while their shared record grew. Their achievements alone do not show what the record could support with fixed participants.

## 4. Update navigation

The root README, KB home, Articles and relevant topic guides now point to the lead. Keep the [four-condition framework](../../theory/definitions/theory-builder.md) available for analysis.

- [ ] Check the route from [Consult Commonplace](../../consult.md) and [Agentic Systems](../../agentic-systems/README.md) to the program, memory comparisons and evidence of effects.
- [ ] Check where representation choices belong in [the open learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## 5. Close the outstanding workshop work

- [ ] Check remaining decisions in the [vocabulary workshop](../theory-building-and-selection-based-learning/README.md). Transfer what still matters and close it when its own conditions hold.
- [x] Compare the two proposals in the [revision episode](./automated-vs-role-first-revision-episode.md#candidate-method-changes-to-evaluate-at-workshop-close) with [Develop](../../instructions/cp-skill-develop/SKILL.md) and the [atomicity pilot](../note-atomicity/README.md). Findings, 2026-12-21:
  - **Reconsider the role before adding qualifications.** The [shared assessment](../../instructions/assess-purpose.md) now asks what the reader needs before planning edits, without waiting for a count of local defects. The [replay](../develop-skill/purpose-assessment-experiments.md) did not test a numerical trigger. It leaves open when to reconsider the division of work between citing and cited notes. The [referral case](../develop-skill/design-cases.md#when-a-citing-note-promises-more-than-the-proof) records that question.
  - **Avoid redundant Scope sections.** The [note type](../../types/note.md) still calls for a separate section when limits are known. The [atomicity check](../note-atomicity/atomicity.md) tests deletion even for a single task. Neither it nor Develop compared keeping limits beside claims alone with repeating them under a heading. Whether a separate section helps readers find independent limits remains open; no template change follows from these runs.
- [ ] Check that retained decisions, evidence and open questions have destinations. Remove this workshop and its active-list entry only when the [closure conditions](./README.md) hold.
