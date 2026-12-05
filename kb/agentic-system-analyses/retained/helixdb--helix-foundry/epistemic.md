---
type: agentic-system-analyses/types/agentic-system-epistemic-report.md
description: "Epistemic routes of Helix Foundry at fa7bf4d4f5ff513aa4288d131555930bf87447dc: engine verifier holding, human spot-check precision and batch approval, rule and model review advice, Analyst answer checks, workflow assessments and acquisition paths"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry epistemic report

## Source-and-claim boundary

**Analysis question.** How does Helix Foundry acquire or produce truth-apt
content about a company's data (graph facts, held claims, review choices,
answers, assessments)? What checks that content, who grants reliance on it,
and how does a result change later behavior?

**Declared scope.** The boundary member fixes the target as a
`memory/knowledge/context-engineering system` with boundary kind
`complete artifact, partial loop`. All evidence comes from SRC-1 at the
reviewed commit, as registered in the boundary's Source register. This
member does not copy that register. Three exclusions limit conclusions here:

- *Ontology-agent engine source (access gap).* Drafting, document
  extraction, the verifier's scoring, held-claim criteria, the Analyst tool
  loop, `Audit`, `Check` and `Assess` internals are known only from the
  vendored contract (`doctrine/design`). This prevents any implementation
  conclusion about how graph facts are checked before they are written.
- *Hosted Helix (deliberate exclusion).* Hosted session semantics are
  excluded. This prevents deciding whether hosted MCP callers settling
  reviews are always people.
- *No execution evidence.* No traces or experiments are registered. No
  route below is `observed`. No precision, accuracy or benefit figure is
  available for any evaluator.

**Supplied versus direct.** The runtime member supplies the route skeleton.
This member re-read the cited Foundry code and newly inspected these files,
all at the reviewed commit:

- spot-check labels and precision: `backend/api/review_labels.go`,
  `backend/store/model/foundry_review_labels.go`,
  `backend/store/foundry_review_cards.go` (precision query)
- the site's review rules: `src/web/areas/reviews/advice.ts`,
  `src/web/areas/reviews/spot-checks.tsx` (header) and
  `src/web/areas/reviews/batch-dialog.tsx` (header)
- review cards and model advice: `backend/reviewcards/reviewcards.go`,
  `backend/reviewcards/build.go` (parts), `backend/reviewadvice/reviewadvice.go`
  and `backend/reviewadvice/prompt.go` (system prompt and `Parse`)
- Analyst answers: `backend/ontologyagent/ask.go` (`DecodeAskResult`) and
  `backend/workers/foundry-ask-worker/run.go` (result handling)
- workflow assessments: `backend/workers/foundry-ask-worker/assess.go`
  (header), `backend/api/workflow_insights.go` (outline) and
  `backend/integration/foundry_workflows.go` (assessment output)
- acquisition: `backend/companyresearch/companyresearch.go` (header),
  `backend/enrichment/gate.go` and `backend/enrichment/people.go` (outline),
  and `backend/document/read/read.go` (header)
- the vendored engine contract: `backend/pb/proto/ontology_agent/v1/agent.proto`
  in full, and the `extract_request.json` and `extract_result.json` schemas
- Founder and heal: `backend/agent/prompt.go` (review instructions) and
  `backend/api/ontology.go` (`setCurrentFilling`)

**Assessed route families.** The assessed families are:

- engine extraction and verification, as contract only
- review settlement and held-claim release
- human spot-check labelling and band precision
- rule suggestions and batch approval in the review walk
- model review advice and its parser
- Founder's review recommendations
- Analyst answers and Foundry's check of them
- workflow-run assessments
- self-healing audit findings and "Add this link"
- acquisition: connectors, file reading, People enrichment and company research

**Unassessed or thinly assessed families.** Each limit and the conclusion it
prevents:

- *Connector and syncer row acquisition* (`backend/connector/`,
  `backend/syncer/`) was not traced line by line. This prevents conclusions
  about row-level transformations before the engine reads rows.
- *People enrichment matching* (`backend/enrichment/`) was read at outline
  level. This prevents conclusions about how strictly a provider profile is
  bound to a person before its rows load.
- *Company research consumption in the wizard* (`src/`) was not traced.
  This prevents deciding whether the drafted goal reaches a generation
  unedited.
- *The site's citation rendering* was not inspected. This prevents deciding
  whether the site checks citation markers against recorded evidence.
- *Slack surfaces* (`backend/slack/`, `backend/slackbot/`) were not inspected.

**System knowledge-production or warrant claims.** The source makes these
claims:

- [RT-CLM-traced-values](runtime.md#rt-clm-traced-values): every value keeps
  its row or document quote.
- [RT-CLM-values-wait-review](runtime.md#rt-clm-values-wait-review): values
  documents disagree on wait for a person.
- [EPI-CLM-cited-answers](#epi-clm-cited-answers): questions get cited answers.
- [EPI-CLM-draft-reviewed](#epi-clm-draft-reviewed): a person reviews a draft
  and makes a version current.
- [EPI-CLM-labels-inert](#epi-clm-labels-inert): spot-check labels measure
  precision and are read into nothing else.
- [RT-CLM-workflow-approval](runtime.md#rt-clm-workflow-approval) is
  operational, not a warrant claim.

**Coverage.**

| Entry point or operation | Source path | Records covering it | Exclusion or uninspected reason and conclusion prevented |
|---|---|---|---|
| Engine `Ingest`/`Extract` and verifier | `backend/pb/proto/ontology_agent/v1/schema/extract_request.json` | [RT-RTE-graph-load](runtime.md#rt-rte-graph-load), [EPI-RTE-verifier-holding](#epi-rte-verifier-holding) | Engine source absent: verifier criteria and scores are contract-level only |
| Settle a review (single or batch) | `backend/api/review_decisions.go` | [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement), [EPI-RTE-batch-approval](#epi-rte-batch-approval) | Reversal of a decision not traced (supplied limit) |
| Spot-check labels | `backend/api/review_labels.go` | [EPI-RTE-spot-check-labelling](#epi-rte-spot-check-labelling) | none |
| Band precision | `backend/store/foundry_review_cards.go` | [EPI-RTE-band-precision](#epi-rte-band-precision) | none |
| Rule suggestions | `src/web/areas/reviews/advice.ts` | [EPI-RTE-rule-suggestion](#epi-rte-rule-suggestion) | Card building in `src/web/areas/reviews/cards.ts` not read |
| Model review advice | `backend/reviewadvice/prompt.go` | [RT-RTE-review-advice](runtime.md#rt-rte-review-advice), [EPI-RTE-advice-parse](#epi-rte-advice-parse) | Advisor worker loop read at doc-comment level (supplied limit) |
| Founder recommendation on a card | `backend/agent/prompt.go` | [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn), [EPI-RTE-founder-recommendation](#epi-rte-founder-recommendation) | Model compliance unobserved |
| Analyst `Ask` result | `backend/ontologyagent/ask.go` | [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask), [EPI-RTE-answer-decode](#epi-rte-answer-decode), [EPI-ABS-citation-crosscheck](#epi-abs-citation-crosscheck) | Engine answer generation absent; site rendering uninspected |
| Workflow assessment | `backend/workers/foundry-ask-worker/assess.go` | [EPI-RTE-workflow-assess](#epi-rte-workflow-assess) | Engine `Assess` internals absent |
| Heal audit and "Add this link" | `backend/api/ontology.go` | [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit), [RT-ABS-heal-check](runtime.md#rt-abs-heal-check) | `Audit` internals contract-level |
| Version promotion, first-draft load, overdue defaults | `backend/api/ontology.go` | [RT-RTE-version-promotion](runtime.md#rt-rte-version-promotion), [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload), [RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults) | Supplied runtime findings, re-read at handler level only |
| Engine certified acceptance | `backend/pb/proto/ontology_agent/v1/schema/extract_request.json` | [EPI-ABS-certified-acceptance](#epi-abs-certified-acceptance) | none |
| File reading | `backend/document/read/read.go` | [EPI-RTE-document-read](#epi-rte-document-read) | Per-format readers not traced |
| People enrichment | `backend/enrichment/people.go` | [EPI-RTE-people-enrichment](#epi-rte-people-enrichment) | Match acceptance uninspected |
| Company research | `backend/companyresearch/companyresearch.go` | [EPI-RTE-company-research](#epi-rte-company-research) | Wizard consumption uninspected |
| Connector rows, syncers | `backend/connector/` | none | Uninspected: row-level lineage before the engine not established |
| MCP `send_pieces` / `recall` | `backend/integration/foundry_event_sources.go` | [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute) | Owned by the memory analyst; not traced here |

## Epistemic-object inventory

| object ID | candidate truth-apt content or none | claimed role | evidence source ID and local anchor | gap/limit |
|---|---|---|---|---|
| [RT-OBJ-load](runtime.md#rt-obj-load) | Accepted graph facts with row or quote evidence: "entity X has property P = v", "X is linked to Y by L" | What the Analyst, Founder and MCP read as the company's data | SRC-1 `backend/pb/proto/ontology_agent/v1/agent.proto` | Whether each fact really carries a row or a quote is engine-internal |
| [EPI-OBJ-held-claim](#epi-obj-held-claim) | One statement the verifier doubted, with its quote and score | Kept out of the graph until a person releases it | SRC-1 `backend/reviewcards/reviewcards.go` | Holding criteria beyond score bands are engine-internal |
| [RT-OBJ-review-decision](runtime.md#rt-obj-review-decision) | A person's resolve, chosen value, release or reject | Overrides the engine on later loads | SRC-1 `backend/api/review_decisions.go` | Reversal not traced |
| [EPI-OBJ-review-label](#epi-obj-review-label) | A person's verdict (right or wrong) on one drawn claim, or a re-check of another's verdict | Measures precision | SRC-1 `backend/store/model/foundry_review_labels.go` | No inter-rater protocol beyond the re-check sample |
| [EPI-OBJ-band-precision](#epi-obj-band-precision) | "Of the random labels in score band b, r of n were right" | Shown as a table; gates rule suggestions and batching | SRC-1 `backend/store/foundry_review_cards.go` | Pooled across loads, versions, links, verifier models and prompt versions |
| [EPI-OBJ-rule-suggestion](#epi-obj-rule-suggestion) | "This card's choice is c", from fixed rules | Founder's suggestion on a review card | SRC-1 `src/web/areas/reviews/advice.ts` | Computed on read, stored nowhere |
| [RT-OBJ-review-advice](runtime.md#rt-obj-review-advice) | The verify model's pick of an offered choice, with cited evidence and a rationale | Shown on abstained cards as unmeasured | SRC-1 `backend/reviewadvice/prompt.go` | Correctness of picks unmeasured |
| [EPI-OBJ-analyst-answer](#epi-obj-analyst-answer) | An answered question's blocks with citation markers, or a `cannot_answer` reason and gap | A cited answer for a person or agent | SRC-1 `backend/ontologyagent/ask.go` | Answer production is engine-internal |
| [EPI-OBJ-workflow-assessment](#epi-obj-workflow-assessment) | A model's verdict on how much the ontology helped a run's answer, its claims, gaps and suggestions | Feeds workflow insights | SRC-1 `backend/workers/foundry-ask-worker/assess.go` | Assess internals engine-side |
| [RT-OBJ-heal-finding](runtime.md#rt-obj-heal-finding) | "Reviews of these documents report relationship R that no link covers", with support counts | Suggestions page; may lead to "Add this link" | SRC-1 `backend/pb/proto/ontology_agent/v1/agent.proto` | Mining is engine-internal |
| [RT-OBJ-ontology-version](runtime.md#rt-obj-ontology-version) | Types, links, rules and mappings: a structured account of what the company's data holds | Determines what is loaded and askable | SRC-1 `backend/store/ontology_generations.go` | Drafting is engine-internal |
| [EPI-OBJ-company-research](#epi-obj-company-research) | Company name, summary, best guesses to questions, a drafted goal | Starts a new ontology's wizard | SRC-1 `backend/companyresearch/companyresearch.go` | Consumption uninspected |
| [RT-OBJ-founder-transcript](runtime.md#rt-obj-founder-transcript) | Founder's model-written answers and recommendations | Conversation context within a thread | SRC-1 `backend/agent/transcript.go` | No retention as graph knowledge |

## Authority-route ledger

Route ID: [EPI-RTE-verifier-holding](#epi-rte-verifier-holding)
Route function: `check/evidence production`
Architectural status: `doctrine only`
Object/candidate ID: candidate facts of a document extraction, giving accepted facts in [RT-OBJ-load](runtime.md#rt-obj-load) and [EPI-OBJ-held-claim](#epi-obj-held-claim)
Content/update relation: `truth-apt transformation: indeterminate` (whether extraction preserves a document's meaning or adds to it cannot be established without the engine's source or traces)
Transition or check target: each extracted fact against its document text
Evaluator/condition and domain: the workspace's verify model, scoring each fact; domain is one document's statements under the version's links
Activation and timing: during `Extract`, per document, before its commit
Possible or observed result: accepted at the bar (0.9 band), held from 0.6, refuted below 0.6 and kept only in the artifact; nothing observed
Implemented force: enforcing within the engine, per contract
Epistemic authority and scope: an accepted fact is served as graph data; a score is the verifier model's judgement, not a measured probability
Operational authority: decides whether a fact is written to the load, held for review, or dropped
Behavioral-authority path: consumer is the load's readers (Analyst, Founder, MCP); channel is the graph; force is enforcing; horizon is the load's life
Evidence: SRC-1 `backend/pb/proto/ontology_agent/v1/schema/extract_request.json`, `backend/pb/proto/ontology_agent/v1/schema/extract_result.json`
Claim IDs: [RT-CLM-traced-values](runtime.md#rt-clm-traced-values), [RT-CLM-values-wait-review](runtime.md#rt-clm-values-wait-review)
Mismatch marker: none
Gap/limit: the verifier prompt, the exact bar and the conflict rules are engine-internal

Route ID: [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement)
Route function: `disposition/acceptance`
Architectural status: `implemented`
Object/candidate ID: [EPI-OBJ-held-claim](#epi-obj-held-claim), name and value reviews, giving [RT-OBJ-review-decision](runtime.md#rt-obj-review-decision)
Content/update relation: see [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement); a release admits an already-stated claim, so `no content change` to the statement
Transition or check target: one held claim, name or disputed value on the current load
Evaluator/condition and domain: the settling caller, a person through the site or any user-authenticated caller through MCP or a Founder card; domain is one document's statement
Activation and timing: on a person's choice in the walk or a batch confirm
Possible or observed result: release, reject, resolve or prop; nothing observed
Implemented force: enforcing (a release is written to the current load through a resend)
Epistemic authority and scope: one person's word on one statement at its place; no criterion is recorded with a single decision
Operational authority: writes the released claim, chosen value or resolved name into the current and later loads; a reject only saves
Behavioral-authority path: see [RT-BAP-review-decisions](runtime.md#rt-bap-review-decisions)
Evidence: SRC-1 `backend/api/review_decisions.go`
Claim IDs: [RT-CLM-values-wait-review](runtime.md#rt-clm-values-wait-review)
Mismatch marker: qualified — through MCP the "person" is the client's elicitation when present (see [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute))
Gap/limit: a single settle records no criterion or intended use, so it is a disposition, not an acceptance in this report's sense; [EPI-RTE-batch-approval](#epi-rte-batch-approval) is the exception

Route ID: [EPI-RTE-spot-check-labelling](#epi-rte-spot-check-labelling)
Route function: `check/evidence production`
Architectural status: `implemented`
Object/candidate ID: randomly drawn accepted-fact quotes and held claims, giving [EPI-OBJ-review-label](#epi-obj-review-label)
Content/update relation: `no content change`
Transition or check target: one drawn claim at its document place, link and verifier score band
Evaluator/condition and domain: a person, judging right or wrong against the document; a second person re-checks a sample of decisions and labels
Activation and timing: at the walkthrough's finish, on drawn spot checks (five kept drawn per load)
Possible or observed result: a `right` or `wrong` label; nothing observed
Implemented force: none on the claim itself; the label changes no decision and no load
Epistemic authority and scope: one person's verdict on one claim; a re-check records agreement with another person
Operational authority: none directly; feeds [EPI-RTE-band-precision](#epi-rte-band-precision)
Behavioral-authority path: see [EPI-BAP-band-precision](#epi-bap-band-precision)
Evidence: SRC-1 `backend/api/review_labels.go`, `backend/store/model/foundry_review_labels.go`
Claim IDs: [EPI-CLM-labels-inert](#epi-clm-labels-inert)
Mismatch marker: none
Gap/limit: draws are random within a band; no labels were observed

Route ID: [EPI-RTE-band-precision](#epi-rte-band-precision)
Route function: `content transformation`
Architectural status: `implemented`
Object/candidate ID: [EPI-OBJ-review-label](#epi-obj-review-label), giving [EPI-OBJ-band-precision](#epi-obj-band-precision)
Content/update relation: `truth-apt transformation: entailed derivation` (counts of right labels per band follow from the stored labels)
Transition or check target: share of right labels per verifier score band, ontology-wide
Evaluator/condition and domain: a SQL aggregate over the ontology's first random label at each place
Activation and timing: on reading the first page of review cards
Possible or observed result: per-band right and total counts, and re-check agreement; nothing observed
Implemented force: permissive (it gates [EPI-RTE-rule-suggestion](#epi-rte-rule-suggestion) and batching)
Epistemic authority and scope: the counts are exact over the labels; as an estimate of a band's precision they pool every load, version, link, verifier model and prompt version of the ontology
Operational authority: decides whether a held claim gets a `confident_claim` suggestion and whether it can join a batch
Behavioral-authority path: see [EPI-BAP-band-precision](#epi-bap-band-precision)
Evidence: SRC-1 `backend/store/foundry_review_cards.go`
Claim IDs: [EPI-CLM-labels-inert](#epi-clm-labels-inert)
Mismatch marker: scope — the engine's own label-based acceptance binds labels to one version, verifier and prompt version; this aggregate does not
Gap/limit: the derivation is entailed; its use as a band's precision is not

Route ID: [EPI-RTE-rule-suggestion](#epi-rte-rule-suggestion)
Route function: `content transformation`
Architectural status: `implemented`
Object/candidate ID: review cards, giving [EPI-OBJ-rule-suggestion](#epi-obj-rule-suggestion)
Content/update relation: `truth-apt transformation: ampliative conjecture` (a band's measured share right, a precedent or a two-thirds majority of quotes does not entail that this card's choice is true)
Transition or check target: one card's choice: a held claim's release, a name's entity, or a disputed value
Evaluator/condition and domain: fixed site rules `precedent`, `single_candidate`, `confident_claim` and `majority_value`, first that fires
Activation and timing: whenever the walk's cards are read; stored nowhere
Possible or observed result: a suggestion with its basis and strength (`measured`, `repeat` or `unmeasured`) and a batch key, or a reason for none
Implemented force: advisory per card; permissive for batching
Epistemic authority and scope: a measured strength is the band's pooled precision; `majority_value` and `single_candidate` are unmeasured
Operational authority: none without a person's settle; batch keys decide which cards can be accepted together
Behavioral-authority path: consumer is the reviewing person; channel is the review card; force is advisory and permissive for batching; horizon is one read of the walk
Evidence: SRC-1 `src/web/areas/reviews/advice.ts`
Claim IDs: none
Mismatch marker: none
Gap/limit: see the worked inputs after this ledger

Route ID: [EPI-RTE-batch-approval](#epi-rte-batch-approval)
Route function: `disposition/acceptance`
Architectural status: `implemented`
Object/candidate ID: held claims sharing a measured batch key (link and score band)
Content/update relation: `no content change`
Transition or check target: every open held claim of one link and band whose suggestion is `confident_claim`
Evaluator/condition and domain: the person, after the rule's criterion that the Wilson lower bound of the band's share right is at least 0.95 over at least 30 labels
Activation and timing: when a person opens "Accept all like this" and confirms
Possible or observed result: the ticked claims are released through batch settle; refusals listed; the batch can be undone; nothing observed
Implemented force: enforcing (releases write to the current load)
Epistemic authority and scope: acceptance of the ticked claims as graph facts, on the criterion of the band's pooled precision; scope is the current load
Operational authority: writes all ticked claims to the load at once
Behavioral-authority path: see [RT-BAP-review-decisions](runtime.md#rt-bap-review-decisions)
Evidence: SRC-1 `src/web/areas/reviews/advice.ts`, `src/web/areas/reviews/batch-dialog.tsx`, `backend/api/review_decisions.go`
Claim IDs: [RT-CLM-values-wait-review](runtime.md#rt-clm-values-wait-review)
Mismatch marker: scope — the criterion is measured over all links of the band; the batch applies it to one link
Gap/limit: this is the only route found whose acceptance records a named criterion; the criterion is not stored with the decisions

Route ID: [EPI-RTE-advice-parse](#epi-rte-advice-parse)
Route function: `check/evidence production`
Architectural status: `implemented`
Object/candidate ID: the verify model's tool input, giving [RT-OBJ-review-advice](runtime.md#rt-obj-review-advice)
Content/update relation: `no content change` (it keeps or drops entries; it never rewrites a pick)
Transition or check target: the form of each pick: an offered option, at least one cite of the card's own evidence, a sanitized rationale with no internal ids
Evaluator/condition and domain: `reviewadvice.Parse`, a program; domain is the answer's form, not its truth
Activation and timing: after each advice call
Possible or observed result: advice kept, an entry dropped, or `ErrNothingUsable`
Implemented force: enforcing on form
Epistemic authority and scope: none over truth: a kept pick is one the model chose among offered values and tied to offered evidence
Operational authority: decides what advice is stored and shown
Behavioral-authority path: consumer is the reviewing person; channel is the card, labelled unmeasured; force is advisory; horizon is while the card offers the same choices
Evidence: SRC-1 `backend/reviewadvice/prompt.go`, `backend/reviewadvice/reviewadvice.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: no check that a cited quote states the picked value

Route ID: [EPI-RTE-founder-recommendation](#epi-rte-founder-recommendation)
Route function: `content transformation`
Architectural status: `implemented`
Object/candidate ID: a review card in the page context, giving a recommendation in [RT-OBJ-founder-transcript](runtime.md#rt-obj-founder-transcript)
Content/update relation: `truth-apt transformation: ampliative conjecture` (a recommended choice is a judgement over quotes, candidates and earlier decisions)
Transition or check target: one review card's choice
Evaluator/condition and domain: none checks it; the ask model writes it under the system prompt
Activation and timing: when a person asks Founder while deciding a card
Possible or observed result: one recommended choice with two sentences of reasons; `settle_review` prepared only when asked
Implemented force: advisory
Epistemic authority and scope: none beyond the model's word
Operational authority: none; a settle needs the person's card click (see [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card))
Behavioral-authority path: see [RT-BAP-thread-history](runtime.md#rt-bap-thread-history)
Evidence: SRC-1 `backend/agent/prompt.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: the implementation is a prompt request; compliance is unobserved

Route ID: [EPI-RTE-answer-decode](#epi-rte-answer-decode)
Route function: `check/evidence production`
Architectural status: `implemented`
Object/candidate ID: the engine's Ask result, giving [EPI-OBJ-analyst-answer](#epi-obj-analyst-answer)
Content/update relation: `no content change`
Transition or check target: the result's shape: a status, blocks, a citations list, each citation's marker, evidence id and one whole target, queries and visuals
Evaluator/condition and domain: `DecodeAskResult`, a program; domain is the contract's shape
Activation and timing: after each Ask call, before the answer is stored
Possible or observed result: stored as answered, cannot_answer or failed, or retried when it does not decode
Implemented force: enforcing on shape
Epistemic authority and scope: none over truth or support
Operational authority: decides whether an answer is stored and shown
Behavioral-authority path: see [EPI-BAP-analyst-answer](#epi-bap-analyst-answer)
Evidence: SRC-1 `backend/ontologyagent/ask.go`, `backend/workers/foundry-ask-worker/run.go`
Claim IDs: [EPI-CLM-cited-answers](#epi-clm-cited-answers)
Mismatch marker: qualified — an answered result with an empty citations list passes
Gap/limit: see [EPI-ABS-citation-crosscheck](#epi-abs-citation-crosscheck)

Route ID: [EPI-RTE-workflow-assess](#epi-rte-workflow-assess)
Route function: `check/evidence production`
Architectural status: `implemented`
Object/candidate ID: a finished workflow run's request, calls and answer, giving [EPI-OBJ-workflow-assessment](#epi-obj-workflow-assessment)
Content/update relation: `truth-apt transformation: indeterminate` (the verdict, claims and gaps are model output whose relation to the run cannot be established without the engine)
Transition or check target: how much the ontology contributed to one run's answer, and what it lacked
Evaluator/condition and domain: the engine's `Assess`, one call of the workspace's question model; domain is one run against the version it read
Activation and timing: background, when assessments are enabled, for runs that called the ontology, within a monthly budget
Possible or observed result: a verdict (`essential`, `helpful` and others), claims, gaps and suggestions; nothing observed
Implemented force: advisory
Epistemic authority and scope: one model's reading of one run; read "without trust" by insights and returned to tools as untrusted
Operational authority: none found; insights count verdicts and recurring gaps
Behavioral-authority path: consumer is people on the Workflows pages and agents through MCP tools; channel is insights and tool output; force is advisory; horizon is the insights window
Evidence: SRC-1 `backend/workers/foundry-ask-worker/assess.go`, `backend/api/workflow_insights.go`, `backend/integration/foundry_workflows.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: no route found from an assessment's gaps to a version change except through a person

Route ID: [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)
Route function: `content transformation`
Architectural status: `doctrine only`
Object/candidate ID: a load's reviews, giving [RT-OBJ-heal-finding](runtime.md#rt-obj-heal-finding)
Content/update relation: `truth-apt transformation: non-ampliative reshaping` (per contract, the audit gathers reviews by canonical name, counts support and proposes a link only where routes lack one; no model)
Transition or check target: what a load's reviews report that the ontology lacks
Evaluator/condition and domain: the engine's deterministic `Audit`; domain is one page of a load's documents
Activation and timing: see [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)
Possible or observed result: findings with support and examples
Implemented force: advisory (a person dismisses it or presses "Add this link")
Epistemic authority and scope: counts of reviews, not checked claims about the data
Operational authority: "Add this link" makes a version current and fills the load in place, after a person's press
Behavioral-authority path: see [RT-BAP-current-version](runtime.md#rt-bap-current-version)
Evidence: SRC-1 `backend/pb/proto/ontology_agent/v1/agent.proto`, `backend/api/ontology.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: the architectural status refers to the audit's internals; Foundry's storage and fill handling is implemented (see [RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)); the engine's `Check` gate is not called ([RT-ABS-heal-check](runtime.md#rt-abs-heal-check))

Route ID: [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload)
Route function: `operational admission/selection/consumption`
Architectural status: `implemented`
Object/candidate ID: [RT-OBJ-ontology-version](runtime.md#rt-obj-ontology-version)
Content/update relation: see [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload)
Transition or check target: a first draft's completeness (`LoadRefusal`) and the load budget
Evaluator/condition and domain: a code rule; it does not judge the draft's content
Activation and timing: see [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload)
Possible or observed result: the draft becomes current and loads
Implemented force: enforcing
Epistemic authority and scope: none; operational continuation only
Operational authority: makes an unreviewed model draft determine what is loaded and askable
Behavioral-authority path: see [RT-BAP-current-version](runtime.md#rt-bap-current-version)
Evidence: SRC-1 `backend/workers/foundry-ontology-worker/task.go`
Claim IDs: [EPI-CLM-draft-reviewed](#epi-clm-draft-reviewed)
Mismatch marker: contradicts — a draft becomes current without the review the README describes
Gap/limit: supplied runtime finding, not re-traced here

Route ID: [RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults)
Route function: `operational admission/selection/consumption`
Architectural status: `implemented`
Object/candidate ID: the engine's recommended answers in [RT-OBJ-turn-state](runtime.md#rt-obj-turn-state)
Content/update relation: see [RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults)
Transition or check target: none; a timeout
Evaluator/condition and domain: a code timeout (`answer_days`)
Activation and timing: see [RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults)
Possible or observed result: model guesses stand as the person's answers
Implemented force: enforcing for the next drafting turn
Epistemic authority and scope: none; the guesses were never checked
Operational authority: steers the next draft
Behavioral-authority path: the next engine `Turn`, through the stored answers; horizon one generation
Evidence: SRC-1 `backend/workers/foundry-ontology-worker/task.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: supplied runtime finding

Route ID: [EPI-RTE-document-read](#epi-rte-document-read)
Route function: `content transformation`
Architectural status: `implemented`
Object/candidate ID: uploaded table files and documents
Content/update relation: `truth-apt transformation: acquisition/import` (source warrant preserved as far as conversion is faithful; per-format fidelity not traced)
Transition or check target: CSV, TSV, Parquet, JSON Lines and JSON into rows the engine reads
Evaluator/condition and domain: deterministic readers with bounds; files they cannot read are recorded unreadable
Activation and timing: once at upload or sync publish; never re-read
Possible or observed result: stored rows, or unreadable
Implemented force: enforcing (what is stored is what later loads read)
Epistemic authority and scope: the company's own data as stated; Foundry adds no warrant
Operational authority: decides what rows exist for later loads and generations
Behavioral-authority path: consumer is the engine's `Ingest` and `Turn`; channel is the stored rows; force is determining; horizon is the document's life
Evidence: SRC-1 `backend/document/read/read.go`
Claim IDs: [RT-CLM-traced-values](runtime.md#rt-clm-traced-values)
Mismatch marker: none
Gap/limit: connector rows and syncers were not traced

Route ID: [EPI-RTE-people-enrichment](#epi-rte-people-enrichment)
Route function: `content transformation`
Architectural status: `implemented`
Object/candidate ID: a load's people (from the engine's `Clues`) and provider profiles
Content/update relation: `truth-apt transformation: acquisition/import` (warrant of the person-to-profile binding unknown)
Transition or check target: binding a provider profile to a person by clues such as a canonical LinkedIn slug or a work-mail domain
Evaluator/condition and domain: deterministic filters (`CanonicalLinkedIn`, free-mail and role-mailbox checks) and the engine's identifier index
Activation and timing: an optional step of a graph load
Possible or observed result: accepted profile rows carried into the load
Implemented force: enforcing (accepted rows load)
Epistemic authority and scope: a third-party provider's profile, attributed to a person
Operational authority: adds people's data to the graph
Behavioral-authority path: consumer is the load's readers; channel is the graph; force is determining; horizon is the load
Evidence: SRC-1 `backend/enrichment/gate.go`, `backend/enrichment/people.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: match acceptance and provider behavior uninspected

Route ID: [EPI-RTE-company-research](#epi-rte-company-research)
Route function: `content transformation`
Architectural status: `implemented`
Object/candidate ID: a company's website, giving [EPI-OBJ-company-research](#epi-obj-company-research)
Content/update relation: `truth-apt transformation: ampliative conjecture` (a summary and best guesses to questions "a website can't answer" go beyond the pages read)
Transition or check target: who the company is and what its ontology's goal should be
Evaluator/condition and domain: the extraction model; the person answers the questions
Activation and timing: when a new ontology's wizard starts from a domain
Possible or observed result: research and, after answers, a drafted goal
Implemented force: advisory until the person submits a generation
Epistemic authority and scope: none checked; capped and treated as data in prompts
Operational authority: the goal steers drafting once submitted
Behavioral-authority path: consumer is the person, then the engine `Turn` through the goal; horizon is one generation
Evidence: SRC-1 `backend/companyresearch/companyresearch.go`
Claim IDs: none
Mismatch marker: none
Gap/limit: whether the person edits the drafted goal is uninspected

**Worked inputs (implementation deductions, no execution).**

*Batch threshold.* `wilsonLower` uses z = 1.96. For 30 right of 30 labels it
gives about 0.886. For 72 of 72 it gives about 0.949, and for 73 of 73 about
0.950. So with `BATCH_LOWER` at 0.95, a band needs at least 73 labels, all
right, before `confident_claim` gets a batch key. The `BATCH_LABELS = 30`
floor never decides alone. The function's own example, 48 of 50, gives about
0.865.

> export const BATCH_LOWER = 0.95;
> --- `src/web/areas/reviews/advice.ts`

> export const BATCH_LABELS = 30;
> --- `src/web/areas/reviews/advice.ts`

> lower >= BATCH_LOWER && band.total >= BATCH_LABELS
> --- `src/web/areas/reviews/advice.ts`

*Majority value.* Take a value card whose quotes state `"12 months"`, `12`
and `"12 months"`. `Values` makes two choices, text `12 months` and integer
`12`, as the function's own example shows. Three quotes meet `MIN_QUOTES`.
The top value has 2 of 3. Then `2 * 3 < 3 * 2` is false, so `majority_value`
suggests `12 months` with "2 of 3". The rule compares values by exact JSON
identity. It does not unify `12` with `12 months`, and it counts each quote,
not each document. The model-advice prompt, by contrast, tells the model
that quotes from one document count once.

> if (top.n * 3 < values.length * 2) return none("values_split");
> --- `src/web/areas/reviews/advice.ts`

*Empty citations.* An Ask result `{"status": "answered", "answer": {...},
"citations": [], ...}` decodes. `raw.Citations` points to an empty slice,
which is not `nil`, so the check passes and the worker stores the question
as answered.

> if raw.Answer == nil || len(raw.Answer.Blocks) == 0 || raw.Citations == nil {
> --- `backend/ontologyagent/ask.go`

**Supporting passages.**

> Below the review cut a claim is refuted, never held, so no bucket.
> --- `backend/pb/proto/ontology_agent/v1/schema/extract_request.json`

> Facts the verifier rejected, kept only in the artifact.
> --- `backend/pb/proto/ontology_agent/v1/schema/extract_result.json`

> FROM foundry_review_labels WHERE ontology_id=? AND drawn='random') t
> --- `backend/store/foundry_review_cards.go`

> The person sees each card, all ticked, unticks any, then confirms; the
> --- `src/web/areas/reviews/batch-dialog.tsx`

> if len(cites) == 0 || rationale == "" || idInProse.MatchString(rationale) {
> --- `backend/reviewadvice/prompt.go`

> recommend exactly one choice and say why in two sentences from the evidence
> --- `backend/agent/prompt.go`

> Assess, on the workspace's question model, of a finished run's request,
> --- `backend/workers/foundry-ask-worker/assess.go`

> gaps (kind and text) and its suggestions, read without trust.
> --- `backend/api/workflow_insights.go`

> nothing else proposes anything. It writes nothing and calls no model.
> --- `backend/pb/proto/ontology_agent/v1/agent.proto`

> never changes once stored: a change here reads only new uploads.
> --- `backend/document/read/read.go`

> A website and a person wrote what the model reads, and a model wrote what
> --- `backend/companyresearch/companyresearch.go`

## System-claim versus route comparison

| claim ID | claimed operation or warrant | claim source ID/anchor and evidence layer | doctrine/design support | implemented route IDs | observed-run support | causal support and design limits | supported conclusion | mismatch/unknown |
|---|---|---|---|---|---|---|---|---|
| [RT-CLM-traced-values](runtime.md#rt-clm-traced-values) | Every loaded value keeps its row or quote | SRC-1 `README.md`, `doctrine/design` | The contract describes evidence nodes and quotes per fact; Foundry reads a fact's quote, link and score from the load for labels | [EPI-RTE-document-read](#epi-rte-document-read), [EPI-RTE-spot-check-labelling](#epi-rte-spot-check-labelling) | none | none | Foundry's code assumes and reads per-fact evidence; whether every value has it is engine-internal | unknown — engine writes uninspected; People-enrichment rows trace to a provider, not to the company's data |
| [RT-CLM-values-wait-review](runtime.md#rt-clm-values-wait-review) | Disputed values wait for a person | SRC-1 `README.md`, `doctrine/design` | The verifier holds claims from 0.6 to the bar; conflicts become reviews | [EPI-RTE-verifier-holding](#epi-rte-verifier-holding), [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement), [EPI-RTE-batch-approval](#epi-rte-batch-approval) | none | none | Supported on Foundry's side: held claims enter the graph only by a settle; a batch can release many on one confirm | qualified — the MCP path's "person" depends on the client; table values outrank documents and go to the information lane |
| [EPI-CLM-cited-answers](#epi-clm-cited-answers) | Questions get cited answers | SRC-1 `README.md`, `doctrine/design` | The Ask contract has citation markers pointing at recorded evidence | [EPI-RTE-answer-decode](#epi-rte-answer-decode) | none | none | Foundry requires a citations list and well-formed targets | qualified — an empty list passes, and no cross-check of evidence ids was found ([EPI-ABS-citation-crosscheck](#epi-abs-citation-crosscheck)) |
| [EPI-CLM-draft-reviewed](#epi-clm-draft-reviewed) | A person reviews a draft and makes a version current | SRC-1 `README.md`, `doctrine/design` | Versions are stored not current; promotion is a person's or caller's | [RT-RTE-version-promotion](runtime.md#rt-rte-version-promotion), [RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload) | none | none | Holds for ordinary promotion | contradicts — a `load_when_ready` first draft is made current and loaded by code |
| [EPI-CLM-labels-inert](#epi-clm-labels-inert) | Labels measure precision and are read into nothing else | SRC-1 `backend/store/model/foundry_review_labels.go`, `doctrine/design` (code comment) | The label API changes no decision and no load | [EPI-RTE-spot-check-labelling](#epi-rte-spot-check-labelling), [EPI-RTE-band-precision](#epi-rte-band-precision), [EPI-RTE-rule-suggestion](#epi-rte-rule-suggestion) | none | none | True of each label; their aggregate gates suggestions and batch approval | qualified — the aggregate has permissive force over releases; the engine never receives labels ([EPI-ABS-certified-acceptance](#epi-abs-certified-acceptance)) |

## Bounded conclusion

**Retained, reshaped and used.** Foundry retains:

- ontology versions
- loads with facts, quotes and held claims
- review decisions and spot-check labels
- model review advice
- Analyst answers and workflow assessments
- heal findings

Foundry's own code reshapes this content only deterministically: it builds
cards, counts band precision and groups findings. Every model-produced
statement passes through the engine or through capped, form-checked parsers.

**Acquisition.** Three acquisition routes enter here:

- Uploaded files are converted once by deterministic readers. Source warrant
  is preserved as far as conversion is faithful; per-format fidelity was not
  traced.
- People enrichment imports third-party profiles under deterministic
  binding filters. The warrant of each binding is unknown.
- Company research reads a website and adds model conjecture (a summary and
  best guesses), which a person answers before a goal is drafted.

Connector rows were not traced.

**Derivation.** Band precision is an entailed count over stored labels.
Heal findings are, per contract, a deterministic grouping of reviews. Both
are exact over their inputs. Neither establishes that a band's future
claims, or a reported relationship, are true.

**Conjecture, test and acceptance.** The engine conjectures the graph's
document facts. Per contract, its verifier model scores each one and the
score decides write, hold or drop. This is doctrine only: the engine is
outside the boundary.

Foundry's own warrant work sits after that gate, on held claims:

- *Spot-check measurement.* People label random draws in each score band,
  and a second person re-checks a sample. This is Foundry's one
  measurement-based check of extraction.
- *Statistical acceptance.* The site's `confident_claim` rule turns a band's
  pooled precision into a suggestion. When the Wilson lower bound reaches
  0.95, it allows batch release of one link's held claims in that band. The
  person confirms the batch, and releases write to the current load.
  This is the only acceptance found with a named criterion. Its intended use
  is admitting doubted claims as graph facts; its scope is the current load.
  Two limits qualify it:
  - The criterion is not recorded with the decisions.
  - The precision pools every load, version, link, verifier model and prompt
    version of the ontology. The batch applies it to one link of one load.

  By deduction, at least 73 labels, all right, are needed in a band.
- *Single settles.* A one-card settle is a person's disposition with no
  recorded criterion. Through MCP, the person may be only the client's
  elicitation, when the client supports it.

**Advisory model judgement.** Three routes produce model judgements that
nothing checks for truth:

- Review advice and Founder's card recommendations are checked only for form.
  Advice is labelled unmeasured and never batched.
- Workflow assessments are model judgements that Foundry reads without
  trust and only counts.
- Analyst answers pass a shape check. That check admits an empty citation
  list and does not tie citations to recorded evidence.

**Operational authority without a truth-apt check.** Three routes grant
authority without checking content:

- A `load_when_ready` first draft becomes current and loaded by code rule.
- Overdue questions take the engine's own recommended answers.
- External MCP callers can settle reviews and promote versions under a
  user's identity.

Each changes what later loads and questions rely on with no
evidence-consuming check.

**Unclosed loop.** The engine contract offers label-based acceptance
(`certified_acceptance`), which would let people's labels decide acceptance
per link, band, version, verifier and prompt. Foundry never sends it. The
spot-check measurement therefore never reaches the engine's write gate.
Labels change later behavior only through people's batch approvals.

**Unsupported for lack of evidence.** These remain unsupported:

- any precision, accuracy or benefit of the verifier, advice, answers or
  assessments (no runs)
- whether every value carries a quote (engine writes)
- whether people follow suggestions (no traces)

Learning, reflection and self-improvement are not attributed here. The one
evidence-responsive route, band precision gating batch release, changes
graph content through a person. It does not change Foundry's or the engine's
organization.

## Shared records

### Components

none declared in this member

### Operative objects

#### EPI-OBJ-held-claim

Label: Held claim review

Part of: [RT-OBJ-load](runtime.md#rt-obj-load)

- Source-native identity: a `FoundryReview` in a load whose reason is `low_confidence`, `unverified` or `conflict`, with `claim_key`, `statement`, quote place, `suggested_link` and verifier `confidence`; a review card of kind `release`.
- Representational form: symbolic record with a natural-language statement and quote.
- Storage substrate: HelixDB load (external); cards in MySQL.
- Lineage: written by the engine's `Extract`; held claims below the review cut are refuted instead.
- Evidence: SRC-1 `backend/reviewcards/reviewcards.go`, `backend/api/review_labels.go` (`implementation` for Foundry's reading; `doctrine/design` for the engine's writing).
- Comparison: a material part of [RT-OBJ-load](runtime.md#rt-obj-load) with its own check (person release) and consumer (review walk); distinct from [RT-OBJ-review-decision](runtime.md#rt-obj-review-decision), which settles it.

> one claim a verifier doubted, approved or
> --- `backend/reviewcards/reviewcards.go`

#### EPI-OBJ-review-label

Label: Spot-check label

- Source-native identity: `FoundryReviewLabel` in `foundry_review_labels`, drawn `random` or `recheck`, verdict `right` or `wrong`, with document place, link, verifier score and, for a re-check, the verdict it checks (`Against`).
- Representational form: symbolic.
- Storage substrate: MySQL.
- Lineage: a person's verdict; the claim's link and score are read from the current load, never from the request. A random release or reject from the walk is also saved as a label (`labelDrawnClaim`).
- Evidence: SRC-1 `backend/store/model/foundry_review_labels.go`, `backend/api/review_labels.go`, `backend/api/review_decisions.go`.
- Comparison: distinct from [RT-OBJ-review-decision](runtime.md#rt-obj-review-decision); a label changes no decision. The runtime member noted the labels' consumer was not inspected; this member traces it.

> measure precision and read into nothing else.
> --- `backend/store/model/foundry_review_labels.go`

> score), the decision or the label, never from the request, and changes
> --- `backend/api/review_labels.go`

> queue drew at random is also kept as a label (labelDrawnClaim).
> --- `backend/api/review_decisions.go`

#### EPI-OBJ-band-precision

Label: Band precision

- Source-native identity: `FoundryReviewPrecision`: per score band (`0.6`, `0.7`, `0.8`, `0.9` and others) the right and total counts of each place's first random label, plus re-check agreement.
- Representational form: symbolic counts.
- Storage substrate: computed from MySQL on read; not stored.
- Lineage: derived from [EPI-OBJ-review-label](#epi-obj-review-label), grouped by `ontology_id` only.
- Evidence: SRC-1 `backend/store/foundry_review_cards.go`, `backend/api/review_cards.go`.
- Comparison: no counterpart in the supplied records.

#### EPI-OBJ-rule-suggestion

Label: Rule suggestion

- Source-native identity: `Advice` of `advise` in the site's review walk: rule `precedent`, `single_candidate`, `confident_claim`, `majority_value`, or `model` (showing stored model advice), with basis, strength and batch key.
- Representational form: symbolic, computed on read.
- Storage substrate: none; "stored nowhere".
- Lineage: from the card, saved decisions and [EPI-OBJ-band-precision](#epi-obj-band-precision).
- Evidence: SRC-1 `src/web/areas/reviews/advice.ts`.
- Comparison: distinct from [RT-OBJ-review-advice](runtime.md#rt-obj-review-advice), which is the model's stored pick that this site code alone decides to show.

> This is the only gate on what model advice shows
> --- `src/web/areas/reviews/advice.ts`

> accepted by a person, through the same settle call a card sends.
> --- `src/web/areas/reviews/advice.ts`

#### EPI-OBJ-analyst-answer

Label: Analyst answer result

- Source-native identity: the stored `AskResult` JSON of a `FoundryQuestion`: status, answer blocks, citations (marker, evidence id, target), queries, visuals, usage; or a `cannot_answer` reason and gap.
- Representational form: natural-language blocks with symbolic citations and typed queries.
- Storage substrate: MySQL question row.
- Lineage: written by the engine's `Ask`; checked by `DecodeAskResult` before storage.
- Evidence: SRC-1 `backend/ontologyagent/ask.go`, `backend/workers/foundry-ask-worker/run.go`.
- Comparison: the output of [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask); no supplied object record declares it.

#### EPI-OBJ-workflow-assessment

Label: Workflow run assessment

- Source-native identity: a `FoundryWorkflowAssessment` with status, verdict and the engine's assessment JSON (summary, claims, gaps, suggestions).
- Representational form: natural language in structured JSON.
- Storage substrate: MySQL.
- Lineage: the engine's `Assess` on the workspace's question model, over a finished run's request, calls and answer.
- Evidence: SRC-1 `backend/workers/foundry-ask-worker/assess.go`, `backend/pb/proto/ontology_agent/v1/agent.proto`.
- Comparison: no counterpart in the supplied records.

> how much what an agent read of an ontology made its answer to
> --- `backend/pb/proto/ontology_agent/v1/agent.proto`

#### EPI-OBJ-company-research

Label: Company research

- Source-native identity: `companyresearch.Research` (company name, summary, suggested name, up to five questions with best guesses, sources read) and `Goal`.
- Representational form: natural language, capped per field.
- Storage substrate: stored for the wizard (store not traced).
- Lineage: the extraction model over fetched website pages, then the person's answers.
- Evidence: SRC-1 `backend/companyresearch/companyresearch.go`.
- Comparison: no counterpart in the supplied records.

### Routes

#### EPI-RTE-verifier-holding

Label: Verifier scoring and holding

Part of: [RT-RTE-graph-load](runtime.md#rt-rte-graph-load)

- Endpoints: an extracted fact of a document becomes an accepted fact, a held claim, or a refuted fact kept only in the artifact.
- Progression: engine extract model, then verify model score, then cut: below 0.6 refuted; from 0.6 held unless accepted at the bar.
- Owner: the engine.
- Context, state and action effects: writes accepted facts and held-claim reviews into the load.
- Who proposes, decides and can veto: the extract model proposes; the verify model's score decides; a person can later release a held claim or reject it, but cannot see refuted facts in the graph.
- Answer oracle: none; the score is a model judgement.
- Operating mode: every document extraction.
- Improvement triggers: none in Foundry; the engine's `certified_acceptance` is not used ([EPI-ABS-certified-acceptance](#epi-abs-certified-acceptance)).
- architectural conclusion status: claimed
- operation conclusion status: uninspected
- Immediate return: the extract result's counts, including rejected facts and unverified identifiers.
- Later read-back: accepted facts and held claims are read by Analyst, Founder, MCP and review cards.
- Delegated visibility: the verify model sees the document and the extracted facts (per contract).
- Selection predicate: every fact of an extracted document under the version's routes.
- Invalidation or expiry: a document removed from a load has its facts' confidence recomputed and orphan facts deleted (per contract).
- Activation or effect: uninspected — no trace shows a score deciding a write.
- Evidence limits: contract only; the bar's exact value and conflict rules are engine-internal.
- Comparison: a part of [RT-RTE-graph-load](runtime.md#rt-rte-graph-load) with its own evaluator.

#### EPI-RTE-spot-check-labelling

Label: Spot-check labelling

- Endpoints: a randomly drawn fact quote or held claim on the current load, or another person's decision or label, becomes a stored label.
- Progression: draw (`DrawFoundryReviewSpotChecks`), person's verdict, `SettleFoundryReviewLabel` reads the claim from the load, checks one label per person and claim, saves.
- Owner: the API.
- Context, state and action effects: writes a label only.
- Who proposes, decides and can veto: the draw proposes the claim; the person decides the verdict; a re-check must be another person's.
- Answer oracle: none; the person's reading of the document is the reference.
- Operating mode: bounded sampling at the walk's finish.
- Improvement triggers: none.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the saved label.
- Later read-back: [EPI-RTE-band-precision](#epi-rte-band-precision) reads every random label of the ontology; re-check lists read decisions and labels.
- Delegated visibility: inapplicable — no model reads labels.
- Selection predicate: a draw's band in turn, then a held claim or a fact quote of that band.
- Invalidation or expiry: none found; labels persist across loads.
- Activation or effect: uninspected — no labels observed.
- Evidence limits: implementation inspected for the API and model; drawing order read at doc-comment level.
- Comparison: no counterpart in the supplied records; related to [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement), which also writes a label for drawn decisions.

#### EPI-RTE-band-precision

Label: Band precision count

- Endpoints: the ontology's random labels become per-band right and total counts.
- Progression: SQL takes each place's first random label, bands it by the verifier score it was read at, groups by band.
- Owner: the store, read by the review-cards API.
- Context, state and action effects: none written.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the precision on the first page of cards.
- Later read-back: inapplicable — computed fresh on each read, not retained.
- Delegated visibility: inapplicable — no model reads it.
- Selection predicate: `ontology_id` and `drawn='random'`; no filter by load, version, link, verifier or prompt version.
- Invalidation or expiry: none; old labels count indefinitely.
- Activation or effect: uninspected — whether any band reaches the batch threshold is unobserved.
- Evidence limits: implementation inspected.
- Comparison: no counterpart in the supplied records.

#### EPI-RTE-rule-suggestion

Label: Review rule suggestion

- Endpoints: a review card, saved decisions and band precision become a suggestion or a reason for none.
- Progression: `advise` tries `precedent`, `single_candidate`, `confident_claim`, `majority_value` in order; else shows stored model advice where the rules abstain.
- Owner: the site.
- Context, state and action effects: none written.
- Who proposes, decides and can veto: the rules propose; the person decides.
- Answer oracle: none; precedent and band labels are earlier human judgements, not expected answers for this card.
- Operating mode: every read of the walk.
- Improvement triggers: none.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the suggestion on the card.
- Later read-back: inapplicable — stored nowhere.
- Delegated visibility: inapplicable — no model involved.
- Selection predicate: the card's kind and lane.
- Invalidation or expiry: recomputed on each read.
- Activation or effect: uninspected — no evidence that people follow suggestions.
- Evidence limits: implementation inspected in `advice.ts`; card construction not read.
- Comparison: distinct from [RT-RTE-review-advice](runtime.md#rt-rte-review-advice), the model route whose output this rule set gates.

#### EPI-RTE-batch-approval

Label: Measured batch approval

Part of: [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement)

- Endpoints: open held claims sharing a measured batch key become releases on the current load.
- Progression: suggestion with batch key, "Accept all like this", person sees each card ticked and unticks any, confirms, the choices are settled a few at a time.
- Owner: the site and the settle API.
- Context, state and action effects: writes releases; the batch can be undone.
- Who proposes, decides and can veto: the rule proposes the batch; the person decides and can untick any card; drawn spot checks are left out.
- Answer oracle: none; the criterion is the band's pooled human labels.
- Operating mode: open requests in the walk.
- Improvement triggers: none.
- Trigger: a person opens the batch on a card with a measured suggestion.
- Proposed change: held claims become graph facts.
- Admission: the person's confirm, available only when the Wilson lower bound is at least 0.95 over at least 30 labels.
- Rejection ability: untick, stop, or undo the batch.
- Rollback or recovery: undo of the whole batch (site); decision reversal on the backend not traced.
- Guidance that shaped the proposal: the band's precision and the verifier score.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: per-card results and refusals with reasons.
- Later read-back: releases carry to later loads as decisions.
- Delegated visibility: inapplicable — no model involved.
- Selection predicate: open cards whose suggestion has the same batch key (link and band), excluding spot checks.
- Invalidation or expiry: cards decided meanwhile are not sent.
- Activation or effect: uninspected — no trace.
- Evidence limits: site headers and rules inspected; the batch API path inspected at doc-comment level.
- Comparison: a part of [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) with its own criterion.

#### EPI-RTE-advice-parse

Label: Review advice parse

Part of: [RT-RTE-review-advice](runtime.md#rt-rte-review-advice)

- Endpoints: the verify model's tool input becomes stored advice per card, or nothing.
- Progression: decode, map card and option ids to sent cards, keep cites of the card's own evidence, sanitize rationale, drop entries naming internal ids.
- Owner: `reviewadvice.Parse`.
- Context, state and action effects: none beyond the advice row.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: parsed advice or `ErrNothingUsable`.
- Later read-back: the site shows the advice while the card offers the same choices.
- Delegated visibility: inapplicable — the parser is code.
- Selection predicate: entries for sent cards, first answer per card.
- Invalidation or expiry: see [RT-RTE-review-advice](runtime.md#rt-rte-review-advice).
- Activation or effect: uninspected — no trace.
- Evidence limits: implementation inspected; no check that cited evidence states the picked value.
- Comparison: a part of [RT-RTE-review-advice](runtime.md#rt-rte-review-advice).

> the model picks option and evidence ids, never values, and its
> --- `backend/reviewadvice/reviewadvice.go`

#### EPI-RTE-founder-recommendation

Label: Founder card recommendation

Part of: [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn)

- Endpoints: a review card in page context becomes a recommended choice in the thread.
- Progression: read the review and earlier decisions with tools, then write one recommendation with reasons; prepare `settle_review` only when asked.
- Owner: the Founder model under its system prompt.
- Context, state and action effects: text only; any settle goes through a card.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the recommendation in the thread.
- Later read-back: the thread transcript, as in [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn).
- Delegated visibility: inapplicable — no sub-agent.
- Selection predicate: `review.open` true in the page context.
- Invalidation or expiry: as the transcript.
- Activation or effect: uninspected — compliance with the prompt unobserved.
- Evidence limits: prompt inspected.
- Comparison: a part of [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn).

#### EPI-RTE-answer-decode

Label: Analyst answer decode

Part of: [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask)

- Endpoints: the engine's Ask result becomes a stored question outcome, or a retry.
- Progression: `DecodeAskResult`, then status mapping in the ask worker.
- Owner: `foundry-ask-worker`.
- Context, state and action effects: stores the result JSON and status.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the stored outcome.
- Later read-back: up to five earlier answered turns go with later questions of the thread (see [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask)).
- Delegated visibility: inapplicable — the decoder is code.
- Selection predicate: every Ask result.
- Invalidation or expiry: as the question row.
- Activation or effect: uninspected — no trace.
- Evidence limits: decoder and worker inspected; site rendering not inspected.
- Comparison: a part of [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask).

#### EPI-RTE-workflow-assess

Label: Workflow run assessment

- Endpoints: a finished workflow run becomes a stored assessment, counted in insights.
- Progression: claim under lease, skip runs without ontology calls or past budget, engine `Assess`, store; insights read it without trust.
- Owner: `foundry-ask-worker` assessor; the engine's model judges.
- Context, state and action effects: writes the assessment only.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the assessment row.
- Later read-back: workflow insights and MCP workflow tools, as untrusted.
- Delegated visibility: the engine sees the run's request, recorded calls and answer, and the version.
- Selection predicate: finished runs that called the ontology, when enabled.
- Invalidation or expiry: insights count within a day window.
- Activation or effect: uninspected — no route to a change found other than a person reading insights.
- Evidence limits: worker header and insights outline inspected; `Assess` internals engine-side.
- Comparison: no counterpart in the supplied records.

> Untrusted, once done
> --- `backend/integration/foundry_workflows.go`

#### EPI-RTE-document-read

Label: Document file read

- Endpoints: an uploaded or synced file becomes stored rows or text, or unreadable.
- Progression: claim by `foundry-document-worker`, `Reader.Read`, store once.
- Owner: `foundry-document-worker` and `backend/document/read`.
- Context, state and action effects: writes converted rows beside the document.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the read outcome.
- Later read-back: loads and generations read the stored rows.
- Delegated visibility: the engine sees the rows.
- Selection predicate: each new upload or synced PDF.
- Invalidation or expiry: never re-read; a reader change affects new uploads only.
- Activation or effect: uninspected — no trace.
- Evidence limits: package header inspected; per-format conversion not traced.
- Comparison: no counterpart in the supplied records.

#### EPI-RTE-people-enrichment

Label: People profile enrichment

- Endpoints: a load's people from `Clues` and a provider's profiles become accepted profile rows in the load.
- Progression: clues per person, deterministic filters, provider lookup, match, keep accepted rows, load.
- Owner: the graph worker's enrichment step and the `foundry-enrichment-worker`.
- Context, state and action effects: adds people's data to the load.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: enrichment counts.
- Later read-back: the load's readers.
- Delegated visibility: the provider receives clues such as profile slugs and mail domains.
- Selection predicate: people the version's `[enrichments]` item covers.
- Invalidation or expiry: uninspected — refresh of profiles not traced.
- Activation or effect: uninspected — no trace.
- Evidence limits: filters and outline inspected; acceptance of matches not traced.
- Comparison: no counterpart in the supplied records; the runtime member mentions the step inside [RT-RTE-graph-load](runtime.md#rt-rte-graph-load) without declaring it.

#### EPI-RTE-company-research

Label: Company website research

- Endpoints: a company domain becomes research, then, with the person's answers, a drafted goal.
- Progression: normalize the domain, fetch pages through `connector.Guard`, model call with pages as data, `ParseResearch`; after answers, goal prompt and `ParseGoal`.
- Owner: `backend/companyresearch` and its caller.
- Context, state and action effects: produces research and a goal.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: research with questions and best guesses.
- Later read-back: uninspected — the wizard's storage and use of the goal not traced.
- Delegated visibility: the extraction model sees the fetched pages and, later, the person's answers and chosen data.
- Selection predicate: the person's domain.
- Invalidation or expiry: uninspected — not traced.
- Activation or effect: uninspected — no trace.
- Evidence limits: package header inspected.
- Comparison: no counterpart in the supplied records.

### Claims

#### EPI-CLM-cited-answers

Label: Cited answers

- Claimed operation: people can ask questions and receive cited answers.
- Source: SRC-1 `README.md` (`doctrine/design`).

> ask questions with cited answers
> --- `README.md`

#### EPI-CLM-draft-reviewed

Label: Draft reviewed before current

- Claimed operation: a person reviews the agent's draft, edits it and makes a version current.
- Source: SRC-1 `README.md` (`doctrine/design`).

> You review it, edit it and make a version current.
> --- `README.md`

#### EPI-CLM-labels-inert

Label: Labels read into nothing

- Claimed operation: spot-check labels are kept to measure precision and read into nothing else; the site states that measurement lets Founder suggest approving a band's held claims.
- Source: SRC-1 `backend/store/model/foundry_review_labels.go` and `src/web/areas/reviews/spot-checks.tsx` (`doctrine/design`, code comments).

> which is what lets Founder suggest approving a
> --- `src/web/areas/reviews/spot-checks.tsx`

### Evidenced absences

#### EPI-ABS-certified-acceptance

Label: Certified acceptance unused

- Status: absent
- Searched roots and files: `backend/` Go sources at `fa7bf4d4f5ff513aa4288d131555930bf87447dc`, excluding `_test.go` and generated `pb/gen`.
- Query: case-insensitive `certified|certificate|labelDrawn|DrawnClaim|drawn_claim|claim_label`; matches were only `labelDrawnClaim` (saving a label), `review_labels.go` and TLS certificate code.
- Evidence: the contract offers `certified_acceptance`, off by default, under which people's labels decide acceptance per cell; no Foundry request sets it.
- Conclusion supported: within Foundry, spot-check labels never reach the engine's acceptance gate; every extraction runs under the fixed score cuts.
- Conclusion prevented: none about other engine callers.

> Whether a fact is accepted, or held, by people's labels of its cell (its link, evidence
> --- `backend/pb/proto/ontology_agent/v1/schema/extract_request.json`

#### EPI-ABS-citation-crosscheck

Label: No citation cross-check

- Status: absent
- Searched roots and files: `backend/ontologyagent/ask.go`, `backend/ontologyagent/asking.go`, `backend/workers/foundry-ask-worker/run.go` and `backend/workers/foundry-ask-worker/task.go` at `fa7bf4d4f5ff513aa4288d131555930bf87447dc`.
- Query: `EvidenceID|DecodeAskResult|Citations`, and a read of `DecodeAskResult`.
- Evidence: citations are checked for a marker, an evidence id, uniqueness and one whole target; queries and visuals are cross-checked by evidence id, but citations are not matched to recorded tool results or queries, and an empty list passes.
- Conclusion supported: Foundry's backend does not verify that an answer's citations point at evidence the question recorded, nor that an answer cites anything.
- Conclusion prevented: none about the engine's own checks or the site's rendering, which were not inspected.

### Behavioral-authority paths

#### EPI-BAP-band-precision

Label: Band precision authority

- Consumer: the site's `confident_claim` rule and the reviewing person.
- Channel: the precision on the first page of review cards ([EPI-OBJ-band-precision](#epi-obj-band-precision)).
- Force: advisory per card; permissive for batch release once the bound is met.
- Horizon: the ontology's life; labels never expire and pool across loads and versions.

#### EPI-BAP-analyst-answer

Label: Analyst answer authority

- Consumer: the asking person, Founder (through `helix_foundry_ask`), external MCP and HTTP Ask clients, and later questions of the same thread.
- Channel: the stored answer and up to five earlier turns as history.
- Force: advisory; Founder may build dashboards from an answer's queries.
- Horizon: one question thread; history narrowed by grants.
