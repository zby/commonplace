---
type: agentic-system-analyses/types/agentic-system-runtime-report.md
description: "Runtime baseline of Helix Foundry at fa7bf4d4f5ff513aa4288d131555930bf87447dc: engine drafting and loads, held-claim review, Analyst questions, the Founder loop and its confirmation, MCP and CLI-helper paths"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry runtime report

## Runtime account

**Evidence basis.** All findings come from SRC-1 at the reviewed commit. Foundry's
own Go backend, agent host and site are read at the `implementation` layer. The
ontology-agent engine is a separately built sidecar whose source is outside the
boundary. Its behaviour is known only from the vendored gRPC contract and its
README (`doctrine/design`) and from how Foundry handles its results
(`implementation`). No run traces or experiments are registered. Every
operation, activation and benefit conclusion is therefore `uninspected`, and
missing traces do not establish that any behaviour is absent.

Files inspected beyond the boundary's initial list, all at the same commit:
`backend/workers/foundry-ontology-worker/task.go`,
`backend/store/ontology_generations.go`, `backend/ontologyagent/generator.go`
(outline and `Run`), `backend/ontologyagent/ask.go` (request shape),
`backend/api/ontology.go` (version, current-version and revise handlers),
`backend/api/review_decisions.go` (doc comments),
`backend/reviewadvice/reviewadvice.go` and
`backend/workers/foundry-graph-worker/review_advice.go` (doc comments),
`backend/workers/foundry-heal-worker/fill.go` (head),
`backend/agent/loop.go`, `backend/agent/transcript.go`, `backend/agent/sink.go`
(first 260 lines), `backend/agent/proposal.go`, `backend/agent/tools.go`
(head), `backend/agent/prompt.go` (constants),
`backend/integration/agent.go` (head), `backend/integration/elicit.go`
(head), `backend/integration/foundry_actions.go` (prepare/execute),
`backend/integration/foundry_event_sources.go` (head),
`backend/ai/settings.go` (roles), `agent-host/src/claude.ts` (options) and
`agent-host/src/codex.ts` (header), plus `backend/README.md` in full.

### Claimed work

Foundry claims to turn a company's databases, SaaS tools and documents into one
ontology, loaded into HelixDB as a graph. Each value keeps a provenance link to
a table row or document quote. Values on which documents disagree wait for
human review, and questions receive cited answers
([RT-CLM-traced-values](#rt-clm-traced-values),
[RT-CLM-values-wait-review](#rt-clm-values-wait-review)). Four model-driven
kinds of consequential work sit on top of that storage:

1. The engine drafts and revises ontology versions.
2. The engine reads documents into graph facts, quotes, reviews and held claims.
3. The engine answers questions as the Analyst.
4. Foundry's own Founder agent reads, asks and prepares actions as cards that a
   person runs.

The engine calls the workspace's role models (draft, ask, extract, verify). For
Founder's tool loop, review advice, company research and workflow suggestions,
Foundry calls the same models directly
([RT-CMP-workspace-models](#rt-cmp-workspace-models)).

### Entry paths

The following entry paths are shipped:

- The site's REST API, under a person's session.
- The Helix MCP and HTTP Ask in `backend/integration/`, used by external agents
  ([RT-RTE-mcp-execute](#rt-rte-mcp-execute)).
- Founder threads, started from the site or from Slack.
- The local CLI helper, which runs Founder turns on a user's Claude Code or Codex
  ([RT-RTE-cli-helper-turn](#rt-rte-cli-helper-turn)).
- The `foundry-automation-worker` (workflows).
- Background workers for sync, ontology, graph, document, ask, heal and agent
  work.

Every worker polls MySQL queue rows under leases. The engine keeps no state
between turns. Foundry persists the engine's session state and sends it back
on the next turn:

> Runs turns of the ontology agent. The server keeps no state between turns.
> --- `backend/pb/proto/ontology_agent/v1/agent.proto`

### Ordinary invocation, end to end

The ordinary shipped path for a person who connects data and asks for an
ontology runs in the following order:

1. **Request.** A person creates a generation through the site or the MCP's
   `generate_ontology`. The request names tables, document sets and a goal. It
   becomes a queued `foundry_ontology_generations` row.
2. **Drafting turn.** The `foundry-ontology-worker` claims the row under a
   lease and runs one engine `Turn`
   ([RT-RTE-ontology-generation](#rt-rte-ontology-generation)). It stages table
   snapshots and up to `MaxSetDocuments` text documents per set into a
   per-generation work directory. The goal is sent verbatim as the brief's
   workflow:

   > start = Start{Workflow: *gen.Goal, Goals: []string{*gen.Goal}}
   > --- `backend/ontologyagent/generator.go`

3. **Turn outcomes.** A turn ends in one of four ways:
   - It asks blocking questions (`needs_input`). The worker stores the session
     state and the questions, and the generation waits
     ([RT-OBJ-turn-state](#rt-obj-turn-state)).
   - It finishes. The worker stores an `agent_bundle` version
     ([RT-OBJ-ontology-version](#rt-obj-ontology-version)).
   - It hits a retryable failure. The worker backs off.
   - It fails permanently.

   Questions left unanswered for `answer_days` are answered with the agent's
   own recommended defaults, and the generation goes on
   ([RT-RTE-overdue-defaults](#rt-rte-overdue-defaults)).
4. **Current version.** A person makes a version current
   ([RT-RTE-version-promotion](#rt-rte-version-promotion)). One exception is a
   first draft requested with `load_when_ready`: the store makes that draft
   current and queues its load in the same transaction, with no person seeing
   the draft first ([RT-RTE-first-draft-autoload](#rt-rte-first-draft-autoload)).
5. **Load.** The `foundry-graph-worker` runs the engine's `Ingest`, then
   `Extract` for documents ([RT-RTE-graph-load](#rt-rte-graph-load)). The
   engine writes a load ([RT-OBJ-load](#rt-obj-load)) together with its
   reviews and held claims.
6. **Review.** Review cards present undecided names, values and held claims.
   A person settles them ([RT-RTE-review-settlement](#rt-rte-review-settlement)).
   Before that, a model may store advice on cards the rules abstain on
   ([RT-RTE-review-advice](#rt-rte-review-advice)). Only a person's settle
   writes a decision.
7. **Questions.** Questions reach the Analyst
   ([RT-RTE-analyst-ask](#rt-rte-analyst-ask)) through the site, the MCP,
   HTTP Ask or Founder's `helix_foundry_ask`. The `foundry-ask-worker` runs the
   engine's `Ask` over a read-only proxy and stores the events and the answer.

### Founder loop

**Trigger and principal.** A person's message, their answers or their click on
a card queues a turn. Other turn sources are automation steps, Slack mentions
(per person or as a shared bot) and helper claims.

**Next-step owner.** The `foundry-agent-worker` claims `api`-runtime turns.
`Runner.Run` performs the following steps
([RT-RTE-founder-turn](#rt-rte-founder-turn)):

1. Resolves the workspace's ask model.
2. Opens a session as the principal.
3. Reads the principal's `Reach`.
4. Serves a closed tool list over an in-memory MCP client.

The model is the decision policy. Its standing instructions are a
natural-language system prompt ([RT-OBJ-founder-prompt](#rt-obj-founder-prompt)).
Tool authority is symbolic: the closed `Tools`, `GranteeTools` and `BotTools`
maps, intersected with the session's identity.

**Context.** Each call sends the thread transcript
([RT-OBJ-founder-transcript](#rt-obj-founder-transcript)) through `prompt()`.
That function changes what the model sees in three ways:

- Earlier turns' tool results are replaced by a stub, and their reasoning
  blocks are dropped.
- Past the token budget, whole oldest turns are dropped. The first message and
  the running turn are never dropped.
- The store keeps only the newest 200 messages.

**Executor and effect boundary.** Tools run as the principal through the API.
Each turn is capped at 8 calls per reply, 3 Analyst asks, `max_steps` model
calls, wall time and `max_usd`. A tool result is cut at 16 KiB.

Writes go through `prepare_operation`. For a person's turn, the action sink
seals the confirmation and stores a card, and the model receives no token
([RT-RTE-founder-action-card](#rt-rte-founder-action-card)). The person's
click on the card runs the action as the clicker through the site's
`:execute`, which queues a continuation turn.

**Persistence and recovery.** Every message and event is committed before the
next call. A retried attempt resumes from the committed transcript. Unanswered
calls run again: an ask reuses its client token, and a prepare finds its stored
action. An approved action is marked executing before it runs, so a replay
reports `unknown` and never runs it twice.

**Terminal output.** A turn ends with a `StopReason`: answered, asked, context,
steps, wall time, budget, max tokens or refused.

### Load-bearing guarantees and their alternate paths

**G1. Founder changes nothing itself.**

| Field | Value |
|---|---|
| Owner | `backend/agent` and `backend/integration` |
| Enforcement point | `ConfirmByPerson` in `integration.executeFoundry`, which refuses execution for that confirm mode. `prepareForPerson` hands the confirmation to the sink, never to the model. |
| Guarantee strength | `protocol` |
| Covered path | Worker turns of a person. |
| Alternate paths | Three, listed below. |
| Required external contract | The host's `SessionHost` must supply a session that really is the principal. |

- implementation conclusion status: wired
- operation conclusion status: uninspected

The alternate paths are:

- **Auto-run dashboards.** Founder creates a dashboard at once, with no card,
  when three conditions hold: the message was written on the site, it contains
  the whole word "dashboard", and the turn has `ReachWorkspace`
  ([RT-RTE-dashboard-autorun](#rt-rte-dashboard-autorun)). The trigger is a
  keyword in the person's text. It is not a check that the person asked for
  this particular dashboard.
- **Automation steps.** Founder runs, as the owner, any action that fits one the
  owner approved for the step (`automation.Fits`).
- **The CLI helper.** Its `/mcp` token is prepare-only.
  [RT-RTE-cli-helper-turn](#rt-rte-cli-helper-turn) records how far Foundry's
  tool restriction holds on each CLI.

**G2. Actions execute only after a person's confirmation.** This guarantee does
not cover external MCP clients. Under `ConfirmByCaller`, the calling agent
receives the confirmation token and may spend it itself. A person is asked only
when the client supports form elicitation on the 2026-07-28 protocol or later.
Otherwise "the agent's word stands" ([RT-RTE-mcp-execute](#rt-rte-mcp-execute)).
That path reaches the following operations, among others:

- `set_current_version`
- `create_load`
- `settle_review`
- `generate_ontology`
- `answer_generation_questions`

So the person-in-the-loop guarantees on version promotion and held-claim review
are policy at the site, plus identity checks at the API. The API admits any
caller authenticated as a user with the needed permission, including an agent
holding that user's MCP session. Whether a hosted MCP session can carry a user
identity without a human present depends on the excluded host's OAuth and is
not established here.

**G3. Review advice cannot settle reviews.** The advisor's store interface has
no settle or decision write
([RT-RTE-review-advice](#rt-rte-review-advice)). Strength is `invariant`
within Foundry's code: the type lacks the method. This holds only for the
advisor. Other settle paths are listed under G2.

- implementation conclusion status: wired

**G4. A preview revision never stores a version.** `FinishOntologyGeneration`
lets a success without a version through only when the stored input has
`revise.dry_run = true`. Strength is `protocol`, enforced by the SQL guard.

- implementation conclusion status: wired

### Distributed-parametric components

[RT-CMP-workspace-models](#rt-cmp-workspace-models) are the role models,
resolved per workspace by `ai.Resolver`. The engine's internal model use is
unobservable ([RT-CMP-ontology-agent](#rt-cmp-ontology-agent)). Within SRC-1,
no path updates model parameters ([RT-ABS-weight-updates](#rt-abs-weight-updates)).

### Change admission

The following changes are admitted:

| Change | Admitting route |
|---|---|
| Product configuration and knowledge | Ontology versions ([RT-RTE-version-promotion](#rt-rte-version-promotion), [RT-RTE-first-draft-autoload](#rt-rte-first-draft-autoload)) |
| Graph contents | Loads and held-claim releases ([RT-RTE-graph-load](#rt-rte-graph-load), [RT-RTE-review-settlement](#rt-rte-review-settlement)) |
| Unattended actions | Owner-approved workflow specs, which fix what automation steps may run; recorded in [RT-RTE-founder-action-card](#rt-rte-founder-action-card) |
| Agent capability | Closed tool lists and `Operations` maps |

Agent capability changes only through code. Founder's prompt changes only
through code (`PromptVersion` `assistant-22`).

Self-healing audits ([RT-RTE-heal-audit](#rt-rte-heal-audit)) produce
findings that a person may turn into a new version. The audit calls no model.
The contract's self-healing draft `Check` is not called by Foundry at this
commit ([RT-ABS-heal-check](#rt-abs-heal-check)).

### What remains unobserved

The following remain unobserved:

- Engine-internal prompting, extraction, verification, held-claim criteria and
  the Ask tool loop.
- Whether models comply with prompts.
- Whether drafts, answers or advice are correct.
- Hosted session and OAuth semantics.
- Slack worker internals beyond `backend/README.md`.
- The `foundry-document-worker`, `foundry-enrichment-worker` and `syncer`
  code paths, which were not inspected line by line.

## Shared records

### Components

#### RT-CMP-ontology-agent

Label: Ontology-agent engine sidecar

- Source-native identity: the `ontology-agent` image, gRPC service `ontology_agent.v1.Agent` (contract 4.35.0). It serves `Turn`, `Revise`, `Ingest`, `Extract`, `Ask`, `Read`, `Audit`, `Check`, `Assess`, `Probe` and `Title`.
- Representational form: opaque executable. Its model-facing prompts and tools are not inspectable within the boundary.
- Storage substrate: none of its own between calls ("keeps no state between turns"). It writes graph data into HelixDB loads.
- Fixity: the local install pins `ghcr.io/helixdb/ontology-agent:0.1.5` by digest in `local/compose.yaml`. The `FOUNDRY_AGENT_IMAGE` variable overrides that pin. Hosted pins are outside the boundary.
- Evidence: SRC-1 `backend/pb/proto/ontology_agent/v1/agent.proto` and `backend/ontologyagent/client.go` (`doctrine/design` for internals, `implementation` for Foundry's client).
- Distinct identity: no other declaration covers the engine.

#### RT-CMP-founder

Label: Founder agent loop

- Source-native identity: package `agent` (Go names: the Assistant), `Runner.Run` and `turnRun.loop` in `backend/agent/loop.go`, run by `foundry-agent-worker`.
- Representational form: symbolic control loop (code) around a natural-language model policy.
- Storage substrate: MySQL `foundry_agent_*` tables.
- Evidence: SRC-1 `backend/agent/loop.go` (`implementation`).

> (integration.SessionHost). It changes nothing itself: what it prepares, the
> --- `backend/agent/loop.go`

#### RT-CMP-workspace-models

Label: Workspace role models

- Source-native identity: `ai.Roles` with `Draft`, `Ask`, `Extract` and `Verify`, each a `Model{Name, Price}`, resolved per workspace by `ai.Resolver`. Founder runs on `Ask`, and review advice on `Verify`. Suggestions and company research run on the extraction model.
- Representational form: distributed-parametric, behind provider APIs (Anthropic, OpenAI, Azure, Bedrock, Cohere, Ollama, OpenAI-compatible).
- Storage substrate: provider-hosted or local (Ollama). Foundry stores only the name and price in the AI setting.
- Parameters change during operation: no Foundry path changes them ([RT-ABS-weight-updates](#rt-abs-weight-updates)). Provider internals are uninspected.
- Exact version pinned: no. Each role is a free-text model name chosen in Settings, not a snapshot pin enforced by Foundry.
- Mutable endpoint: yes. A provider alias, or an OpenAI-compatible server or Ollama tag, can resolve to another model under the same name.
- Evidence: SRC-1 `backend/ai/settings.go` (`implementation`).

> RoleVerify checks the facts read.
> --- `backend/ai/settings.go`

#### RT-CMP-agent-host

Label: CLI agent helper

- Source-native identity: `agent-host/`, which pairs with a standalone install and runs Founder turns on the owner's Claude Code (Agent SDK) or Codex (`codex app-server`).
- Representational form: TypeScript executor around a provider-native agent CLI.
- Storage substrate: the CLI's own sessions on the owner's computer, plus Foundry's transcript.
- Evidence: SRC-1 `agent-host/src/claude.ts` and `agent-host/src/codex.ts` (`implementation`).

### Operative objects

#### RT-OBJ-ontology-version

Label: Ontology version

- Source-native identity: an `OntologyVersion` row in format `agent_bundle`. Its definition holds the draft, the mappings TOML and the rule counts. `foundry_ontologies.current_version_id` selects the current version.
- Representational form: symbolic. Structured TOML and JSON items are compiled and consumed by the engine's `Ingest`, `Extract`, `Read` and `Ask`. Descriptions inside it are natural language that the engine's models read.
- Storage substrate: MySQL. Definitions are at most 3 MiB.
- Lineage: `generation_id` records the producing generation. `source` is `generated` for a draft and `manual` for a revision.
- Evidence: SRC-1 `backend/workers/foundry-ontology-worker/task.go`, `backend/store/ontology_generations.go`.

#### RT-OBJ-turn-state

Label: Engine session state

- Source-native identity: `foundry_ontology_generations.turn_state`, with `questions`, `answers`, `draft_rev` and `rounds`.
- Representational form: opaque engine state, up to 1 MiB, plus symbolic question records (`agentquestion`).
- Storage substrate: MySQL. It is never sent over the API and is dropped when the generation ends.
- Evidence: SRC-1 `backend/store/ontology_generations.go`, `backend/README.md`.

#### RT-OBJ-load

Label: Graph load

- Source-native identity: a `FoundryLoad`, one write of a version into a HelixDB graph. Every node and edge it writes carries `foundry_load`, along with the reviews, held claims and evidence the engine writes.
- Representational form: symbolic graph data with document quotes (natural-language evidence).
- Storage substrate: HelixDB (external). Job rows live in MySQL.
- Evidence: SRC-1 `backend/pb/proto/ontology_agent/v1/agent.proto` (`doctrine/design` for content).

#### RT-OBJ-review-decision

Label: Review decision

- Source-native identity: a `FoundryReviewDecision`. Its kinds are resolve (a name to an entity), prop (a chosen value), release (a held claim approved) and reject.
- Representational form: symbolic.
- Storage substrate: MySQL. Decisions are applied into the current load through resend jobs.
- Evidence: SRC-1 `backend/api/review_decisions.go`.

#### RT-OBJ-review-advice

Label: Model review advice

- Source-native identity: the advisor's stored pick per card: `rules`, `skipped`, `none` or `advised`, with option and evidence ids and a sanitized rationale.
- Representational form: symbolic ids plus capped natural-language rationale.
- Storage substrate: MySQL.
- Evidence: SRC-1 `backend/workers/foundry-graph-worker/review_advice.go`, `backend/reviewadvice/reviewadvice.go`.

#### RT-OBJ-heal-finding

Label: Self-healing finding

- Source-native identity: `foundry_heal_findings` and `foundry_heal_runs`. Each finding has a fingerprint, support and examples.
- Representational form: symbolic.
- Storage substrate: MySQL.
- Evidence: SRC-1 `backend/README.md`, `backend/workers/foundry-heal-worker/fill.go`.

#### RT-OBJ-founder-transcript

Label: Founder thread transcript

- Source-native identity: `foundry_agent_messages` (`keepMessages` 200), with events and actions.
- Representational form: natural language and tool blocks, consumed by the ask model.
- Storage substrate: MySQL.
- Evidence: SRC-1 `backend/agent/transcript.go`.

> const earlierResult = "[An earlier result, left out to save room: call the tool again if you need it.]"
> --- `backend/agent/transcript.go`

#### RT-OBJ-founder-prompt

Label: Founder system prompt

- Source-native identity: `systemPrompt`, plus surface and reach suffixes (`granteePrompt`, `botPrompt`, `slackPrompt`, `readOnlyPrompt`). `PromptVersion` is `assistant-22`.
- Representational form: natural language.
- Storage substrate: Go constants, shipped in the binary.
- Evidence: SRC-1 `backend/agent/prompt.go`.

#### RT-OBJ-agent-action

Label: Prepared action card

- Source-native identity: a `FoundryAgentAction`, holding operation, target, canonical payload, payload hash, a sealed confirmation, a display card and a status.
- Representational form: symbolic.
- Storage substrate: MySQL. The confirmation is sealed with the connectors' keyring.
- Evidence: SRC-1 `backend/agent/sink.go`.

### Routes

#### RT-RTE-ontology-generation

Label: Ontology generation turn

- Endpoints: a queued generation row leads, through `foundry-ontology-worker` and `Generator.Run` (engine `Turn`), to a version, questions, a retry or a failure.
- Progression: claim under lease, then stage sources, then one `Turn` with the session id set to the generation id, then `outcome()`, then `FinishOntologyGeneration`.
- Owner: `foundry-ontology-worker`. The engine owns the turn's internal steps.
- Context, state and action effects: the engine's context is the goal, the staged tables and documents, the earlier session state and the answers. The state written is a version, or the turn state and questions.
- Who proposes, decides and can veto: the engine's draft model proposes the draft. The worker stores it as a version, not a current one. A person decides currency, except in [RT-RTE-first-draft-autoload](#rt-rte-first-draft-autoload). Cancel (`:cancel`) can veto a live generation.
- Answer oracle: none in Foundry. Rule counts come from the engine and are not an expected answer.
- Operating mode: open requests.
- Improvement triggers: a revision request or a new generation by a person.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the generation's status, model and token usage, and either the stored draft version or the questions.
- Later read-back: on the next attempt after answers, the stored `turn_state` and answers return to the engine. The stored version is read back by later loads, revisions and Founder tools.
- Delegated visibility: the engine sees staged copies of tables and documents and the goal. Foundry never sends the turn state over its API.
- Selection predicate: the tables and sets named by the request. Each set contributes its newest `MaxSetDocuments` text documents. Sources new since the current version's generation are named in the brief.
- Invalidation or expiry: the turn state is dropped at a terminal outcome. A new round of questions replaces the last round and its answers.
- Activation or effect: uninspected — without traces, no evidence shows how the engine used the goal or the documents.
- Evidence limits: drafting logic is engine-internal (`doctrine/design` only).

> Task drafts queued ontologies one at a time with the ontology agent, and
> --- `backend/workers/foundry-ontology-worker/task.go`

#### RT-RTE-overdue-defaults

Label: Overdue question defaults

- Endpoints: a generation in `needs_input` past `answer_days` (7) receives the agent's recommended answers and is re-queued.
- Progression: `answerOverdue` on each tick, then `agentquestion.Check(..., nil, true)`, then `AnswerOntologyGeneration`.
- Owner: `foundry-ontology-worker` (code rule).
- Context, state and action effects: writes `answers` and re-queues the generation.
- Who proposes, decides and can veto: the engine proposes the recommended answers. A code timeout decides. A person can veto only by answering or cancelling before the deadline.
- Trigger: the time elapsed since `asked_at`.
- Proposed change: the answers that steer the next drafting turn.
- Admission: automatic, with no human contribution.
- Rejection ability: cancel the generation, or decline the later draft.
- Rollback or recovery: none for the answers themselves. The resulting draft still needs promotion, except for a `load_when_ready` first draft.
- Guidance that shaped the proposal: the engine's own `recommended` per question, which is persisted in the question record.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: none to a person. The worker logs that it answered with the agent's defaults.
- Later read-back: the next engine turn receives the defaulted answers with the turn state.
- Delegated visibility: inapplicable — no other agent receives the defaults.
- Selection predicate: generations asked before now minus `answer_days`, 50 per tick.
- Invalidation or expiry: inapplicable — the answers are consumed by the next turn.
- Activation or effect: uninspected — no trace shows a defaulted turn.
- Evidence limits: the code was inspected. Whether the engine treats defaulted answers differently from given ones is engine-internal.

> answered overdue ontology generation questions with the agent's defaults
> --- `backend/workers/foundry-ontology-worker/task.go`

#### RT-RTE-first-draft-autoload

Label: First-draft automatic load

- Endpoints: a first draft that succeeds with `load_when_ready` becomes the current version and gets a queued load job.
- Progression: `outcome()` builds `firstDraftLoad` unless `LoadRefusal` objects or the month's load budget is spent. `FinishOntologyGeneration` then inserts the version and calls `loadFirstDraft` in one transaction.
- Owner: `foundry-ontology-worker` and the store.
- Context, state and action effects: sets `current_version_id` and queues a `FoundryGraphJob` that the requester is credited with.
- Who proposes, decides and can veto: the engine proposes the draft. Code admits it. The person's earlier choice of `load_when_ready` is a workflow start, not approval of this content. An ontology that gained a current version in the meantime keeps it ("the user's choice stands").
- Trigger: a successful first-draft turn whose request carried `load_when_ready`.
- Proposed change: a new current ontology and its graph load.
- Admission: a code rule. `LoadRefusal` requires a finished draft whose rules were all evaluated and a generation that names its tables. A budget check follows.
- Rejection ability: a person can later make another version current or delete the load. Nothing gates the draft before it loads.
- Rollback or recovery: `SetCurrentOntologyVersion`, which the code calls "how a rollback works", and load deletion.
- Guidance that shaped the proposal: the person's goal and answers.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the generation succeeds with the version id. The requester is emailed on hosted deployments.
- Later read-back: the load becomes what the Analyst, Founder and MCP read.
- Delegated visibility: the engine `Ingest` receives the version.
- Selection predicate: `gen.Input.LoadWhenReady && gen.Input.Revise == nil`.
- Invalidation or expiry: the load is skipped if a current version or a live load appeared in the meantime.
- Activation or effect: uninspected — no trace.
- Evidence limits: implementation was inspected. The README states the sample flow uses this path.

> if gen.Input.LoadWhenReady && gen.Input.Revise == nil {
> --- `backend/workers/foundry-ontology-worker/task.go`

> A first draft's success (Load) also makes the draft current and queues
> --- `backend/store/ontology_generations.go`

#### RT-RTE-version-promotion

Label: Version promotion and revision

- Endpoints: a person (or an MCP caller) runs `SetCurrentOntologyVersion`, or `ReviseOntologyVersion` with up to 100 put or remove edits. The latter queues a revision generation that the engine's `Revise` dry-runs against the current load and that is stored as a `manual` version.
- Progression: API check, then store, using an expected-current compare-and-set. Revision: API, then queue, then worker, then engine `Revise` ("the caller alone persists a new version"), then a version (or a preview only, with `dry_run`).
- Owner: the API handler, then the worker.
- Context, state and action effects: changes `current_version_id`. Revisions add versions.
- Who proposes, decides and can veto: a person or an agent proposes edits. The engine refuses edits for evidence, budget or an invalid load. A person or caller makes the version current.
- Answer oracle: the engine's dry-run measurements against the load (`revise_result`). These are measured effects on the current data, not expected answers.
- Operating mode: open requests.
- Trigger: a person's or caller's request. A heal finding's "Add this link" calls `SetCurrentOntologyVersion` with `fill_finding`.
- Proposed change: a new current ontology.
- Admission: an API permission check. `ConfirmByCaller` or a card applies when the request arrives through the MCP or Founder ([RT-RTE-mcp-execute](#rt-rte-mcp-execute), [RT-RTE-founder-action-card](#rt-rte-founder-action-card)).
- Rejection ability: the expected-current check refuses a stale caller. Engine refusals are results.
- Rollback or recovery: point back to an earlier version.
- Guidance that shaped the proposal: the edits and the parent definition. The `revise_result` report persists.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the version, with `is_current`.
- Later read-back: later loads, asks and Founder reads use the current version.
- Delegated visibility: the engine sees the revision request and the load through the read-only proxy.
- Selection predicate: the version id named by the caller.
- Invalidation or expiry: a compare-and-set conflict refuses the request.
- Activation or effect: uninspected — no trace.
- Evidence limits: handlers were inspected. Revise internals are engine-side.

> SetCurrentOntologyVersion points the ontology at a version, provided it
> --- `backend/api/ontology.go`

> ReviseOntologyVersion queues edits; the worker owns every engine call.
> --- `backend/api/ontology.go`

#### RT-RTE-graph-load

Label: Graph load and extraction

- Endpoints: a graph job for a version runs, through `foundry-graph-worker`, the engine's `Ingest` (tables) and `Extract` (documents), producing a load with facts, reviews and held claims.
- Progression: claim, then optional People-enrichment step, then `Ingest`, then `Extract` in chunks. Each document's model output streams as an `artifact` and is saved for replay.
- Owner: `foundry-graph-worker`. The engine's extract and verify models produce document facts.
- Context, state and action effects: writes the HelixDB load. Foundry stores job reports and artifacts.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the job report and load status.
- Later read-back: the load serves Read, Ask, review cards and audits. Saved artifacts replay on resend with no model call.
- Delegated visibility: the engine sees the version, the tables and the documents.
- Selection predicate: the version's mappings and the document sets in scope.
- Invalidation or expiry: a newer load replaces this one as current. Documents that leave a source window are expired from loads.
- Activation or effect: uninspected — which claims are held, and why, is engine-internal.
- Evidence limits: `doctrine/design` for extraction and verification. The worker was inspected only at outline level.

#### RT-RTE-review-settlement

Label: Review settlement

- Endpoints: a person's settle (`SettleFoundryReview`, or batches of up to `maxSettleItems`) produces a decision, which is applied to the current load by a resend job.
- Progression: read the reviews and entities from the graph, then `decisionOf`, then one store write, then resend. A resolve, release or prop decision is applied at once. A reject is only saved.
- Owner: the API. The engine writes from the review that the load keeps.
- Context, state and action effects: changes graph facts (a released claim, a chosen value, a resolved name). Decisions persist and carry to later loads.
- Who proposes, decides and can veto: the engine proposes reviews and holds claims. A model may advise ([RT-RTE-review-advice](#rt-rte-review-advice)). The settling caller decides. With `expect_open`, a card that another person already decided is refused.
- Answer oracle: none. Randomly drawn releases and rejects are additionally kept as labels (`labelDrawnClaim`). Their consumer was not inspected.
- Operating mode: open requests.
- Trigger: a person's choice, or the MCP or Founder `settle_review`.
- Proposed change: a change to graph knowledge.
- Admission: identity and permission checks at the API. Through the MCP, the human gate is the client's elicitation, when present ([RT-RTE-mcp-execute](#rt-rte-mcp-execute)).
- Rejection ability: reject a held claim.
- Rollback or recovery: uninspected — whether a decision can be reversed was not traced.
- Guidance that shaped the proposal: the evidence quotes and the advice shown on the card.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the decision and whether it was applied.
- Later read-back: the decisions are sent with later loads. Readers leave rejected claims out of what needs review.
- Delegated visibility: the engine receives decisions on resend.
- Selection predicate: the card's review key on the current ready load.
- Invalidation or expiry: a decision made on a load that is no longer current is carried, and stays pending until applied.
- Activation or effect: uninspected — no trace.
- Evidence limits: only doc comments were read. Engine write semantics are contract-level.

> held claim, applies to the current load at once: it joins that load's
> --- `backend/api/review_decisions.go`

> that a held claim is wrong, is only saved: nothing is written or sent, and
> --- `backend/api/review_decisions.go`

#### RT-RTE-review-advice

Label: Review advice on abstentions

- Endpoints: cards the rules abstain on (`tied_candidates`, `values_split`, `few_quotes`) are sent to the workspace's verify model, which stores a pick shown on the card.
- Progression: claim a load owed advice, then sort the cards, then call the model (`cards_per_call`), then `Parse`, then store.
- Owner: the graph worker's advisor.
- Context, state and action effects: stores advice only. Graph strings are wrapped as untrusted data, and the model picks only ids.
- Who proposes, decides and can veto: the model proposes. Only a person decides.
- Answer oracle: none.
- Operating mode: background, gated by `foundry.reviews.advise` and the plan.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the advice row per card.
- Later read-back: the site shows the advice while the card still offers those choices.
- Delegated visibility: the model sees review quotes and choices.
- Selection predicate: open name and value cards with a rule abstention, in walk order.
- Invalidation or expiry: advice is shown only while the card's choices are unchanged.
- Activation or effect: uninspected — no evidence that advice changes people's decisions.
- Evidence limits: doc comments and package headers only.

> way to settle or decide anything (adviceStore): only a person does.
> --- `backend/workers/foundry-graph-worker/review_advice.go`

#### RT-RTE-heal-audit

Label: Self-healing audit

- Endpoints: the current load runs, through the `foundry-heal-worker`, the engine's `Audit` (pages of up to 1,000 documents) and produces stored findings. A person's "Add this link" then moves the load and fills it.
- Progression: on load-current and nightly, when `foundry.heal.enabled` is set. Each complete audit replaces earlier findings. Fills are collected and resumed across ticks.
- Owner: `foundry-heal-worker`. The audit is engine code with no model call.
- Context, state and action effects: writes findings. A fill writes graph data once a person has acted.
- Who proposes, decides and can veto: the audit proposes (route findings). A person decides (dismiss, or "Add this link"). Findings also seed Founder's "changes" suggestions.
- Answer oracle: none.
- Operating mode: scheduled background. It is off by default.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: findings on the Suggestions page.
- Later read-back: findings feed `suggest.SetupOf` for Founder's prompts and the person's later version choices.
- Delegated visibility: inapplicable — no model reads the audit.
- Selection predicate: the current load's documents, page by page.
- Invalidation or expiry: a complete audit replaces earlier findings. Dismissals hold per spelling.
- Activation or effect: uninspected — no trace.
- Evidence limits: `Audit` internals are contract-level.

> It writes nothing and calls no model.
> --- `backend/pb/proto/ontology_agent/v1/agent.proto`

#### RT-RTE-analyst-ask

Label: Analyst question

- Endpoints: a question (from the site, MCP, HTTP Ask or Founder) runs, through `foundry-ask-worker`, the engine's `Ask` over a read-only proxy and yields `answered`, `cannot_answer`, `budget_exhausted` or `failed`.
- Progression: a durable question row is claimed, events are flushed every 500 ms, and the result is stored.
- Owner: `foundry-ask-worker`. The engine's ask model runs the tool loop.
- Context, state and action effects: read-only against the graph. Stores the question, events and answer.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the cited answer, visuals and queries.
- Later read-back: up to five earlier answered turns of the thread are sent with each new question (`History`).
- Delegated visibility: the engine sees the load (narrowed by `visibility` for grantees), the question, the focus and the history.
- Selection predicate: the thread's newest answered turns, at most `MaxAskHistory`.
- Invalidation or expiry: narrowing grants hides the answers.
- Activation or effect: uninspected — the engine's use of history is internal.
- Evidence limits: request shape inspected. Ask is engine-internal.

> MaxAskHistory is the most earlier turns of its thread a question carries.
> --- `backend/ontologyagent/ask.go`

#### RT-RTE-founder-turn

Label: Founder turn loop

- Endpoints: a queued agent turn becomes, through `Runner.Run` and `turnRun.loop`, model calls and tool calls, ending in a `StopReason`.
- Progression: resolve the model, open the session and reach, serve the tools, read the transcript, then loop over (budget checks, model stream, commit, tools).
- Owner: `foundry-agent-worker`. The model decides its next steps.
- Context, state and action effects: the context is the system prompt, the tools and `prompt(transcript)`. Effects happen only through tools ([RT-RTE-founder-action-card](#rt-rte-founder-action-card)).
- Working-context control: transcript compaction is a code rule. Earlier turns' tool results become a stub that tells the model to call again, and reasoning goes only to the same model. Whole oldest turns are dropped past `budget`, which is the smaller of `context_tokens` and three quarters of the window's room. Storage keeps only the newest 200 messages. Analyst asks run as separate engine questions that return only a compact result (an isolated frame).
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: text and events shown live. Tool results are cut at 16 KiB.
- Later read-back: later turns of the thread read the stored transcript, minus earlier tool results and reasoning.
- Delegated visibility: Analyst questions see only their own question and history.
- Selection predicate: the whole thread transcript, then compacted by `prompt()`.
- Invalidation or expiry: the 200-message cap, budget-driven dropping, and thread deletion or purge (Slack retention 30 days).
- Activation or effect: uninspected — no traces.
- Evidence limits: loop and transcript code inspected. Model compliance is not established.

> Drop whole turns after the first message, oldest first, never the turn running.
> --- `backend/agent/transcript.go`

> maxCallsPerReply = 8
> --- `backend/agent/loop.go`

#### RT-RTE-founder-action-card

Label: Founder action card

- Endpoints: the model calls `prepare_operation`, which goes through `ConfirmByPerson` to `actionSink.Record`, producing a stored card. A person's click runs `:execute` as the clicker, which queues a continuation turn.
- Progression: `ValidateFoundryOperation` as the person, then `Record` (seal confirmation, draw card, dedupe by payload hash). An automation-approved or autoRun action is stored as executing and run through `RunAction`.
- Owner: the sink. The person decides.
- Context, state and action effects: no effect until the click, except for automation-approved and autoRun actions.
- Who proposes, decides and can veto: the model proposes. A person decides by clicking or dismissing. For automation steps, the owner's prior approval of `allow` actions decides. For Slack bot mode, an owner or admin reviews and runs (`Proposals`). Under `ReachGrants`, the sink allows nothing.
- Answer oracle: none.
- Operating mode: open requests, plus automation runs.
- Trigger: the model's tool call.
- Proposed change: any of the operations in `agent.Operations`: product data, versions, loads, reviews, dashboards, workflows and connectors.
- Admission: a per-action human click, except in the alternates listed under G1.
- Rejection ability: dismiss, or let the card expire.
- Rollback or recovery: per operation. The executing mark prevents a double run.
- Guidance that shaped the proposal: the system prompt and transcript. The card's `display` is drawn by Foundry, not by the model.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the model gets `AwaitingPerson`, or `RanApproved` with an untrusted result.
- Later read-back: the continuation turn reads the action's result.
- Delegated visibility: inapplicable — no sub-agent.
- Selection predicate: the operation must be in `Operations` and allowed by `Reach`.
- Invalidation or expiry: cards expire. A replay after the person decided is refused.
- Activation or effect: uninspected — no traces.
- Evidence limits: `sink.go` lines 1–260 inspected. `RunAction` and card drawing were not read line by line.

> only the person runs a prepared action, from Foundry
> --- `backend/integration/foundry_actions.go`

#### RT-RTE-dashboard-autorun

Label: Dashboard auto-run

- Endpoints: a person's site message containing "dashboard" or "dashboards" leads the model to prepare `create_dashboard` on its own workspace, which runs at once as the person.
- Progression: `autoRuns` checks the operation map, `ReachWorkspace`, the target workspace and `askedForDashboard`, then runs through `runApproved` with `Auto`.
- Owner: the sink's code rule.
- Context, state and action effects: creates an unpinned, unpublished dashboard. The site offers Undo.
- Who proposes, decides and can veto: the model proposes. A keyword rule on the person's message admits. The person can undo afterwards.
- Trigger: a keyword in the message.
- Proposed change: a new dashboard (queries only, no data).
- Admission: code, by keyword. This is not per-content approval.
- Rejection ability: Undo, which deletes the dashboard.
- Rollback or recovery: `DeleteFoundryDashboard`.
- Guidance that shaped the proposal: the system prompt and the message.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: an `action_result` event marked `auto`.
- Later read-back: the dashboard appears in later reads.
- Delegated visibility: inapplicable — no sub-agent.
- Selection predicate: `turn.Kind == message`, `Surface == site`, and the `dashboardWord` regex matches.
- Invalidation or expiry: inapplicable — the action runs once.
- Activation or effect: uninspected — no trace.
- Evidence limits: implementation inspected.

> return turn.Kind == model.FoundryAgentTurnMessage && turn.Surface == model.FoundryAgentSurfaceSite && dashboardWord.MatchString(turn.Input)
> --- `backend/agent/sink.go`

#### RT-RTE-mcp-execute

Label: MCP prepare and execute

- Endpoints: an external MCP client authenticated as a user calls `helix_foundry_prepare_operation`, which returns a confirmation token to the caller, then `helix_foundry_execute_operation`, which runs the action.
- Progression: validate and authorize, then prepare the confirmation (five minutes). On execute, ask the person only if the client supports form elicitation; then consume the confirmation once and execute.
- Owner: `integration.Service`. The client agent decides.
- Context, state and action effects: any offered operation, including `set_current_version`, `create_load` and `settle_review` (user-only).
- Who proposes, decides and can veto: the external agent proposes and executes. A person vetoes only through client elicitation, when the client supports it.
- Trigger: an external agent's call.
- Proposed change: versions, loads, review decisions, dashboards, workflows and other operations.
- Admission: identity and permission checks. Human confirmation is client-dependent.
- Rejection ability: a client-side decline (`ErrDeclined`).
- Rollback or recovery: per operation.
- Guidance that shaped the proposal: the external agent's own context and the MCP tool descriptions.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the operation result, marked untrusted.
- Later read-back: as for each operation.
- Delegated visibility: the external agent sees tool outputs.
- Selection predicate: the operations offered to the identity (`everyOperation` or `memberOperations`).
- Invalidation or expiry: confirmation expiry, five minutes. A confirmation runs once.
- Activation or effect: uninspected — no trace.
- Evidence limits: implementation inspected for the standalone service. Hosted OAuth is excluded.

> the client can't ask (the agent's word stands, as
> --- `backend/integration/elicit.go`

> generate_ontology, answer_generation_questions and settle_review are user-only.
> --- `backend/integration/foundry_actions.go`

An unconfirmed write sits beside this route. `helix_foundry_send_pieces` writes
data to an API source without confirmation. A later generation or load can
read that data, and an agent can read it back through `helix_foundry_recall`.
The memory analyst owns that retained path. Local setup disables API sources.

> is not confirmed: it only writes data to a source a person made.
> --- `backend/integration/foundry_event_sources.go`

#### RT-RTE-cli-helper-turn

Label: CLI helper turn

- Endpoints: a helper on the owner's computer claims a turn, gets an `hxr_` token bound to the claim, runs Claude Code or Codex against Foundry's `/mcp` (prepare-only, 25 calls, 3 questions), and reports text and the end of the turn.
- Progression: long-poll `claim`, then run the CLI with Foundry's system prompt, then `renew`, `text` and `finish`.
- Owner: `agent-host`. The CLI's model decides.
- Context, state and action effects: Foundry tools only, as the turn's person, prepare-only.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the model's text, shown in the thread.
- Later read-back: the CLI resumes its own session, and Foundry supplies the thread in words when the CLI has lost it.
- Delegated visibility: the CLI sees Foundry's prompt and tool outputs.
- Selection predicate: due turns of the helper's runtime (`claude_code`, `codex`).
- Invalidation or expiry: lease end, wall time and helper revocation.
- Activation or effect: uninspected — no trace.
- Evidence limits: the Claude path removes built-in tools (`tools: []`), the user's MCP servers and the user's settings. The Codex path keeps the person's own Codex configuration (MCP servers, plugins). It turns off shell and exec tools by override, declines approvals, and refuses to run if a managed config overrides those settings. The person's other MCP servers under Codex are a capability surface outside Foundry's tool list.

> no built-in tool (tools: []), so no shell, file or web tool exists;
> --- `agent-host/src/claude.ts`

> Codex runs with the person's own Codex configuration (their MCP servers,
> --- `agent-host/src/codex.ts`

### Claims

#### RT-CLM-traced-values

Label: Every value traced

- Claimed operation: loads keep where every value came from, a table row or a quote in a document.
- Source: SRC-1 `README.md` (`doctrine/design`). The engine's write semantics are not inspectable.

> that keep where every value came from: a table row, or a quote in a document.
> --- `README.md`

#### RT-CLM-values-wait-review

Label: Disputed values wait

- Claimed operation: values that documents disagree on wait for a person's review. Implemented on Foundry's side as review cards and settlement ([RT-RTE-review-settlement](#rt-rte-review-settlement)). The criteria for holding a value are engine-internal.
- Source: SRC-1 `README.md`.

> Values documents disagree on wait for your review.
> --- `README.md`

#### RT-CLM-workflow-approval

Label: Workflows need owner click

- Claimed operation: an automation runs only after its owner approves its spec with a click in Foundry. No MCP tool approves.
- Source: SRC-1 `backend/README.md` (`doctrine/design`). The automation worker was not inspected line by line.

> It runs only once its owner approved its spec with a click in Foundry
> --- `backend/README.md`

### Evidenced absences

#### RT-ABS-heal-check

Label: Heal Check not called

- Status: absent
- Searched roots and files: `backend/` Go sources at `fa7bf4d4f5ff513aa4288d131555930bf87447dc`, excluding `_test.go` and generated `pb/gen`. Also the `Client` methods in `backend/ontologyagent/`.
- Query: `grep -rn "Agent/Check\|AgentClient.Check\|\.Check(ctx"`. Also a listing of `func (c *Client)` methods, which include `Revise` and `Audit` but no `Check`.
- Evidence: no matches. The vendored contract README states the same.
- Conclusion supported: Foundry's heal path ends at audit findings and person-chosen versions. The engine's self-healing draft gate (`Check`) and Revise's `origin` are not exercised from this repository.
- Conclusion prevented: none about engine-internal use of `Check` by other callers.

> the foundry-heal-worker calls `Audit`, and Foundry calls no `Check` and sends no Revise `origin`.
> --- `backend/pb/proto/ontology_agent/v1/README.md`

#### RT-ABS-weight-updates

Label: No model weight updates

- Status: absent
- Searched roots and files: `backend/`, `src/` and `agent-host/` (`.go` and `.ts`) at the reviewed commit.
- Query: case-insensitive `fine-?tun|finetun|LoRA|training job`. The only match was the identifier `labelColorAt` in `src/web/areas/explore/explorer/lib/theme.ts`, a false positive.
- Evidence: no fine-tuning or training path. The backend README states that nothing is used to train a model (Slack feed section).
- Conclusion supported: within Foundry's code, the role models' parameters do not change through Foundry's operation.
- Conclusion prevented: none about provider-side training or the engine's internals.

### Behavioral-authority paths

#### RT-BAP-founder-prompt

Label: Founder prompt authority

- Consumer: the Founder model (ask model) on every call of every turn, and the CLI model on helper turns (appended to the CLI's own preset for Claude Code, replacing it for Codex).
- Channel: the system prompt, built from [RT-OBJ-founder-prompt](#rt-obj-founder-prompt) plus reach and surface suffixes.
- Force: natural-language instruction. Hard limits come from the code (tool lists, the sink and caps), not from the prompt.
- Horizon: every turn until a code release changes `PromptVersion`.

#### RT-BAP-current-version

Label: Current version authority

- Consumer: the engine's `Ingest`, `Extract`, `Read`, `Ask` and `Audit` on later loads and questions, and Founder's reads.
- Channel: `current_version_id`, which selects [RT-OBJ-ontology-version](#rt-obj-ontology-version).
- Force: symbolic and determining. The mappings decide what is loaded, and the types and rules decide what can be asked.
- Horizon: until another version is made current.

#### RT-BAP-review-decisions

Label: Review decision authority

- Consumer: the engine on resend jobs and later loads.
- Channel: decisions sent with loads ([RT-OBJ-review-decision](#rt-obj-review-decision)).
- Force: override. Decisions resolve names, set values and release held claims.
- Horizon: carried across later loads of the ontology. Exactly how far was not fully traced.

#### RT-BAP-thread-history

Label: Thread history authority

- Consumer: later Founder turns of the same thread, and later Analyst questions of the same question thread.
- Channel: the compacted transcript ([RT-OBJ-founder-transcript](#rt-obj-founder-transcript)), and up to 5 earlier Analyst turns.
- Force: natural-language context.
- Horizon: one thread, bounded by 200 messages, the token budget and retention.

## Annotations

none
