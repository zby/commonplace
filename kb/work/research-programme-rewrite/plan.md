# Carry the research focus into the theory, articles and navigation

18 December 2026. The operator asked to keep this plan and work through it one step at a time. Codex proposed the sequence below. Fable added step 0 and five items to step 1 on the same day. Updated 19 December 2026. Step 1 is in progress.

Spelling: library notes write "research program"; this workshop's name uses "programme". Use "program" in library text.

The [root README](../../../README.md#research-how-knowledge-systems-learn-from-their-work), [KB index](../../index.md#research-how-knowledge-systems-learn-from-their-work) and [declared frame](../../reference/commonplace-declared-frame.md#research-focus) already state the agreed focus. Commonplace investigates open-ended learning in [localized forms](../../theory/definitions/representational-form.md#applying-the-labels), the natural-language and formal-symbolic forms together. Whether agents with fixed model weights can sustain improvement without an operator making the update decisions remains open.

## 0. Prerequisites

Done on 18 December 2026 by Fable (Claude Fable 5.2) at the operator's request.

- [x] Close the focus workshop. Its closing condition held. [Decisions carried from the focus workshop](./decisions-carried-from-the-focus-workshop.md) keeps the operator's fixed points, the guidance on inspection words and the record of the declined test.
- [x] Delete the vocabulary workshop's draft description. The declared frame supersedes its description, so there is no second account to keep in step. [Material from the draft description](./material-from-the-draft-description.md) keeps the two sections that nothing else covers.

## 1. Write the statement of the research program

### Next: assess the trial question and predictions

Read the [commission](./commission-for-the-draft-article.md) and [material](./material-for-the-draft-article.md) before revising. The [draft](./draft-research-article.md) is a candidate lead, not a decision to replace the current one.

- [x] Rewrite the workshop draft (`99dbff2a6`). Replace the broad concept-formation question in [Why might the weights have to change?](./draft-research-article.md#why-might-the-weights-have-to-change). Distinguish the recurring cost of using a concept from the difficulty of finding and assessing it. Explain why reachability alone settles neither. Link to the supporting notes below rather than repeating their arguments. For each addition, name what was cut.
- [x] Review the rewrite as a whole. Neon questioned whether the predictions address the difficulties raised in the first half. The [brainstorming seeds](./brainstorming/README.md) separate those gaps from questions about examples and framing.
- [x] Try [three conjectures](./draft-research-article.md#three-conjectures-about-learning-from-ordinary-work) about retention, criticism and method change. Treat transfer as a measure. [Review the seeds](./brainstorming/README.md#what-remains-open). The Niklaus example replaces the FunSearch illustration; the revision episode replaces the hypothetical transfer test. The shorter model questions and retention example make room for the limits of finite demonstrations and the article’s own history.
- [x] Distinguish fixing a procedure from improving later inquiry. The [third hypothesis](./draft-research-article.md#3-method-change-can-agents-discover-what-to-investigate-next) asks whether the reversal tool helped successors notice what it missed. Treat [how lessons reach later work](./brainstorming/what-to-question.md#a-possible-trio-of-predictions) as one case to explore in step 2.

### Decisions and placement

- [ ] Before publication, replace workshop links to the [revision episode](./automated-vs-role-first-revision-episode.md) and [replay](./historical-replay/README.md) with durable evidence if cited. Preserve [who supplied what](./brainstorming/README.md#who-supplied-what) in the article without linking into the workshop.

- [x] Merge the two workshop drafts around cumulative intellectual development. The wiki is the first realization. Distinguish the fixed-weight bet from [what stronger models can do with the same record](./brainstorming/new-uses-of-old-records.md).
- [ ] Obtain the operator’s [reserved decisions](./commission-for-the-draft-article.md#reserved-decisions): the smaller conjectures, the role of transfer, the title, audience and destination.
- [ ] Revise the draft after the ruling and place it. The operator is considering whether it replaces [the lead article](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md). Keep it short: each addition is paired with a removal, and claims that can stand alone move into theory notes. See [keeping the article short](./keeping-the-article-short.md).
- [ ] Rework or retire [the earlier programme note](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md) to agree. If it is renamed, use `commonplace-relocate-note` and commit the result alone, before any content edit. On 18 December 2026, 26 files linked to the note. Six links use anchors: `#three-conjectures` (3), `#research-program-and-development-path` (2) and `#evidence` (1). Keep those headings or update the six links.
- [ ] Remove the note's statement that a prompt program "has no formal semantics", which [another note](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) contradicts.
- [ ] Ingest Collins on tacit knowledge if the statement is to cite it. Naur on programming as theory building is already ingested and answered by two notes; see [keeping the article short](./keeping-the-article-short.md#2-a-record-built-by-participants-who-keep-learning-does-not-show-that-its-form-suffices).
### Completed work and supporting theory

- [x] Write the [first draft](./draft-research-article.md) and revise it as a candidate lead after independent reviews (`fde140ba3`).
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
- [ ] Check the notes that cite the old programme.

## 2. Connect memory research to learning how to represent knowledge

How should a learner represent knowledge for unforeseen uses when each use has a bounded context?

- [ ] Try [a second discovery](./brainstorming/passing-on-questions.md) to distinguish improving one reminder from improving how agents choose what to pass on, when and in what form.
- [ ] Use the [agent-memory landscape](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) to identify design alternatives. Its mechanism counts cannot establish how much memory helps. Connect [the four requirements for using memory](../../theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md) to [context costs](../../theory/context-efficiency-is-the-central-design-concern-in-agent-systems.md) and [degradation even when the evidence fits](../../theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md).
- [ ] Relate [changes across forms](../../theory/treat-continual-learning-as-representational-form-coevolution.md) to the [cost of alternative techniques](../decomposition-and-search/techniques-for-finding-a-better-system.md). Include the costs of keeping representations current and checking what an edit affects.
- [ ] Decide whether this synthesis earns a separate theory note once the programme rewrite shows what remains unexplained. The operator declined the proposed build-dependency experiment because it tests only one decomposition in a large design space. Leave it closed.

## 3. Revise the articles

Revisit the order after the first two steps. The [article catalogue](../../articles/README.md) records the current drafts and their status.

- [ ] Reframe [the lead](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md). Present LLM selection without a single score as one approach within the programme.
- [ ] Present [retaining a theory](../../articles/what-does-a-learning-system-gain-by-retaining-a-theory.md) as a representation choice with distinct potential benefits and costs.
- [ ] Show how [bootstrapping](../../articles/bootstrapping-autonomous-selection-based-learning.md) could change how an agent records and uses later discoveries.
- [ ] Rebuild [the software house argument](../../articles/an-automated-software-house-as-a-second-test-of-a-theory-builder.md) around knowledge needed for unforeseen changes.
- [ ] Reconcile the [earlier causal tests](../../articles/testing-whether-a-theory-builder-learns.md) with the [current testing article](../../articles/testing-autonomous-selection-based-learning.md). Check the judgment and automated-reviewer drafts for narrower wording changes. Preserve the historical survey as a dated snapshot. Update the catalogue.
- [ ] Ask the operator before editing the lead. Earlier workshops treated it as the operator's main line and gave agents no authority to change it.
- [ ] Decide whether to rename files. Five article files and one brief carry "theory-builder" or "selection-based-learning" in their names. A rename is a relocation and is committed alone.

## 4. Update navigation

- [ ] Check [Consult Commonplace](../../consult.md), [Agentic Systems](../../agentic-systems/README.md) and [Agent Memory](../../agentic-systems/topics/memory.md). Give readers a route between the programme, the design alternatives and the evidence about their effects.
- [ ] Review the [continual learning](../../tags/continual-learning-README.md), [learning theory](../../tags/learning-theory-README.md) and [theory builder](../../tags/theory-builder-README.md) entry points. Keep the four-condition framework available for analyses. Check where representation choices belong in [the open learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md). Check for concurrent edits before changing it.

## 5. Close the outstanding workshop work

- [x] The focus workshop closed on 18 December 2026 (step 0).
- [ ] Transfer remaining decisions from [the vocabulary workshop](../theory-building-and-selection-based-learning/README.md). Remove obsolete dependencies and close it when its own conditions hold.
- [ ] Review the two proposed method changes in the [revision episode](./automated-vs-role-first-revision-episode.md) against the [draft development skill](../../instructions/cp-skill-develop/SKILL.md). Record what remains to be carried forward.
- [ ] Retire this plan and its active-list entry once the programme, articles and navigation agree and any deferred work has a recorded home.
