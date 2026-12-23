# What research program has Commonplace actually pursued?

Workshop investigation, 2026-12-23. This is a reconstruction for the operator to challenge before commissioning a new article. It does not replace the [declared frame](../../reference/commonplace-declared-frame.md) or assign work.

**My reading:** Commonplace keeps returning to a difficulty that arises even when everyone remembers yesterday. A team has more possible questions than it can investigate, more proposed answers than it can check, and more accumulated results than it can afford to keep current. How does it decide where to spend its judgment? And how can what it discovers improve those decisions next time?

The fixed-weight essay develops the last part especially well. A program built around its four hypotheses alone would say too little about choosing problems and judging answers. Those choices determine *which* knowledge accumulates.

## What I checked

I compared earlier public statements with current question pages, operator commitments in workshops, source analyses, comparative work on other systems, retained trials, design decisions and their implementation. I looked for cases where an explanation affected a decision, a test disappointed its authors, or a working feature left the underlying question unsettled. These are selected traces, not a census of researcher time or a ranking by note count. Linked proposals and workshops show intent, not results.

Three snapshots of `kb/index.md` predate the current essay. Inspect with `git show <commit>:kb/index.md`:

- `0a1a6b79f` (March 8) calls the KB the primary testbed for studying how agents operate and improve through inspectable artifacts.
- `1f53c9c8e` (March 14) asks how to turn observations into theories useful beyond the original case. Limited context makes that valuable: an agent cannot load a case history for every new decision.
- `f35cd8b9e` (December 18) asks how to represent knowledge for unforeseen uses in language and software rules. The [operator’s December distinctions](../theory-building-and-selection-based-learning/README.md#fixed-by-the-operator) also separate learning about a subject from revising the methods used to investigate it.

The emphasis changed. The enduring ambition was already larger than maintaining a wiki. [Commonplace as an instrument](../../reference/case-studies/commonplace-as-an-instrument.md) explicitly calls this KB the first place the parts have to work together. That is a rationale for studying it, not evidence that the arrangement works elsewhere.

## Five recurring problems

These are a proposed map, not an article outline. For each, the final question identifies a comparison or missing observation. None is a reported new result.

### 1. Which problem deserves the next hour?

The [goals investigation](../goals-and-work-discovery/README.md) starts from two directions. A goal can make a neglected problem visible. A new source or surprising result can also expose a goal nobody had stated. The [economics investigation](../open-ended-work-economics/README.md) asks what further inquiry might return compared with the work it would displace. Even a perfect final check would not [choose which possibility to develop](../../theory/open-ended-improvement-allocates-search-before-evaluation.md).

In the [two concept-formation drafts](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), reviewers found local repairs. The operator’s question about the purpose of one draft changed what needed defending. Asking fresh agents to reconsider the drafts tests part of that judgment, but supplies the occasion to reconsider them. An agent can also [initiate a line of inquiry inside a task chosen by a person](../../reference/case-studies/where-change-candidates-come-from-in-commonplace.md). Credit those decisions separately.

**What would distinguish progress?** Give competing approaches the same investigation budget. Compare the problems they actually pursue, what survives closer examination and important opportunities independently noticed but missed. Counting plausible suggestions rewards indiscriminate search.

### 2. How do we get from a useful fix to an explanation we can use elsewhere?

A successful change tells us what to repeat under familiar conditions. It may leave us unable to decide what to do when the model, task or reader changes. The [experiment-design question](../../theory/questions/how-can-we-design-experiments-to-accumulate-explanatory-knowledge.md) proposes starting with a *second* decision. Which rival explanations of today’s result would recommend different actions then?

The [write-brief pilot](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md) is a particularly useful case. In the reported analysis of edits under pressure, writers without a brief broke 14 of 78 requirements that the document gave them little warning to preserve. Writers with the original brief broke 5 of 80. But a brief reconstructed from the finished document and its backlinks did nearly as well (6 of 78). Perhaps making constraints explicit at editing time mattered more than access to the original author’s words.

That last inference is fragile. Two runs asked a question instead of editing. Excluding them was chosen after unblinding; counting them as failures changes the verdict on reconstructed briefs. The pilot used ten documents and one model family. [ADR 092](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md) adopted optional briefs. The code checks the pairing (`src/commonplace/lib/validation.py`); the [editing instructions](../../instructions/cp-skill-edit/SKILL.md) tell writers to read them. Neither establishes that the author’s original intent is generally reconstructible.

**What would distinguish progress?** Compare original and reconstructed briefs *after* a revision has already erased a boundary, and decide in advance how to score a request for clarification. This is a test of retaining intent, not evidence that retained explanations generally reduce the observations needed to adapt.

### 3. What warrants accepting, narrowing or rejecting a claim?

The [epistemic stance](../../reference/epistemic-stance.md) has operational consequences. [ADR 091](../../reference/adr/091-refutation-needs-a-checkable-counterexample-corroboration-a-test.md) distinguishes the cases that inspired a claim from a test it could have failed. A checkable counterexample and an isolated report have different force. This is a documented route from philosophy of science to an authoring rule. Whether the rule improves judgment remains an empirical question.

In [one source comparison](../../theory/evidence/independent-pass-tightened-three-of-four-pirolli-verdicts.md), a separate reader reconstructed a source without seeing the target claims. A judge using that account narrowed three of four earlier verdicts. For example, support for using nearby cues did not establish that readers avoid opening the target. [ADR 081](../../reference/adr/081-literature-disposition-is-explicit-and-claim-grained.md) retains the distinction between propositions and allows separation of roles. Stricter judgments are not necessarily better judgments.

**What would distinguish progress?** Compare separated readers with a second ordinary reading on the same budget. Include genuinely supported claims as well as overclaims. Look for both misplaced confidence and needless rejection. A second question remains when there is [no decisive check](../../theory/questions/can-an-llm-judge-an-unfamiliar-claim-without-a-decisive-check.md): can a judge revise just the part the new evidence undermines?

### 4. What should travel to the next decision, in what form, at whose cost?

The [memory landscape](../../agentic-systems/comparisons/memory/agent-memory-landscape.md) compares 243 analyses, not 243 effectiveness trials. Its value here is the alternatives it exposes. A record can be available, delivered, acted on or enforced. These are different events. The [correction comparison](../../agentic-systems/comparisons/memory/correction-propagation.md) shows why updating one of them may not update the others: removing a source association can leave the prose a later reader sees intact.

Commonplace has its own example. A [validator caught a missing topic member](../../theory/evidence/tag-readme-trace-observed-causal-connection.md) that a documented search missed. Later, the operator reported that agents still searched despite an assurance of completeness. [ADR 140](../../reference/adr/140-tag-heads-are-selective.md) retired the assurance, keeping exact enumeration separate from reading guides. The first result concerned what a check could find. The later decision concerned what work readers actually skipped. They do not contradict each other.

**What would distinguish progress?** Track whether the next person or agent safely skips work, who pays to keep the result usable, and whether a correction reaches later decisions. For the stronger cumulative claim, ask whether the successor can do something new beyond the point where reconstructing the earlier work would exhaust the session.

### 5. Can investigations improve the way the community investigates?

A [paired review of twelve notes](../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md) found four warnings or failures only when reviewers read beyond the five-link limit. A fifth difference also appeared on a capped repeat. [ADR 082](../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md) moved the constraint from how much evidence a reviewer may read to how many sources an author can leave without paired quotations. [ADR 122](../../reference/adr/122-collections-set-the-unquoted-source-limit.md) put the limit under collection control. The validator enforces the declared limit (`validate_unquoted_sources`). The comparison exposed a failure of the old rule; it did not identify an optimal replacement.

Not all proposals should survive. In a [three-model comparison](../../reports/retained/revise-assessor-smaller-repair-trial-2026-11-23.md), requesting an explicit comparison with smaller repairs lengthened all six assessments without consistently improving the plans. The recommendation was to keep the existing instruction. That is useful research even though it produced no new feature.

**What would distinguish progress?** Can a later investigation find or correct a different weakness more reliably because of the earlier change? Repeating the check that accepted the first change cannot establish [compounding](../../theory/reflective-method-revision-does-not-compound-by-construction.md).

## What ties these inquiries together?

The [selection-based view](../../theory/definitions/selection-based-learning.md) asks which alternatives appeared, how they were judged and what survived to influence later work. It applies both to explanations of the subject and to the methods used to investigate it. The [six roles of knowledge in open-ended work](../../theory/open-ended-knowledge-work-shares-one-epistemic-layer-across-roles.md) add a warning: a guess that justifies spending an hour on a lead is not a result we can rely on, and a decision to follow a rule is not evidence that the rule works.

The same distinction applies to the program itself. The [Popper source analysis](../../sources/popper-epistemology-without-a-knowing-subject-1968.ingest.md) and the adopted stance give us reasons to make explanations available for criticism. The pilot and the design decisions show ways Commonplace has tried to do so. They do not show that institutional science as a whole is the best template. Making science the **primary source of methods to investigate** is the operator’s current direction, not a conclusion of those trials.

A useful rule already exists in the KB: [a shared problem tells us where to look; a shared mechanism limits what carries over](../../theory/problem-matches-guide-method-search-mechanism-matches-bound-transfer.md). A large enterprise and a laboratory both lose experienced people. Either might suggest a useful handover practice. We should ask what the successor needs to do, what made that practice work there, and what would reveal a failure here. This leaves room to invent a better arrangement for agents.

## What the next article would add

| Current fixed-weight hypothesis | Place in this broader inquiry | What it leaves open |
|---|---|---|
| Repeatedly reduce prerequisites | Carry results forward (4) | Who finds the simplifying idea (1–2)? |
| Make reuse and maintenance affordable | Carry results forward (4) | What warrants relying on a shortcut (3)? |
| Adapt with fewer observations by retaining explanations | Develop explanations (2) and carry them forward (4) | Can agents distinguish a good explanation from a persuasive story (3)? |
| Make later investigations more productive | Improve methods (5) | Who notices that a method deserves reconsideration (1)? |

All four remain untested as stated. The new article should not promise five new experiments. It needs to explain why selecting problems and judging answers deserve attention alongside memory and improvement. The costs of human judgment, the division of work between people, models and programs, and sensitivity to model changes matter **across** these inquiries.

The strongest evidence I found here concerns bounded editorial and review decisions. The weakest bridge is from those decisions to better knowledge work on a different subject. The [outside-use workshop](../first-downstream-run/README.md) describes a template, not a completed replication. A later test could carry the same choice between original and reconstructed instructions into a genuinely different work setting. This is a proposed direction, not evidence that no other field work exists.

## Questions for the operator before a brief

1. Is **choosing what to investigate** a first-class research problem alongside evaluating an answer, or should the first article assume a person sets the agenda? My recommendation is to include both. The human-led system remains valuable either way.
2. Should the program explicitly study how explanations change decisions outside the wiki? I recommend one concrete non-wiki use as a target for transfer, without claiming that transfer has occurred.
3. What should lead the next round of work: a better way of choosing investigations, a comparison of how agents judge claims, or evidence that a result transfers? I would start with an ordinary decision that we expect to recur elsewhere, state competing explanations before testing it, and retain enough to tell whether the result helps with the second decision. That would exercise several parts of the program without making the whole project wait for autonomy.
