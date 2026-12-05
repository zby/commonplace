---
type: agentic-system-analyses/types/agentic-system-reconciliation-report.md
description: "Reconciliation of Helix Foundry runtime, memory, epistemic and workflow records at fa7bf4d4f5ff513aa4288d131555930bf87447dc"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry reconciliation

## Reconciliation

**Scope.** This member connects the records of the runtime, memory,
epistemic and workflow members of this set, all at SRC-1's reviewed commit.
The runtime member was written first, and every other member cites it. The
corrected memory member also cites epistemic records
([EPI-RTE-band-precision](epistemic.md#epi-rte-band-precision),
[EPI-BAP-band-precision](epistemic.md#epi-bap-band-precision),
[EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance)).
The epistemic and workflow members cite only runtime records. Most duplicates
below therefore come from parallel declaration, not from re-declaring a
supplied record. No refusal or analyst answers were supplied to this
reconciliation. It was reconciled afresh against the current members; the
previous reconciliation served only as a baseline to recheck.

**Source reads.** None. One ambiguity carried from the earlier baseline is now
resolved inside the set: [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)
says findings "feed `suggest.SetupOf` for Founder's prompts". Read as
Founder's system prompt, that would conflict with
[MEM-ABS-founder-memory-store](memory.md#mem-abs-founder-memory-store), which
finds no retained-content injection into the system prompt. The memory
annotation on [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit) states that
`suggest.SetupOf` turns open "unmatched" findings into code-made "missing
link" suggestions within
[MEM-RTE-suggestion-feed](memory.md#mem-rte-suggestion-feed), which a person
may send to Founder as a message. On that reading the runtime phrase names
the suggestions' prompt field, and the two records do not conflict. The
runtime phrase itself does not state that scope.

### Duplicate supersessions

Amendment: [MEM-OBJ-review-label](memory.md#mem-obj-review-label) is superseded by [EPI-OBJ-review-label](epistemic.md#epi-obj-review-label)

Identity evidence: both declarations name the same table and row,
`foundry_review_labels`. Both give the same lineage: a person's verdict on a
drawn claim, or a second person's re-check, with the claim's link and
verifier score read from the current load and never from the request. Both
cite `backend/api/review_labels.go`, and both identify the runtime's
`labelDrawnClaim` as a writer. The memory declaration's distinct-identity
statement compares itself with the band-precision aggregate and its
authority path, not with the epistemic object, so a different prefix and
label are the only differences. Affected findings: none conflict. The
corrected memory consumer list (the band-precision aggregate read by the
site's `confident_claim` rule, the label API, re-check drawing and
review-card drawing; no engine or model consumer) now agrees with
[EPI-RTE-spot-check-labelling](epistemic.md#epi-rte-spot-check-labelling),
[EPI-RTE-band-precision](epistemic.md#epi-rte-band-precision) and
[EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance).
The memory authority finding (advisory per card, permissive for batch
release, no direct effect of one label) agrees with the epistemic finding
that a label changes no decision and no load, and that the aggregate is
permissive ([EPI-BAP-band-precision](epistemic.md#epi-bap-band-precision)).

Amendment: [EPI-OBJ-company-research](epistemic.md#epi-obj-company-research) is superseded by [MEM-OBJ-company-research](memory.md#mem-obj-company-research)

Identity evidence: both declarations describe the extraction model's research
over a company's fetched website pages. That research holds the company name,
a summary, a suggested name, up to five questions with best guesses and the
sources read, and it leads to a drafted goal. The epistemic declaration leaves
storage untraced ("store not traced"). The memory declaration traces it to a
`foundry_company_research` row of kind research or goal, where a goal row
stores spend only. Affected findings: none conflict. The epistemic
declaration's inclusion of `Goal` agrees with the memory finding that the
goal is returned to the person rather than stored as content.

Amendment: [EPI-RTE-company-research](epistemic.md#epi-rte-company-research) is superseded by [MEM-RTE-research-goal](memory.md#mem-rte-research-goal)

Identity evidence: both routes have the same endpoints. A company domain
becomes stored research, and a later call combines that research with the
person's answers and returns a drafted goal. Both name the extraction model
and the new-ontology wizard as trigger. Affected findings: the epistemic
route's Later read-back is `uninspected`. The memory route finds that the
goal call reads the stored research and that a submitted goal becomes the
generation's goal. Both members state that the site wizard was not read, so
both keep the same uncertainty about whether the goal reaches a generation
unedited. A located read-back beside an uninspected field is not a
disagreement. The epistemic ledger's content/update classification
(`ampliative conjecture`) and authority fields remain under the epistemic
declaration; the memory route has no counterpart fields.

Amendment: [EPI-RTE-workflow-assess](epistemic.md#epi-rte-workflow-assess) is superseded by [MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment)

Identity evidence: both routes start from a finished external-agent run that
called the ontology. Both pass through the `foundry-ask-worker` claiming due
assessments within the month's budget, run the engine's `Assess` on the run's
request, recorded calls, answer and version, store the result, and expose it
to insights and the MCP tools as untrusted. Both cite
`backend/workers/foundry-ask-worker/assess.go`,
`backend/api/workflow_insights.go` and
`backend/integration/foundry_workflows.go`. The memory member calls the runs
"use-case runs" ("the backend's workflows", shown on the Usage page); the
epistemic member calls them "workflow runs" on the Workflows pages. These are
source-native labels for one referent, distinct from the Founder automations
of [RT-CLM-workflow-approval](runtime.md#rt-clm-workflow-approval). Affected
findings: the expiry fields differ in subject, not in claim. The memory route
leaves run retention `uninspected`; the epistemic route records the insights'
day window. Both find no route from an assessment to a version change except
through a person.

### Containment without supersession

These parts are declared in analyst members without a `Part of:` line naming
their container, because the container was not a supplied record for their
author or spans another member. Each container stays valid alongside its
part. No combined record's findings become wrong once the parts are
separated.

- [EPI-OBJ-analyst-answer](epistemic.md#epi-obj-analyst-answer), the stored
  `AskResult` JSON, is a part of
  [MEM-OBJ-analyst-question](memory.md#mem-obj-analyst-question), the whole
  `foundry_questions` row that holds the result together with its thread,
  load, spend and `Seen` inputs. The part has its own check
  ([EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode)).
- [EPI-OBJ-workflow-assessment](epistemic.md#epi-obj-workflow-assessment) is
  a part of [MEM-OBJ-use-case-run](memory.md#mem-obj-use-case-run), which
  covers the use case, its runs, their recorded calls and the assessment.
- [MEM-BAP-analyst-history](memory.md#mem-bap-analyst-history) is the Analyst
  part of [RT-BAP-thread-history](runtime.md#rt-bap-thread-history). The
  runtime path names two consumers, later Founder turns and later Analyst
  questions receiving up to five earlier turns. The memory path covers only
  the second and adds grant narrowing to its horizon.
  [EPI-BAP-analyst-answer](epistemic.md#epi-bap-analyst-answer) spans this
  history channel and other consumers (the asking person, Founder and
  external clients), so it is a part of neither path.

The declared `Part of:` relations are consistent with their containers'
findings:
[MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay) and
[EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding) in
[RT-RTE-graph-load](runtime.md#rt-rte-graph-load), as two distinct parts
(replay staging and verifier scoring);
[EPI-OBJ-held-claim](epistemic.md#epi-obj-held-claim) in
[RT-OBJ-load](runtime.md#rt-obj-load);
[EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval) in
[RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement);
[EPI-RTE-advice-parse](epistemic.md#epi-rte-advice-parse) in
[RT-RTE-review-advice](runtime.md#rt-rte-review-advice);
[EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode) in
[RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask);
[EPI-RTE-founder-recommendation](epistemic.md#epi-rte-founder-recommendation)
and [WF-RTE-turn-retry](workflow.md#wf-rte-turn-retry) in
[RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn);
[MEM-RTE-helper-history](memory.md#mem-rte-helper-history) in
[RT-RTE-cli-helper-turn](runtime.md#rt-rte-cli-helper-turn); and
[WF-RTE-click-execute](workflow.md#wf-rte-click-execute) and
[WF-RTE-action-refresh](workflow.md#wf-rte-action-refresh) in
[RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card). The one
exception concerns the replay condition inside
[RT-RTE-graph-load](runtime.md#rt-rte-graph-load), retained below as an
unresolved conflict.

### Identities ruled out

- [MEM-OBJ-load-decision-list](memory.md#mem-obj-load-decision-list) and
  [RT-OBJ-review-decision](runtime.md#rt-obj-review-decision) are distinct.
  They use separate tables (`foundry_load_decisions` and
  `foundry_review_decisions`). The per-load copy has its own lifecycle
  (withdraw rows, value removals still to be sent) and its own consumer (the
  graph worker). It is not a part of the saved decision either: it holds
  copies of many decisions plus withdraw rows that no saved decision holds.
  No supersession.
- [MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry) spans the Later
  read-back of [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement)
  and part of the progression of
  [RT-RTE-graph-load](runtime.md#rt-rte-graph-load). Its trigger (a graph job)
  and selector are its own, so it is neither identical to nor a part of
  exactly one of those routes. Its finding agrees with the runtime's
  "Decisions persist and carry to later loads" and with the override force of
  [RT-BAP-review-decisions](runtime.md#rt-bap-review-decisions).
- [MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact) is
  distinct from [RT-OBJ-load](runtime.md#rt-obj-load): it is model work in
  object storage, not the graph data a load writes. The epistemic route's
  "refuted fact kept only in the artifact"
  ([EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding)) refers
  to this object, consistently with the memory finding that Foundry never
  reads its content.
- [MEM-OBJ-document-read](memory.md#mem-obj-document-read) (the stored
  output) and [EPI-RTE-document-read](epistemic.md#epi-rte-document-read) (the
  reading route) are different record kinds in a producer-product relation.
  Both describe deterministic reading, stored once and never re-read.
- [MEM-OBJ-event-piece](memory.md#mem-obj-event-piece),
  [MEM-RTE-agent-remember](memory.md#mem-rte-agent-remember) and
  [MEM-RTE-pieces-recall](memory.md#mem-rte-pieces-recall) are distinct from
  [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute). The runtime mentions
  `send_pieces` only in prose beside that route, says it is unconfirmed and
  assigns the path to the memory analyst. The memory findings agree that it
  is unconfirmed and that local setup disables API sources.
- [EPI-OBJ-rule-suggestion](epistemic.md#epi-obj-rule-suggestion) and
  [EPI-RTE-rule-suggestion](epistemic.md#epi-rte-rule-suggestion) are distinct
  from [RT-OBJ-review-advice](runtime.md#rt-obj-review-advice) and
  [RT-RTE-review-advice](runtime.md#rt-rte-review-advice). The site's
  deterministic rules are computed on read and decide whether the stored
  model advice is shown.
- [EPI-RTE-spot-check-labelling](epistemic.md#epi-rte-spot-check-labelling)
  is distinct from [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement),
  although a randomly drawn settle also writes a label through
  `labelDrawnClaim`. The memory and epistemic members both record that a
  label changes no decision and no load.
- [EPI-RTE-band-precision](epistemic.md#epi-rte-band-precision) and
  [EPI-OBJ-band-precision](epistemic.md#epi-obj-band-precision) are distinct
  from [MEM-OBJ-review-label](memory.md#mem-obj-review-label) and
  [EPI-OBJ-review-label](epistemic.md#epi-obj-review-label): the aggregate is
  computed on read from the labels and stored nowhere. The memory member
  states the same relation.
- [EPI-RTE-people-enrichment](epistemic.md#epi-rte-people-enrichment) has no
  runtime declaration. The runtime names an optional People-enrichment step
  inside [RT-RTE-graph-load](runtime.md#rt-rte-graph-load), but the epistemic
  route's owner also includes the `foundry-enrichment-worker`, so it is not a
  part of exactly that route. The memory member excludes enrichment as data
  ingestion; that is a scope choice, not a conflicting finding.
- [WF-OBJ-confirmation-binding](workflow.md#wf-obj-confirmation-binding) is
  distinct from [RT-OBJ-agent-action](runtime.md#rt-obj-agent-action). The
  binding is prepared and consumed by the confirmations service, and it is
  also used with no action row on the MCP path
  ([RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute)).
- [WF-BAP-action-result-text](workflow.md#wf-bap-action-result-text) is
  distinct from [RT-BAP-thread-history](runtime.md#rt-bap-thread-history). Its
  channel is one continuation turn's opening message; its later horizon is
  stated through the runtime path.
- [MEM-OBJ-version-suggestions](memory.md#mem-obj-version-suggestions) and
  [MEM-RTE-suggestion-feed](memory.md#mem-rte-suggestion-feed) are distinct
  from [RT-OBJ-heal-finding](runtime.md#rt-obj-heal-finding) and
  [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit). Findings are one input to
  the code-made setup suggestions (see Source reads above).
- The epistemic ledger gives [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)
  the architectural status `doctrine only`, and the runtime gives it
  `implementation conclusion status: wired`. These are different
  vocabularies. The epistemic gap field restricts its status to the engine
  audit's internals and affirms that Foundry's storage and fill handling is
  implemented. No disagreement.

### Unresolved conflicts

Unresolved conflict: [RT-RTE-graph-load](runtime.md#rt-rte-graph-load) and [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay) disagree on when saved extraction work replays. Conflicting findings: the runtime route's Later read-back states without condition that "Saved artifacts replay on resend with no model call". The memory route, declared as a part of that runtime route, finds that replay applies to refreshes, resends owed for a settled name and sample loads; that it fails when the engine, its prompts or models, or the document text changed; and that, since contract 4.17.0, resends owed only approvals stage no artifact (memory Integration issues, item 5). Evidence: the memory member cites comments in `backend/workers/foundry-graph-worker/run.go` at the `doctrine/design` layer for the replay condition; the runtime member read the graph worker only at outline level. Conclusion prevented: the set cannot state with one voice whether every resend avoids model spend, or whether a resend's facts for a document come from earlier model work, until the runtime analyst reconciles its Later read-back with the memory finding. The force of [MEM-BAP-replayed-extraction](memory.md#mem-bap-replayed-extraction) depends on that condition.

Unresolved conflict: [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn) (Delegated visibility: "Analyst questions see only their own question and history"), the workflow trace step 3 ("The Analyst sees only its own question and history"), and the memory annotation on [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask) differ on what enters the Analyst's frame. Conflicting findings: the memory annotation finds that each Analyst question also receives the version's ontology, mappings, draft and competency questions, a catalog of tables and sets, and, for non-grantees, the producing generation's goal (`backend/workers/foundry-ask-worker/run.go`). The runtime's own Delegated visibility on [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask) lists the load, question, focus and history, without excluding other inputs, and is silent on the goal. The runtime and workflow "only" phrasing is compatible with the memory finding only if "only" contrasts the Analyst with Founder's transcript; neither member states that scope. Conclusion prevented: the set's working-context account of the Analyst as an isolated frame cannot state from the runtime and workflow records which retained material is pushed into that frame, and in particular cannot state with one voice that the generation goal, which is withheld from grantees, crosses into it.

### Resolved since the earlier baseline

The earlier baseline retained a conflict over whether review labels have a
wired consumer. The corrected memory member now finds the band-precision
consumer and its permissive authority over batch release, and cites the
epistemic records for it (memory Integration issues, item 1). Its remaining
afforded-only finding is limited to the label list endpoint, which no
epistemic record contradicts. The two members now agree, and no conflict
over label consumers remains.

### Independent convergence

The following findings are reached by more than one member. All members read
the runtime member, and the memory member also read epistemic records, so
this agreement is not independent of those shared inputs.

- **Person-in-the-loop is site policy, not an invariant on every path.**
  [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute) (G2), the epistemic
  ledger's qualified mismatch on
  [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) and its
  bounded conclusion, and the memory Core ideas agree that through the MCP,
  settles, version promotion and generation answers rest on identity checks
  plus client elicitation when supported.
- **The first-draft autoload departs from the README's review claim.**
  [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload), the
  epistemic comparison for
  [EPI-CLM-draft-reviewed](epistemic.md#epi-clm-draft-reviewed) (marked
  `contradicts`) and the memory authoring table agree that a `load_when_ready`
  first draft becomes current and loads by code rule.
- **Founder never holds an executable confirmation on a person's turn.**
  [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card),
  [WF-RTE-click-execute](workflow.md#wf-rte-click-execute) and the
  operational-authority field of
  [EPI-RTE-founder-recommendation](epistemic.md#epi-rte-founder-recommendation)
  agree. The workflow member adds that storing a card does not end the turn
  in code; that is an addition, not a disagreement.
- **Founder working-context control is a code rule with a re-call reload.**
  [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn), the memory
  annotation on it and the workflow annotation on
  [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask) agree on tool-result
  stubs, budgeted dropping of whole turns, the 200-message cap and the
  Analyst as a separate frame. The Analyst frame's inputs are subject to the
  second conflict above.
- **Analyst history is at most five earlier answered turns.**
  [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask), the memory annotation
  on it, [EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode) and the
  workflow handoff table agree.
- **Spot-check labels reach a person's batch release, never the engine.**
  [MEM-OBJ-review-label](memory.md#mem-obj-review-label),
  [EPI-RTE-band-precision](epistemic.md#epi-rte-band-precision),
  [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval) and
  [EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance)
  agree; the runtime's `uninspected` label consumer on
  [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) is
  faithful uncertainty, not a disagreement.
- **No model-parameter or extraction-method update.**
  [RT-ABS-weight-updates](runtime.md#rt-abs-weight-updates), the memory
  Limitations ("no Foundry route revises an extraction method, prompt or
  policy") and the epistemic bounded conclusion (no learning, reflection or
  self-improvement attributed) agree. Each keeps these as separate,
  unattributed properties.
- **Review advice cannot settle.**
  [RT-RTE-review-advice](runtime.md#rt-rte-review-advice) (G3),
  [EPI-RTE-advice-parse](epistemic.md#epi-rte-advice-parse) and the memory
  authoring table agree that advice is stored and shown only.

### Integration-issue dispositions

The memory member's Integration issues are disposed as follows. The
epistemic and workflow members carry no Integration issues section; their
comparison notes are covered above.

1. Consumer of review labels (corrected by the memory analyst): the
   supersession of [MEM-OBJ-review-label](memory.md#mem-obj-review-label) by
   [EPI-OBJ-review-label](epistemic.md#epi-obj-review-label) stands on
   identity. The corrected consumer finding agrees with the epistemic
   records, so no conflict is retained (see Resolved since the earlier
   baseline). The runtime's `uninspected` consumer on
   [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) is
   faithful uncertainty.
2. Decision list versus review decision: identity and containment ruled out
   (see Identities ruled out). No supersession.
3. Decision carry versus settlement read-back: identity ruled out. The route
   spans two runtime routes, and its findings agree with both.
4. Withdrawal precision: [MEM-RTE-decision-withdraw](memory.md#mem-rte-decision-withdraw)
   records a withdrawal path. The runtime's Rollback field on
   [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) is
   `uninspected`, and the epistemic member states that backend reversal was
   not traced ([EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval)).
   A located path beside an uninspected field is not a disagreement. Whether
   the MCP or Founder expose withdrawal remains open in the memory member.
5. Replay precision: retained as the first unresolved conflict.
6. Provenance of shipped sample extractions: an unresolved question within
   [MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact). No
   other member addresses it. It remains a limitation on whether a sample
   load reflects the current engine.
7. Automation step memory: no member inspected the
   `foundry-automation-worker`, and
   [RT-CLM-workflow-approval](runtime.md#rt-clm-workflow-approval) is held at
   the `doctrine/design` layer for the same reason. The workflow member's
   `approveOnClick` finding for `create_workflow` and `update_workflow` cards
   agrees with the claim's click approval but does not bear on what a step
   retains between runs. This remains a shared limitation.
