---
type: agentic-system-analyses/types/agentic-system-verification.md
description: "Report verification of Helix Foundry's runtime, memory, epistemic, workflow and reconciliation members at fa7bf4d4f5ff513aa4288d131555930bf87447dc"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry report verification

## Verification

**Inputs and basis.** This judgment covers the runtime, memory, epistemic,
workflow and reconciliation members at SRC-1's reviewed commit, judged afresh.
The structural report-check is `none`. No refusal was supplied. The memory
answers carry one `corrected` answer to the previous verification's single
blocker; the runtime, epistemic and workflow answers are empty. The previous
verification was treated as an argument, not as a settled judgment. The frozen
checkout registered in the boundary was read directly for the claims and
omission questions below. No other source was read.

**Boundary fit.** The boundary classifies the target as a
`memory/knowledge/context-engineering system` with boundary kind
`complete artifact, partial loop`, because the ontology-agent engine is a
separately built image whose source is absent
([RT-CMP-ontology-agent](runtime.md#rt-cmp-ontology-agent)). Every member
keeps engine-internal behaviour (drafting, extraction, verification, Ask,
Audit, Assess, replay inside the engine) at the `doctrine/design` layer and
Foundry's handling at `implementation`. No member claims an observed run, and
every operation and activation status is `uninspected`. The classification
and the evidence-layer split hold.

**The corrected memory blocker.** The previous blocker said the memory member
gave review labels no wired behavioural consumer. The corrected
[MEM-OBJ-review-label](memory.md#mem-obj-review-label), the Read-back table
and paragraph, Core ideas, the settlement annotation and Integration issues
item 1 now record the band-precision consumer. I rechecked the source.
`FoundryReviewPrecision` in `backend/store/foundry_review_cards.go` counts
each place's first random label per score band, filtered by `ontology_id` and
`drawn='random'` only:

> FROM foundry_review_labels WHERE ontology_id=? AND drawn='random') t
> --- `backend/store/foundry_review_cards.go`

`adviseClaim` in `src/web/areas/reviews/advice.ts` returns a
`confident_claim` suggestion when the band is mostly right, and a batch key
only when the Wilson lower bound is at least `BATCH_LOWER` over at least
`BATCH_LABELS` labels. `batchOf` and the `batch` action in
`src/web/areas/reviews/walk.ts` send every card the batch takes, and
`drawnLike` keeps drawn spot checks out. The correction is accurate, and its
dependent passages are consistent. The remaining "afforded, not wired" finding
is limited to the label list endpoint. The previous blocker is dropped. The
reconciliation's supersession of
[MEM-OBJ-review-label](memory.md#mem-obj-review-label) by
[EPI-OBJ-review-label](epistemic.md#epi-obj-review-label) rests on the same
table, writer and lineage. It is accepted.

**Consequential claims traced independently.**

- *Version promotion without a person.* The only statements that set
  `current_version_id` in `backend/` (tests excluded) are in
  `backend/store/ontology_versions.go` (the API's compare-and-set),
  `backend/store/ontology_generations.go` (the first-draft autoload) and
  `backend/store/foundry_heal_fills.go` ("Add this link", after a person
  presses it). This matches
  [RT-RTE-version-promotion](runtime.md#rt-rte-version-promotion),
  [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload) and
  [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit). The `contradicts` marker
  on [EPI-CLM-draft-reviewed](epistemic.md#epi-clm-draft-reviewed) is
  supported. The overdue-defaults timeout reads the configurable
  `foundry.ontology.answer_days`, whose shipped default is 7
  (`backend/config/config.go`). This supports
  [RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults).
- *Founder's closed tool list.* The `Tools` map in `backend/agent/tools.go`
  leaves out `execute_operation`, `send_pieces`, `cancel_question` and the
  use-case tools, and keeps `helix_foundry_recall` read-only. Its only other
  writes are question creation through `helix_foundry_ask`, a workflow turn's
  report and asking the person, none of which changes retained knowledge.
  This supports G1 on the person's path,
  [MEM-ABS-founder-memory-store](memory.md#mem-abs-founder-memory-store) and
  the use-case exclusion in
  [MEM-OBJ-use-case-run](memory.md#mem-obj-use-case-run). The external MCP
  path ([RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute)) and its
  elicitation dependence were accepted from the cited
  `backend/integration/elicit.go` passage.
- *Analyst answer check.* `DecodeAskResult` in `backend/ontologyagent/ask.go`
  refuses an answered result only when `raw.Citations` is `nil`, so an empty
  list passes. This supports
  [EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode) and
  [EPI-ABS-citation-crosscheck](epistemic.md#epi-abs-citation-crosscheck)
  within its searched files.
- *Batch threshold.* With every label right, `wilsonLower` reduces to
  n/(n + 1.96²), which is below 0.95 at 72 of 72 and reaches it at 73 of 73.
  The epistemic deduction that a band needs at least 73 labels, all right,
  holds. So does its scope mismatch: precision is pooled per ontology, and
  the batch key is per link and band.
- *Replay and resend.* The `stage` comment in
  `backend/workers/foundry-graph-worker/run.go` states that a resend's
  documents owed only approvals stage no artifact, that name resends replay
  the commit's model work, and that refreshes replay unless the engine, its
  prompts or models, or the document text changed. This supports
  [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay).
- *Analyst frame inputs.* The Ask request built in
  `backend/workers/foundry-ask-worker/run.go` sets the focus, the catalog,
  the grantee visibility and the history, and sets the generation goal for
  non-grantees:

  > req.Goal = *gen.Goal
  > --- `backend/workers/foundry-ask-worker/run.go`

  This supports the memory annotation on
  [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask).

**Records, anchors, statuses and relations.** All records were checked for
SRC-1 anchors, one controlled conclusion status per layer on every route,
evidence-layer labelling and limits beside claims. The absences
[RT-ABS-weight-updates](runtime.md#rt-abs-weight-updates),
[RT-ABS-heal-check](runtime.md#rt-abs-heal-check),
[MEM-ABS-founder-memory-store](memory.md#mem-abs-founder-memory-store),
[MEM-ABS-vector-retrieval](memory.md#mem-abs-vector-retrieval),
[EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance) and
[EPI-ABS-citation-crosscheck](epistemic.md#epi-abs-citation-crosscheck) each
name a searched boundary and query and do not claim engine or provider
internals. The declared `Part of:` relations were checked for containment and
hold: [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay) and
[EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding) in the
graph-load route; [EPI-OBJ-held-claim](epistemic.md#epi-obj-held-claim) in
the load; [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval) in
settlement; [EPI-RTE-advice-parse](epistemic.md#epi-rte-advice-parse);
[EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode);
[EPI-RTE-founder-recommendation](epistemic.md#epi-rte-founder-recommendation);
[MEM-RTE-helper-history](memory.md#mem-rte-helper-history); and
[WF-RTE-click-execute](workflow.md#wf-rte-click-execute),
[WF-RTE-action-refresh](workflow.md#wf-rte-action-refresh) and
[WF-RTE-turn-retry](workflow.md#wf-rte-turn-retry). The reconciliation's
containment notes without `Part of:` lines are consistent. All four
supersessions were checked against their identity evidence and accepted.
The use-case source confirms that "use cases" are "the backend's workflows",
so the assessment pair shares one referent. The ruled-out identities were
checked and hold.

**Unresolved conflicts: dispositions.** Both retained conflicts are settled
by the frozen source in favour of the memory account, as traced above. The
runtime analyst did not revise either field.

1. *Replay condition* ([RT-RTE-graph-load](runtime.md#rt-rte-graph-load)
   versus [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay)).
   The runtime phrase is right that a resend needs no model call. It is
   overbroad in implying that saved artifacts replay on every resend, and it
   omits refresh replay and replay failure. The error is in one field, and the
   memory route carries the correct conditions, so it is a limit.
2. *Analyst frame inputs* ([RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn),
   workflow trace step 3, memory annotation on
   [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask)). "Only their own
   question and history" holds only as a contrast with Founder's transcript,
   which does not enter the frame. The isolated-frame conclusion stands and
   the complete input list is in the memory annotation, so this is a limit.

**Omission questions selected.** Questions were chosen by the central
conclusions they could change: person-gating of knowledge changes, label and
batch authority, and trace-fed retained results.

- *Does any other path make a version current without a person?* Search
  basis: every statement setting `current_version_id` in `backend/`. No,
  beyond the recorded paths.
- *Does Founder hold an unconfirmed knowledge-writing tool?* Search basis:
  `Tools` and its exclusion comment in `backend/agent/tools.go`. No.
- *Is measured held-claim batching the only batch disposition in the review
  walk?* Search basis: every `batchKey` assignment in
  `src/web/areas/reviews/advice.ts` and the batch action in
  `src/web/areas/reviews/walk.ts`. No. The `precedent` rule also gives a
  batch key for name cards when every earlier resolve of that type and name
  was the deciding person's own and chose the same:

  > A repeat of the person's own choice
  > --- `src/web/areas/reviews/advice.ts`

  The epistemic member mentions `repeat` strength but declares only the
  measured held-claim batch. This is recorded as a limit, below.
- *Are assessed runs only external agents' runs?* Search basis: the use-case
  types in `backend/integration/foundry_workflows.go` and the header of
  `backend/workers/foundry-ask-worker/assess.go`. No. A use case of origin
  `workflow` is made by Foundry to record the runs of an automation, and
  Foundry starts and finishes those runs:

  > Foundry made it to record the runs of a workflow
  > --- `backend/integration/foundry_workflows.go`

  The assessor does not filter by origin. This is recorded as a limit, below.

The search stopped there. Both omissions leave the central conclusions
intact. Every batch still needs a person's confirm. Assessments still reach
no version change without a person. The remaining uninspected areas are
already declared, each with the conclusion it prevents, in at least one
member: the automation worker, the Slack surfaces, the syncers, enrichment
matching, the site wizard and the per-operation `Execute` bodies. Further
inspection could add inventory detail. It is unlikely to change person-gating
on the site, the MCP and autoload exceptions, the read-back routes or the
warrant routes. Unsearched behaviour in those areas is not evidenced absence.

**Workflow member.** The selected Founder-action workflow is justified, since
it is the only multi-step workflow whose model steps all run in this
repository. Its handoff table, verification points and recovery account
agree with [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card)
and [WF-RTE-click-execute](workflow.md#wf-rte-click-execute). Its finding
that storing a card does not end the turn in code adds to the runtime account
and does not contradict it. Its use of "workflow" for the traced Founder
action is distinct from the backend's use-case "workflows" and from Founder
automations. The member keeps these apart.

## Blockers

none

## Limits

- [RT-RTE-graph-load](runtime.md#rt-rte-graph-load) and
  [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay): the
  runtime Later read-back says that saved artifacts replay on resend. The
  source shows three conditions. Resends owed only approvals stage no
  artifact. Name resends and refreshes replay saved work. Replay fails when
  the engine, its prompts or models, or the document text changed. Readers
  should take the replay conditions from the memory route and withhold any
  inference that every resend replays saved model work. The force of
  [MEM-BAP-replayed-extraction](memory.md#mem-bap-replayed-extraction) holds
  only under those conditions.
- [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn) and
  [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask): the runtime's and the
  workflow trace's "Analyst questions see only their own question and
  history" is incomplete. The Ask request also carries the version's
  ontology and mappings, a catalog of tables and sets, the focus and, for
  non-grantees, the producing generation's goal, as the memory annotation
  records. Withhold any reading that the Analyst frame receives no retained
  material beyond history. Its isolation from Founder's transcript stands.
- [EPI-RTE-rule-suggestion](epistemic.md#epi-rte-rule-suggestion) and
  [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval): the
  epistemic member declares only the measured held-claim batch. The site's
  `precedent` rule also lets a person resolve many name cards in one batch
  action when every earlier resolve of that type and name was their own and
  chose the same. That criterion is the person's own consistency, not
  measured precision. Withhold any inference that measured `confident_claim`
  batching is the walk's only batch disposition, and that every batched graph
  write rests on spot-check labels. The finding that the measured batch is
  the only acceptance with an evidence-consuming precision criterion still
  holds.
- [MEM-OBJ-use-case-run](memory.md#mem-obj-use-case-run),
  [MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment) and
  [EPI-RTE-workflow-assess](epistemic.md#epi-rte-workflow-assess): both
  members describe assessed runs as external agents' runs. Foundry also
  makes use cases of origin `workflow` that record its own automation runs,
  and the assessor does not filter by origin. Withhold any conclusion that
  only external agents' traces feed assessments. The conclusions that
  assessments are advisory and reach no version change without a person are
  unaffected.
- [RT-CMP-ontology-agent](runtime.md#rt-cmp-ontology-agent),
  [EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding) and
  [MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry): the engine's
  source is outside the boundary. How facts are verified, held or refuted,
  how decisions and replayed work are applied, and how Ask uses history and
  goal are supported only at the `doctrine/design` layer. Withhold
  implementation-level conclusions about the engine's write gate and answer
  production.
- [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute) and
  [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement): the hosted
  host's session and OAuth code is excluded. Withhold any conclusion that
  hosted MCP callers settling reviews or promoting versions are always
  people.
- [RT-CLM-workflow-approval](runtime.md#rt-clm-workflow-approval) and
  [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card): the
  `foundry-automation-worker`, the Slack bot's proposal path, the syncers,
  People-enrichment matching and the site wizard were not inspected.
  Withhold four conclusions:
  - what unattended automation steps run, or retain between runs, beyond
    owner-approved specs;
  - row-level lineage before the engine;
  - the binding warrant of enriched profiles;
  - whether a drafted goal reaches a generation unedited.
- [MEM-RTE-decision-withdraw](memory.md#mem-rte-decision-withdraw): whether
  the MCP or Founder expose decision withdrawal was not traced, and the
  runtime's rollback field on settlement stays `uninspected`. Withhold
  conclusions about agent-driven reversal of review decisions.
- [MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact): the
  provenance of the shipped sample extractions is not recorded. Withhold
  conclusions that a sample load's facts reflect the current engine.
- [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn),
  [WF-RTE-click-execute](workflow.md#wf-rte-click-execute) and
  [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval): no run
  traces or experiments are registered. Withhold every conclusion about
  operation, model compliance, people's use of cards and suggestions,
  whether any band reaches the batch bound, and the precision or benefit of
  any evaluator.
