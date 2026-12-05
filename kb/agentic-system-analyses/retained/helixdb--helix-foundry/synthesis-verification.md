---
type: agentic-system-analyses/types/agentic-system-verification.md
description: "Synthesis verification of Helix Foundry at fa7bf4d4f5ff513aa4288d131555930bf87447dc, judging the corrected public synthesis against the accepted runtime, memory, epistemic and workflow records and the carried verification limits"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry synthesis verification

## Verification

**Inputs and basis.** This judgment covers the handed synthesis at SRC-1's
reviewed commit. I first read it as a public reader would, without the
members' context. I then checked each substantive statement against the
records it cites, with the reconciliation's four supersessions applied. No
refusal was supplied, and the synthesis answers are empty. The previous
synthesis verification had no blockers and two limits. I reassessed both
against the current text and treated that judgment as an argument, not a
settled finding. No source file was read. Every judgment rests on the
accepted members and on the report and profile verifications.

**Previous limits.** Both earlier limits concerned compressions, and both are
now repaired in the Bounded synthesis itself:

- *Continuation after a click.* The representative workflow now says a
  continuation turn is "usually queued". It names the two cases without one: a
  helper-runtime thread with no helper online, and another turn going live
  first. This matches [WF-RTE-click-execute](workflow.md#wf-rte-click-execute).
  The Limitations row is kept. The limit is no longer warranted against the
  body text.
- *Citation check scope.* The Analyst-answer scenario now attributes the
  shape-only guarantee to "Foundry's backend". It states that the guarantee
  covers MCP, HTTP Ask and Founder consumers, and that the site's citation
  rendering was not inspected. The form-checks paragraph says the same. This
  matches [EPI-ABS-citation-crosscheck](epistemic.md#epi-abs-citation-crosscheck)
  and [EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode). The limit is
  no longer warranted.

The three limits from the attempt before that (carried decisions, the agent
deposit path, Founder's helper turns) remain repaired in the body. Their
Limitations rows remain.

**Evidence basis and boundary.** The synthesis states the source, commit,
cutoff, contract version 4.35.0 and the boundary kind
`complete artifact, partial loop`. It states the engine access gap and the
hosted, HelixDB and provider exclusions, as the boundary records them. It says
that no traces exist and that missing traces do not establish absence. Its
blanket statement that engine internals are known only from the contract
covers later engine-side sentences that are not marked one by one. One
example is the scenario sentence "Saved decisions override the engine on later
loads". The mechanism paragraph explicitly keeps that application at contract
level ([RT-BAP-review-decisions](runtime.md#rt-bap-review-decisions)). I judged
this sufficient.

**Runtime map.** Each step was checked against its cited route:

- Drafting, stored non-current versions, opaque turn state and code-timeout
  defaults match [RT-RTE-ontology-generation](runtime.md#rt-rte-ontology-generation),
  [RT-OBJ-turn-state](runtime.md#rt-obj-turn-state) and
  [RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults).
- The three ways a version becomes current match
  [RT-RTE-version-promotion](runtime.md#rt-rte-version-promotion),
  [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload) and
  [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit). The `contradicts` finding
  on [EPI-CLM-draft-reviewed](epistemic.md#epi-clm-draft-reviewed) is
  confined to the autoload path.
- The write, hold and refute cuts are marked "per contract only". This matches
  the `doctrine only` status of
  [EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding).
- The review step names three kinds of settling caller, including a
  user-authenticated MCP caller. It scopes "advice cannot settle" to the
  advisor, as G3 does.
- Questions, Founder turns and background derivations match their records.
  The statement that none of the derivations changes a version without a
  person is supported by [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit),
  [MEM-RTE-suggestion-feed](memory.md#mem-rte-suggestion-feed) and
  [MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment).

**Discriminating mechanisms.**

- *Decision carry.* The account keeps caller-made decisions beside
  person-made ones. It keeps the implemented selection at code level and the
  engine's application at contract level, as
  [MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry) does.
- *Labels.* The account keeps four findings: one label has no direct effect;
  the precision is aggregated per band over the whole ontology; the batch
  needs the Wilson bound, which by deduction means 73 labels, all right; and a
  person confirms the batch after unticking any. It keeps both qualifications
  and the `certified_acceptance` absence
  ([EPI-RTE-band-precision](epistemic.md#epi-rte-band-precision),
  [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval),
  [EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance)).
  The phrase "only acceptance found that records a named, evidence-consuming
  criterion" follows the epistemic member's wording. The same paragraph names
  `precedent` batching and its consistency criterion, and a Limitations row
  states the narrower claim, so the body does not mislead.
- *Form checks.* The form-not-truth checks match
  [EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode),
  [EPI-ABS-citation-crosscheck](epistemic.md#epi-abs-citation-crosscheck) and
  [EPI-RTE-advice-parse](epistemic.md#epi-rte-advice-parse).
- *Replay and working context.* The replay paragraph takes its conditions
  from [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay) and
  points to the conflict. The working-context paragraph keeps the Analyst
  frame's isolation from Founder's transcript apart from the unresolved list
  of frame inputs.

**Person-gating.** The covered path, the host-session assumption, the
dashboard keyword trigger, automation steps, the Codex capability surface and
the external MCP exception match G1, G2,
[RT-RTE-dashboard-autorun](runtime.md#rt-rte-dashboard-autorun),
[RT-RTE-cli-helper-turn](runtime.md#rt-rte-cli-helper-turn) and
[RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute). The MCP exception keeps
its elicitation condition. Listing the CLI helper among paths that "skip the
click" is loose: Foundry operations stay prepare-only there. However, the
next clause states that limit, and the Codex surface does reach effects
outside Foundry without a click. No conclusion changes.

**Workflow.** The account matches the workflow member's trace, handoffs,
click-time and execute-time checks, and recovery split. It also matches the
member's finding that storing a card does not end the turn in code
([WF-RTE-click-execute](workflow.md#wf-rte-click-execute),
[WF-RTE-action-refresh](workflow.md#wf-rte-action-refresh),
[WF-RTE-turn-retry](workflow.md#wf-rte-turn-retry),
[WF-BAP-action-result-text](workflow.md#wf-bap-action-result-text)).

There is one small compression. "The thread then waits for the person's next
message" is the workflow member's statement for the helper case, and the
synthesis applies it to both no-continuation cases. When another turn went
live first, that turn is running. Whether it sees the action's result was not
traced. The Limitations row already withholds that every executed card is
followed by a turn that reports its result, so I did not treat this as a
separate limit.

**Learning and self-improvement.** The synthesis states that the runtime
report assesses no theory-builder condition, criticism-driven improvement,
reflection, autonomy or self-improvement. It assigns none of them a status
and treats each as unestablished, not negative. It leads with the strongest
supported contribution, qualified by caller-made decisions. It then states
the unresolved question and the evidence that would settle it. The listed
non-changes are supported by
[RT-ABS-weight-updates](runtime.md#rt-abs-weight-updates),
[RT-ABS-heal-check](runtime.md#rt-abs-heal-check),
[EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance) and
the memory member's limitations. The trace-learning sentence marks the
profile's `"yes"` as a write-route classification, not improved capacity.

**Retrieval description.** The description says that "carried review
decisions and human labels steer later loads". For decisions, this matches
[MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry). For labels, it
drops the mediating condition. Labels affect graph writes only by opening
batch release of held claims to a person
([EPI-BAP-band-precision](epistemic.md#epi-bap-band-precision)). They never
reach the engine or its write gate
([EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance)).
The overview reuses the description without the body. A reader could
therefore infer a label feedback path into extraction, which is the very path
the body denies. This is recorded under Limits. The body is correct, so the
remaining conclusions hold.

**Scenarios.** Each scenario repeats conditions stated above with its
exceptions beside it. No ranking, adoption advice or Commonplace transfer
appears.

**Carriage of limits and conflicts.**

- Both reconciliation `Unresolved conflict:` paragraphs appear in
  Limitations.
- All ten report-verification limits appear.
- All three profile-verification limits appear. The replay row carries the
  profile's `claimed` and `not-determinable` values.
- Both previous synthesis-verification limits appear, as do the three from
  the attempt before.
- The reconciliation's remaining dispositions, sample provenance and
  automation-step memory, are carried.

Each row gives record citations, the inspected boundary, the prevented
conclusion and the resolving evidence.

**Outcome.** No blocker. One compression in the retrieval description is
carried as a limit. The remaining conclusions hold.

## Blockers

none

## Limits

- [EPI-BAP-band-precision](epistemic.md#epi-bap-band-precision),
  [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval) and
  [EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance):
  the retrieval description says that "carried review decisions and human
  labels steer later loads". Labels change graph content only through a
  person's batch release of held claims into the current load. Those releases
  then carry to later loads as decisions. Labels never reach the engine or
  its write gate. Readers of the description should withhold that spot-check
  labels feed extraction, or steer loads other than through a person's
  release decisions. The body's account of labels, decision carry and the
  unclosed `certified_acceptance` loop is unaffected.
