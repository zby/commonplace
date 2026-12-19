# Carry the research focus into the theory, articles and navigation

18 December 2026. The operator asked to keep this plan and work through it one step at a time. Codex proposed the sequence below. Fable added step 0 and five items to step 1 on the same day. The next task is the research programme note.

Spelling: library notes write "research program"; this workshop's name uses "programme". Use "program" in library text.

The [root README](../../../README.md#research-how-knowledge-systems-learn-from-their-work), [KB index](../../index.md#research-how-knowledge-systems-learn-from-their-work) and [declared frame](../../reference/commonplace-declared-frame.md#research-focus) already state the agreed focus. Commonplace investigates open-ended learning in [localized forms](../../theory/definitions/representational-form.md#applying-the-labels), the natural-language and formal-symbolic forms together. Whether agents with fixed model weights can sustain improvement without an operator making the update decisions remains open.

## 0. Prerequisites

Done on 18 December 2026 by Fable (Claude Fable 5.2) at the operator's request.

- [x] Close the focus workshop. Its closing condition held. [Decisions carried from the focus workshop](./decisions-carried-from-the-focus-workshop.md) keeps the operator's fixed points, the guidance on inspection words and the record of the declined test.
- [x] Delete the vocabulary workshop's draft description. The declared frame supersedes its description, so there is no second account to keep in step. [Material from the draft description](./material-from-the-draft-description.md) keeps the two sections that nothing else covers.

## 1. Write the statement of the research program

The handoff for this step is [the commission for the draft article](./commission-for-the-draft-article.md) with [its material](./material-for-the-draft-article.md). This list tracks the work.

- [x] First draft, in `draft-research-article.md` in this directory, by an agent working from the commission. Revised as a candidate lead after independent reviews (`fde140ba3`).
- [ ] Operator rules on the three proposed conjectures (retention, criticism, transfer), on the wiki as the vehicle of the program, and on whether the result is an article for outside readers or the rewritten note.
- [ ] Revise the draft after the ruling and place it. The operator is considering whether it replaces [the lead article](../../articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md). Keep it short: each addition is paired with a removal, and claims that can stand alone move into theory notes. See [keeping the article short](./keeping-the-article-short.md).
- [ ] Rework or retire [the earlier programme note](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md) to agree. If it is renamed, use `commonplace-relocate-note` and commit the result alone, before any content edit. On 18 December 2026, 26 files linked to the note. Six links use anchors: `#three-conjectures` (3), `#research-program-and-development-path` (2) and `#evidence` (1). Keep those headings or update the six links.
- [ ] Remove the note's statement that a prompt program "has no formal semantics", which [another note](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) contradicts.
- [ ] Ingest Collins on tacit knowledge if the statement is to cite it. Naur on programming as theory building is already ingested and answered by two notes; see [keeping the article short](./keeping-the-article-short.md#2-a-record-built-by-participants-who-keep-learning-does-not-show-that-its-form-suffices).
- [x] Write the theory note on the cost form of the case for weight updates, from [its commission](./commission-for-the-note-on-weight-updates-and-cost.md). Written and compacted to about 1,000 words as [one case for continued weight updates](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md). Concept formation was extracted to a standing question (now split into [judgment](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) and [search speed](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md)).
- [x] Link the note and the question from the draft's section on why weights might have to change, and shorten that section to a statement and the two links.
- [x] Argue that concept formation is possible without gradient descent. Done on 18 December 2026 in `d436752b3`, as two notes and a revised question:
  - [Search with a good oracle reaches any concept without gradient descent](../../theory/generate-and-verify-reaches-any-finite-configuration.md): the base argument. It needs no LLM, excludes a method and not a kind of concept, and claims reachability only.
  - [Arguments that LLMs cannot form new concepts are about the model alone](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md): the reply to the manifold and interpolation arguments, with [Misra's interview](../../sources/misra-why-llms-cant-discover-new-science.ingest.md) as their clearest statement.
  - The pair of questions on [judgment](../../theory/questions/can-an-llm-recognize-a-useful-new-concept.md) and [search speed](../../theory/questions/does-llm-guidance-speed-up-the-search-for-new-concepts.md) now holds the two open problems: whether an LLM is a good oracle, and whether it makes the search fast enough.
  - Reviewed with an Astra session in three rounds through `scripts/coordinate.py`. The records are [the first two rounds](./consensus-on-the-formation-note/) and [the round on the three notes](./consensus-on-the-three-notes/).
- [x] Point the three older notes that called concept formation open at the new argument: the cost note and the two Bitter Lesson notes. They now say it is possible in principle and open in practice.
- [ ] Operator to confirm two consequences recorded in [the closing message of the review](./consensus-on-the-three-notes/fable-3.md): the base note does not rebut a requirement for weight change in general, and "LLMs were never used alone" is stated as "rarely".
- [ ] Cite [LLMs can't jump](../../sources/llms-cant-jump.ingest.md) and [its reply](../../sources/hot-take-llm-can-jump.ingest.md) in the note on impossibility arguments, after reading both ingests. They pose the same relativity question as Misra.
- [ ] Use the two new notes in the draft article's section on why weights might have to change. The section can now say that formation is possible in principle and name the two open problems.
- [ ] Add the catch on the human record to the Bitter Lesson note, as [proposed](./keeping-the-article-short.md#how-to-apply-it).
- [ ] Check the notes that cite the old programme.

## 2. Connect memory research to learning how to represent knowledge

How should a learner represent knowledge for unforeseen uses when each use has a bounded context?

- [ ] Distinguish learning what to retain, learning how to represent a particular discovery and learning how to choose representations for future discoveries.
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
- [ ] Review the [continual learning](../../tags/continual-learning-README.md), [learning theory](../../tags/learning-theory-README.md) and [theory builder](../../tags/theory-builder-README.md) entry points. Keep the four-condition framework available for analyses. Check where representation choices belong in [the open learning-loop question](../../theory/questions/what-gaps-remain-in-our-learning-loop.md). On 18 December 2026 that file held uncommitted edits by the operator; commit or coordinate before editing it.

## 5. Close the outstanding workshop work

- [x] The focus workshop closed on 18 December 2026 (step 0).
- [ ] Transfer remaining decisions from [the vocabulary workshop](../theory-building-and-selection-based-learning/README.md). Remove obsolete dependencies and close it when its own conditions hold.
- [ ] Retire this plan and its active-list entry once the programme, articles and navigation agree and any deferred work has a recorded home.
