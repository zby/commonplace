# Carry the research focus into the theory, articles and navigation

18 December 2026. The operator asked to keep this plan and work through it one step at a time. Codex proposed the sequence below. Fable added step 0 and five items to step 1 on the same day. The next task is the research programme note.

Spelling: library notes write "research program"; this workshop's name uses "programme". Use "program" in library text.

The [root README](../../../README.md#research-how-knowledge-systems-learn-from-their-work), [KB index](../../index.md#research-how-knowledge-systems-learn-from-their-work) and [declared frame](../../reference/commonplace-declared-frame.md#research-focus) already state the agreed focus. Commonplace investigates open-ended learning in [localized forms](../../theory/definitions/representational-form.md#applying-the-labels), the natural-language and formal-symbolic forms together. Whether agents with fixed model weights can sustain improvement without an operator making the update decisions remains open.

## 0. Prerequisites

Done on 18 December 2026 by Fable (Claude Fable 5.2) at the operator's request.

- [x] Close the focus workshop. Its closing condition held. [Decisions carried from the focus workshop](./decisions-carried-from-the-focus-workshop.md) keeps the operator's fixed points, the guidance on inspection words and the record of the declined test.
- [x] Delete the vocabulary workshop's draft description. The declared frame supersedes its description, so there is no second account to keep in step. [Material from the draft description](./material-from-the-draft-description.md) keeps the two sections that nothing else covers.

## 1. Rewrite the research programme note

- [ ] Rework [the earlier programme note](../../theory/commonplace-builds-a-theory-builder-and-tests-whether-it-learns.md). Proposed title — *Commonplace investigates open-ended learning in localized forms*.
- [ ] Explain why form helps us choose what to retain before we know the questions. A stated rule gives an investigation a starting point. Establishing its consequences still depends on the question, consumer, evidence and budget.
- [ ] Separate the research scope from the mechanisms we favor. Explain what criticism, retaining explanations and reflection might contribute. Preserve useful comparisons and say what evidence would count against each conjecture. Distinguish a retained change that alters later work from evidence that the work improved.
- [ ] Use the [material from the draft description](./material-from-the-draft-description.md): the subject, method and criterion questions, what is criticized, the reflective path and learning by doing.
- [ ] State the criticism conjecture as a claim about cost. The [comparison of techniques](../decomposition-and-search/techniques-for-finding-a-better-system.md) concluded that techniques are compared by their costs. In those terms the conjecture says that, for some class of problems, deriving a change from a stated reason for a failure costs less in total than trying variants.
- [ ] Remove a known contradiction. The note says a prompt program "has no formal semantics". [Prompting changes failure diagnosis with the semantic reference](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) says otherwise.
- [ ] **Do not present the main question as a conjecture under test.** Operator, 18 December 2026: "the main question is very hard - it is hard to even state it precisely - because we don't know what is possible, we can compare it with humans - but even for humans we don't know if 'further development of the system' is possible, we don't even know what is 'further development', we don't know what tasks the future system is supposed to have". The question of sustained improvement without an operator orients the work. It has no stated target to test against.
- [ ] **Make the LLM wiki part of the programme.** Operator, 18 December 2026: "we need to incorporate the llm-wiki idea into the program". The root README and the KB index describe Commonplace as an LLM wiki that a person and their agents maintain together. The old note mentions the wiki only as a practical goal beside the research. Proposed by Fable, not adopted: present the wiki as the vehicle of the programme, for four reasons. It is a record in localized forms. People use it for their own work, so real use supplies the problems. It keeps its own review instructions beside its notes, which is what lets use change the method. And it is useful without any learning, so the programme does not depend on its conjectures succeeding. See [how the framing fits the bootstrap](./the-learning-that-science-requires-of-its-participants.md#how-this-fits-the-bootstrap-through-an-llm-wiki).
- [ ] **Keep no more than three main conjectures.** Operator, 18 December 2026. Ten candidates and Neon's four are in the [consultation](./consultation-on-the-framing.md). Proposed by Fable, not adopted, each tied to what the wiki does:
  1. **Retention.** What the wiki retains can be kept usable as it grows. Reorganizing notes into better abstractions and [codifying](../../theory/definitions/codification.md) repeated judgments into checks keep the cost of each use within reliable bounds, where a store that only appends plateaus. This merges Neon's first and fourth and the old persistence conjecture. Counts against it: cost of use that keeps growing with size despite reorganization, loaded and well-formed definitions that are still not applied, or reorganization that costs more than it saves.
  2. **Criticism.** A stated reason for a failure, directed at a stated part, makes the next improvement cheaper to find than generating variants and selecting by score. This merges the old criticism and addressability conjectures and Neon's second and third. Counts against it: recorded reasons that later changes do not use, or changes derived from a reason that are reverted as often as changes that were not.
  3. **Transfer.** The decisions about what to change can move from the operator to agents one kind at a time, including kinds that had not already stabilized. This is the conjecture of the [bootstrapping article](../../articles/bootstrapping-autonomous-selection-based-learning.md#the-bootstrap), with its failure condition: the kinds of update that pass the removal test stop growing, or stay confined to decisions that had already stabilized.

  Three conjectures keep the inbound anchor `#three-conjectures` valid. None of the three answers the strongest objection from the consultation, who discovers and corrects a defective standard of success. That is the far end of the third and belongs to the orienting question; the note should say so.
- [ ] **State the opposing position in its cost form.** Both consulted models found it stronger than the quoted claim about concept formation: experience in weights is active on every call, and experience in text helps only if something triggers its use; a learner that changes absorbs lower layers of a concept and keeps working memory free.
- [ ] **Ingest before citing.** Naur on programming as theory building, Collins on tacit knowledge and FunSearch were named in the consultation. The library has an ingest only for FunSearch.
- [ ] **Say what evidence the programme has.** The operator declined the build-dependency test, and the [worked case on real prompts](../decomposition-and-search/README.md#next-measure-the-costs-for-a-store-of-prompts) is not authorized. The sources left are the map of existing designs, explanations of their limits and recorded episodes from using Commonplace. For each conjecture, say which of these could count against it. If none can, say the conjecture is currently untested. This is an agent's concern (Fable), raised on 18 December 2026; the operator has not ruled on it.
- [ ] Rename with `commonplace-relocate-note` and commit the result alone, before any content edit. On 18 December 2026, 26 files linked to the note. Six links use anchors: `#three-conjectures` (3), `#research-program-and-development-path` (2) and `#evidence` (1). Keep those headings or update the six links.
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
