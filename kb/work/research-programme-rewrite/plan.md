# Carry the research focus into the theory, articles and navigation

The operator approved one [lead article](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) to replace both the earlier lead and the research-program note. Steps 1 and 2 have a lead article and a worked comparison. Next: review the companion articles in step 3. The proposed comparisons are research questions, not publication requirements.

Spelling: library notes write "research program"; this workshop's name uses "programme". Use "program" in library text.

The [root README](../../../README.md#research-how-knowledge-systems-learn-from-their-work), [KB index](../../index.md#research-how-knowledge-systems-learn-from-their-work) and [declared frame](../../reference/commonplace-declared-frame.md#research-focus) already state the agreed focus. Commonplace investigates open-ended learning in [localized forms](../../theory/definitions/representational-form.md#applying-the-labels), the natural-language and formal-symbolic forms together. Whether agents with fixed model weights can sustain improvement without an operator making the update decisions remains open.

## 0. Prerequisites

Done on 18 December 2026 by Fable (Claude Fable 5.2) at the operator's request.

- [x] Close the focus workshop. Its closing condition held. [Decisions carried from the focus workshop](./decisions-carried-from-the-focus-workshop.md) keeps the operator's fixed points, the guidance on inspection words and the record of the declined test.
- [x] Delete the vocabulary workshop's draft description. The declared frame supersedes its description, so there is no second account to keep in step. [Material from the draft description](./material-from-the-draft-description.md) keeps the two sections that nothing else covers.

## 1. Write the statement of the research program

### Editorial trials

The [commission](./commission-for-the-draft-article.md) and [material](./material-for-the-draft-article.md) record the starting choices. The [article](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) states the result.

- [x] Rewrite the workshop draft (`99dbff2a6`). Replace the broad concept-formation question in [Why might the weights have to change?](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#why-might-the-weights-have-to-change). Distinguish the recurring cost of using a concept from the difficulty of finding and assessing it. Explain why reachability alone settles neither. Link to the supporting notes below rather than repeating their arguments. For each addition, name what was cut.
- [x] Review the rewrite as a whole. Neon questioned whether the predictions address the difficulties raised in the first half. The [brainstorming seeds](./brainstorming/README.md) separate those gaps from questions about examples and framing.
- [x] Try [three conjectures](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#three-hypotheses-about-learning-from-ordinary-work) about retention, criticism and method change. Treat transfer as a measure. [Review the seeds](./brainstorming/README.md#what-remains-open). The Niklaus example replaces the FunSearch illustration; the revision episode replaces the hypothetical transfer test. The shorter model questions and retention example make room for the limits of finite demonstrations and the article’s own history.
- [x] Distinguish fixing a procedure from improving later inquiry. The [third hypothesis](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md#3-method-change-can-agents-discover-what-to-investigate-next) asks whether the reversal tool helped successors notice what it missed. Treat [how lessons reach later work](./brainstorming/what-to-question.md#a-possible-trio-of-predictions) as one case to explore in step 2.

### Decisions and placement

- [x] Place the finished text in Articles as the circulating lead draft. It keeps three hypotheses and measures transfer separately. A working paper or frozen publication requires a separate status decision.
- [x] Replace workshop citations with the [revision and replay case study](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md). Credit the operator and drafting agent in the article.
- [x] Retire both predecessors and redirect their addresses to the lead. The [three comparisons about retaining a theory](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md) and the [four conditions](../../theory/definitions/theory-builder.md) remain available. The old claim about prompts lacking formal semantics is not carried forward.
- [x] Leave Collins out of the article. The handover example uses Naur.

### Completed work and supporting theory

- [x] Write the [first draft](../../articles/what-should-one-generation-of-ai-agents-leave-for-the-next.md) and revise it as a candidate lead after independent reviews (`fde140ba3`).
- [x] Write [the case for weight updates based on recurring costs](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) from [its commission](./commission-for-the-note-on-weight-updates-and-cost.md). Shorten the draft’s weight-update section and link it to the cost note and the original question.
- [x] Argue that concept formation is possible without gradient descent. Done on 18 December 2026 in `d436752b3`, then refocused and retitled on 19 December 2026 (`bd4d51d99`..`994901716`; method comparison recorded in [automated vs. role-first revision episode](./automated-vs-role-first-revision-episode.md)):
  - [Generate and verify with a good oracle reaches any finite configuration](../../theory/generate-and-verify-reaches-any-finite-configuration.md): the classical CS reachability lemma. Needs no LLM, covers rules, programs, and finite-precision weights alike, and moves the dispute to verification and search cost.
  - [Manifold arguments bound LLMs as generators, not generate and verify](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md) (with [its public-discourse brief](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.brief.md)): dismantles the motte-and-bailey between sweeping headlines ([Misra's interview](../../sources/misra-why-llms-cant-discover-new-science.ingest.md)) and bare-generator manifold premises.
  - Reviewed with an Astra session in three rounds through `scripts/coordinate.py` ([first two rounds](./consensus-on-the-formation-note/), [round on the three notes](./consensus-on-the-three-notes/)), followed by full automated revision (`8ad70cff8`) and the operator-led rewrites (`bd4d51d99`..`994901716`).
- [x] Point the three older notes that called concept formation open at the new argument: the cost note and the two Bitter Lesson notes. They now say it is possible in principle and open in practice.
- [x] Operator confirmed the two consequences from [the closing message of the review](./consensus-on-the-three-notes/fable-3.md) during the 19 December rewrites (`e63eb60d9`, `4e3da8e3a`): reaching a parameter array arrives at new weights without gradient-based training (while rules/programs change no weights), and bare-model usage claims were replaced by the explicit generator-vs.-verifier composition split.
- [x] Add [mathematical discovery with a known checker](../../theory/generate-and-verify-reaches-any-finite-configuration.md#mathematical-discovery-with-a-known-checker) (`106070a01`). FunSearch illustrates the difference between checking a construction, measuring progress toward a specified goal and judging its value for other problems.
- [x] Retire the broad question (`08d877d79`). Develop the three standing questions separately, integrate independent review and update their links (`10063b071`):
  - [Search speed](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md): can guidance solve cases that would otherwise time out? Who supplied the new way to represent the problem?
  - [Validity](../../theory/questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md): what does incomplete evidence warrant? Can more search make a fallible judge more likely to accept a false claim?
  - [Prospective usefulness](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md): among ideas that already worked once, can the model identify which merit further investigation before their next uses are known?

### Remaining checks on supporting notes

- [ ] Check the [FunSearch ingest](../../sources/mathematical-discoveries-program-search-large-language-models.ingest.md) for direct support for scoring intermediate constructions before the record was broken. Retain a supporting passage or narrow the statement in the reachability note.
- [ ] Cite [LLMs can't jump](../../sources/llms-cant-jump.ingest.md) and [its reply](../../sources/hot-take-llm-can-jump.ingest.md) in the note on impossibility arguments, after reading both ingests. They pose the same relativity question as Misra.
- [ ] Add the catch on the human record to the Bitter Lesson note, as [proposed](./keeping-the-article-short.md#how-to-apply-it).
- [x] Check direct citations of the retired program and point each to the relevant comparison, framework or current program.

## 2. Connect memory research to learning how to represent knowledge

How should a learner represent knowledge for unforeseen uses when each use has a bounded context?

- [x] Explain [why the program needs memory research](./why-the-program-needs-memory-research.md). The [public topic page](../../agentic-systems/topics/memory.md) connects the program to the comparisons and asks which work each design saves.
- [x] Work through [a second discovery](./brainstorming/memory-map.md) using the lead replacement. One link found a document with three uses. A document search and a phrase search exposed different candidates. This is a retrospective example, not a test of agent initiative.
- [x] Compare delivery to an editor with delivery to a later reader. Use the [memory landscape](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) and [correction comparison](../../agentic-systems/comparisons/memory/correction-propagation.md) for design alternatives, not estimates of benefit. Apply the four use-time checks to a missed correction.
- [x] Compare the cost of recording each use, reading referring documents and searching at correction time. Distinguish software selecting a passage from an editor deciding whether to change it.
- [x] Keep the comparison in the workshop for now. The library already treats [when to supply a lesson](../../theory/promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md) and [what a linked note needs to retain](../../theory/linked-note-durable-payload-is-what-consumption-path-cannot-supply.md). The open question is [how agents improve their next choice](./brainstorming/passing-on-questions.md), not whether a link guarantees repair. Revisit a theory note if we can explain what lets them make that choice better across different cases.
**Parked in [Agent memory design](../agent-memory-design/2026-12-21-utility-of-agent-memory.md):** when is it worth paying to avoid repeated LLM inference? This investigation is not required for the rewrite. The operator declined the proposed build-dependency experiment; leave it closed.
- [ ] Decide whether this synthesis earns a separate theory note once the programme rewrite shows what remains unexplained. The operator declined the proposed build-dependency experiment because it tests only one decomposition in a large design space. Leave it closed.

## 3. Revise the articles

Revisit the order after the first two steps. The [article catalogue](../../articles/README.md) records the current drafts and their status.

- [x] Replace the former lead. The bootstrap and testing articles cover narrower questions about automating decisions.
- [ ] Present [retaining a theory](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md) as a representation choice with distinct potential benefits and costs.
- [ ] Show how [bootstrapping](../../articles/bootstrapping-autonomous-selection-based-learning.md) could change how an agent records and uses later discoveries.
- [ ] Rebuild [the software house argument](../../articles/an-automated-software-house-as-a-second-test-of-a-theory-builder.md) around knowledge needed for unforeseen changes.
- [ ] Reconcile the [earlier causal tests](../../articles/testing-whether-a-theory-builder-learns.md) with the [current testing article](../../articles/testing-autonomous-selection-based-learning.md). Check the judgment and automated-reviewer drafts for narrower wording changes. Preserve the historical survey as a dated snapshot. Update the catalogue.
- [x] Obtain operator approval to replace the lead and the research-program note.
- [ ] Decide whether to rename files. Five article files and one brief carry "theory-builder" or "selection-based-learning" in their names. A rename is a relocation and is committed alone.

## 4. Update navigation

- [ ] Check [Consult Commonplace](../../consult.md), [Agentic Systems](../../agentic-systems/README.md) and [Agent Memory](../../agentic-systems/topics/memory.md). Give readers a route between the programme, the design alternatives and the evidence about their effects.
- [x] Link the program from the root README, KB home, Articles and relevant topic guides. Keep the four-condition framework available for analyses.
- [ ] Check where representation choices belong in [the open learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).

## 5. Close the outstanding workshop work

- [x] The focus workshop closed on 18 December 2026 (step 0).
- [ ] Transfer remaining decisions from [the vocabulary workshop](../theory-building-and-selection-based-learning/README.md). Remove obsolete dependencies and close it when its own conditions hold.
- [ ] Review the two proposed method changes in the [revision episode](./automated-vs-role-first-revision-episode.md) against the [draft development skill](../../instructions/cp-skill-develop/SKILL.md). Record what remains to be carried forward.
- [ ] Retire this plan and its active-list entry once the programme, articles and navigation agree and any deferred work has a recorded home.
