---
type: agentic-system-analyses/types/agentic-system-workflow-report.md
description: "Workflow account of Helix Foundry at fa7bf4d4f5ff513aa4288d131555930bf87447dc: one Founder action from a person's message through the model's prepared card, the person's click, re-checked execution and the continuation turn"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry workflow report

## Workflow account

**Selected workflow and why.** The traced workflow is one Founder action on
the site: a person asks Founder for a change, the model reads and may ask the
Analyst, prepares an action, the person runs it with a click, and Founder
continues from the result. It was selected for three reasons. First, it is
the only multi-step agent workflow whose every model-facing step runs in this
repository: drafting, extraction and Analyst answering run inside the
ontology-agent engine, whose source is outside the boundary. Second, it
crosses four principals in sequence: the person, the Founder model, Foundry's
code and the person again. Third, it has explicit acceptance, rejection and
recovery points. The ontology generation and review workflow
([RT-RTE-ontology-generation](runtime.md#rt-rte-ontology-generation),
[RT-RTE-graph-load](runtime.md#rt-rte-graph-load),
[RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement)) is the
system's central product loop, but its consequential model steps are
engine-internal; the runtime member already traces its Foundry side.

**Evidence basis.** All findings come from SRC-1 at the reviewed commit, read
at the `implementation` layer. Files inspected beyond the runtime member's
list: `backend/agent/loop.go` (whole), `backend/agent/sink.go` (whole),
`backend/agent/action.go`, `backend/agent/ask.go` (lines 1–120),
`backend/agent/prompt.go` (`actionResultText`), `backend/agent/tools.go`
(`withAskClientToken`, `Operations` comment), `backend/integration/agent.go`
(lines 150–408), `backend/integration/foundry_actions.go` (lines 200–440),
`backend/api/agent.go` (lines 590–840), `backend/store/foundry_agent.go`
(lines 40–100, 270–310, 1000–1180) and
`backend/workers/foundry-agent-worker/task.go` (lines 186–245). No run traces
exist, so every step below is shipped code, not observed execution. Whether
the model follows its instructions, whether people read cards before
clicking, and whether the workflow succeeds in practice are all
`uninspected`.

### The trace

1. **Request.** A person's site message queues a `FoundryAgentTurn` of kind
   `message`. The store admits it only if the thread has no live turn and no
   action running, within hourly and monthly limits (SRC-1,
   `backend/store/foundry_agent.go`).

2. **Turn start.** The `foundry-agent-worker` claims the turn under a lease
   and runs `Runner.Run`
   ([RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn)). For a person, the
   session is opened with `ConfirmByPerson{Sink: sink}`, so every prepare the
   model makes goes to the action sink rather than returning a token (SRC-1,
   `backend/agent/loop.go`). The worker reads the person's reach before any
   tool is offered and serves only the reach's tool list.

3. **Delegation to the Analyst.** The model may call `helix_foundry_ask`
   ([RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask)). Code forces a
   client token derived from the turn and tool-use ids onto the call, so a
   replayed attempt reuses the same question rather than spending again
   (SRC-1, `backend/agent/tools.go`). A turn runs at most three asks, and
   further asks are answered unrun with a reason. The Analyst sees only its
   own question and history, and returns a compact result to Founder's
   transcript. The engine's handling of the question is not inspectable.

4. **Prepare (model → Foundry code).** The model calls
   `helix_foundry_prepare_operation` with an operation, target and payload.
   `prepareForPerson` refuses operations the sink does not allow, then runs
   `ValidateFoundryOperation` as the person: strict payload parsing and
   authorization (SRC-1, `backend/integration/agent.go`,
   `backend/integration/foundry_actions.go`). It prepares a confirmation
   bound to operation, target, audience and payload hash
   ([WF-OBJ-confirmation-binding](#wf-obj-confirmation-binding)), and hands
   everything to the sink.

5. **Card (Foundry code → person).** `actionSink.Record` draws the card as
   the person reads the workspace, refusing targets in another workspace or
   ontologies the workspace does not hold. It records whether the person
   named the target in this thread (`TargetNamedByUser`), so a card whose
   target only the model chose says so. It seals the confirmation token and
   stores the action as `prepared` in one write
   ([RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card)).
   The token never reaches the model:

   > confirmation's token sealed with the connectors' keyring, under the
   > --- `backend/agent/sink.go`

   The model reads `awaiting_person` and an instruction to stop:

   > Say in a sentence what it will do and stop: when they run it, you are told its result and go on from there.
   > --- `backend/integration/agent.go`

   The turn ends when the model stops calling tools (`StopAnswered`), or at a
   step, wall-time, context or budget limit (SRC-1, `backend/agent/loop.go`).
   Nothing in code ends the turn when a card is stored; the instruction to
   stop is natural-language guidance. A further prepare in the same turn
   would make another card.

6. **Click (person → API).** The person's click calls
   `ExecuteFoundryAgentAction` with the action id and the payload hash the
   card showed ([WF-RTE-click-execute](#wf-rte-click-execute)).
   `ClaimFoundryAgentAction` moves the action from `prepared` to `executing`
   in one transaction, only if it is the caller's, still prepared, for the
   payload shown, unexpired, and its thread is idle (SRC-1,
   `backend/store/foundry_agent.go`).

7. **Execution (API → integration, as the person now).** `RunAction` opens a
   new session as the person with `ConfirmByCaller`, unseals the token and
   calls `ExecuteForPerson`, which validates and authorizes the operation
   again as the person at that moment and consumes the confirmation once
   (SRC-1, `backend/agent/action.go`, `backend/integration/agent.go`). The
   end is `succeeded`, `failed` (refused before the confirmation was spent,
   or by the backend after), or `unknown` (the confirmation was spent and the
   answer lost). For `create_workflow` and `update_workflow`, a successful
   click also approves the spec the card showed (`approveOnClick`, SRC-1,
   `backend/api/agent.go`).

8. **Continuation (API → Founder).** `FinishFoundryAgentAction` records the
   end and, in the same transaction, queues an `action_result` turn on the
   same thread with the action's result as its first event (SRC-1,
   `backend/store/foundry_agent.go`). That turn opens with
   `actionResultText`, which tells the model how the action ended and what to
   do next ([WF-BAP-action-result-text](#wf-bap-action-result-text)).

9. **Delivery.** The workflow is delivered when two things are committed: the
   action's terminal status, and the continuation turn's final model message
   ending with a `StopReason`. The person sees the action-result event at
   once, and the model's account of it when the continuation finishes.

### Who delegates what to whom

| Handoff | From → to | What it supplies | What the receiver cannot do |
|---|---|---|---|
| Turn | Person → Founder model | Message, page context, compacted transcript, reach-filtered tools | Act outside the tool list or the person's permissions |
| Question | Founder model → Analyst (engine `Ask`) | Question, focus, up to five earlier answered turns | Write to the graph (read-only proxy) |
| Prepare | Founder model → sink | Operation, target, payload | Receive the confirmation token or run the action |
| Card | Sink → person | Foundry-drawn display, `TargetNamedByUser`, expiry | Change the payload: the click carries the shown hash |
| Click | Person → API → integration | Action id, payload hash | Skip re-validation and re-authorization as the person now |
| Result | API → Founder (continuation turn) | Status, error, result marked untrusted | Re-run the action: a replayed prepare after a decision is refused |

### What verification can accept or reject

Verification is a series of code checks on identity, form and state, ending
in one human judgment. None of the checks judges whether the proposed action
is the right one for the person's request.

- **Operation set.** The sink allows only `Operations` for a workspace-reach
  person; a restricted member's sink allows nothing (SRC-1,
  `backend/agent/sink.go`).
- **Prepare-time validation.** `ValidateFoundryOperation` rejects malformed
  payloads and unauthorized callers, with refusals returned to the model as
  tool errors it can read and react to.
- **Card-time target checks.** Cross-workspace targets and missing
  ontologies, dashboards or workflows are refused.
- **Dedupe and pending cap.** The same payload in a turn returns the stored
  action; a payload already decided is refused with a message telling the
  model not to prepare it again. `maxPending` bounds outstanding cards.
- **Click-time checks.** Ownership, `prepared` status, payload-hash match,
  expiry and an idle thread. A mismatch refuses:

  > the action shown is not the one prepared; reload it
  > --- `backend/store/foundry_agent.go`

- **Execute-time re-check.** Validation and authorization run again as the
  person now; the confirmation must match operation, target, audience and
  payload hash and is consumed once.
- **Human judgment.** The person's click is the only acceptance of content.
  There is no answer oracle; the person judges from Foundry's card, not the
  model's description. Whether people inspect cards is unobserved.

Alternate paths skip the click: dashboard auto-run
([RT-RTE-dashboard-autorun](runtime.md#rt-rte-dashboard-autorun)) and
automation steps that fit an owner-approved action. Both still re-validate
and consume a confirmation through `RunAction`.

### Failure and rejection paths

- **Person rejects.** Dismissing records the person's no
  (`DismissFoundryAgentAction`); an unclicked card expires. Whether a
  dismissal reaches the model in a later turn was not traced beyond the API
  handler and store comment.
- **Card expired.** The click marks the action `expired` and refuses.
  `RefreshFoundryAgentAction` re-prepares it with no model call
  ([WF-RTE-action-refresh](#wf-rte-action-refresh)).
- **Changed card or busy thread.** Refused at claim; nothing runs.
- **Re-check fails at execute.** The action ends `failed` with the tool's
  words, and the continuation tells the model to explain why.
- **Lost answer.** The action ends `unknown`. A stale `executing` action is
  also swept to `unknown` the next time the thread is locked:

  > the action stopped without saying how it ended; check its result before running it again
  > --- `backend/store/foundry_agent.go`

  The continuation then instructs the model to read state before claiming an
  outcome:

  > It may or may not have taken effect: read its state with the tools before saying which, and never prepare it again until you know.
  > --- `backend/agent/prompt.go`

  This is a natural-language instruction; compliance is not established.
  Code still prevents re-running the same action, since `unknown` is never
  claimable again.
- **Turn attempt fails.** The worker retries a non-permanent `Failure` after
  `RetryBackoff`, ends the turn on a permanent one or after `MaxAttempts`,
  and settles nothing when the lease was lost
  ([WF-RTE-turn-retry](#wf-rte-turn-retry)). A retried attempt resumes from
  the committed transcript; the ask reuses its client token and the prepare
  finds its stored action.
- **No continuation.** On a helper-runtime thread with no helper online, the
  click ends without a continuation turn and the thread waits for the
  person's next message (SRC-1, `backend/api/agent.go`). If another turn went
  live first, the click's end stands and the continuation is skipped.

### Who recovers

Code recovers mechanical failures: worker retries, transcript resumption,
idempotent asks and prepares, executing marks, stale-action sweeps and
model-free refresh. The person recovers judgment failures: rejecting a card,
refreshing an expired one, or sending a new message after a permanent
failure. The model is asked to recover epistemic uncertainty after an
`unknown` end, through instructions only. No route has the model or code
verify that the action achieved what the person asked for.

### Evidence limits

- Shipped code establishes the wiring, not that any step ran. All
  operation conclusions are `uninspected`.
- The Analyst step's behaviour inside the engine is `doctrine/design` only.
- Hosted `SessionHost` and `Confirmations` implementations are outside the
  boundary; the guarantee that the worker's and API's sessions bind the same
  principal rests on the host contract stated in
  `backend/integration/agent.go`.
- `Cards.Draw` (the display content), `RunAction`'s per-operation `Execute`
  bodies and the dismiss store path were not read line by line.

## Shared records

### Components

none declared in this member

### Operative objects

#### WF-OBJ-confirmation-binding

Label: Action confirmation binding

- Source-native identity: a `ConfirmationBinding` prepared by `s.Confirmations.Prepare` with `Operation`, `Target`, `Audience` and `PayloadHash`, returning an id, a token and `ExpiresAt`; consumed once by `s.Confirmations.Consume` with the same fields (SRC-1, `backend/integration/agent.go`, `backend/integration/foundry_actions.go`).
- Representational form: symbolic. The payload hash is computed from the canonical payload, so the same action hashes the same at prepare and execute.
- Storage substrate: the host's `Confirmations` port, whose implementations were not inspected. For a Founder action, the token is also held sealed in the action row.
- Evidence: SRC-1 `backend/integration/foundry_actions.go` (`implementation`).
- Distinct identity: [RT-OBJ-agent-action](runtime.md#rt-obj-agent-action) stores the sealed token and confirmation id, but the binding is prepared, checked and consumed by the confirmations service independently of the action row, and the MCP path ([RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute)) uses it with no action row at all. It is therefore not a part of exactly one supplied record.

> FoundryOperation is one validated and authorized action. Its payload is canonical, so the
> --- `backend/integration/foundry_actions.go`

### Routes

#### WF-RTE-click-execute

Label: Card click execution

Part of: [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card)

- Endpoints: a person's click on a `prepared` card (`ExecuteFoundryAgentAction` with id and payload hash) leads to a terminal action status and, usually, a queued `action_result` continuation turn.
- Progression: `ClaimFoundryAgentAction` (ownership, `prepared`, payload hash, expiry, idle thread; set `executing`), then `RunAction` (new session as the person, unseal, `ExecuteForPerson`: re-validate, re-authorize, consume confirmation, execute once), then optional `approveOnClick`, then `FinishFoundryAgentAction` (status plus continuation in one transaction).
- Owner: the API handler and store; the person decides.
- Context, state and action effects: changes whatever the operation changes (versions, loads, reviews, dashboards, workflows, connectors); writes the action's status and result; queues the continuation turn.
- Who proposes, decides and can veto: the Founder model proposed the action; the person decides by clicking; code can veto at claim and at execute re-check. No model participates in this route.
- Answer oracle: none. The person's click is a judgment, not an expected answer.
- Operating mode: open requests.
- Improvement triggers: inapplicable — the route executes one action and does not revise itself.
- Trigger: the person's click in the site or Slack.
- Proposed change: the prepared operation, exactly as hashed at prepare.
- Admission: the person's per-action click plus code checks on identity, state and payload hash.
- Rejection ability: the person can dismiss or let the card expire; code refuses changed, expired, decided or busy-thread clicks and failed re-authorization.
- Rollback or recovery: per operation; an `unknown` end is never run again; a stale `executing` action is swept to `unknown`.
- Guidance that shaped the proposal: Founder's system prompt and the thread; the card display is drawn by Foundry, not the model.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the action with its status, and the continuation turn when one was queued.
- Later read-back: the continuation turn's opening message carries the status, error and untrusted result to the Founder model.
- Delegated visibility: the continuation model sees `actionResultText` and the compacted transcript; it never sees the confirmation token.
- Selection predicate: the action id and payload hash the card showed, for the caller's own action.
- Invalidation or expiry: the confirmation's expiry; a decided action cannot be claimed again.
- Activation or effect: uninspected — no trace shows a click or its effect.
- Evidence limits: handler, claim, `RunAction` and finish were read; per-operation `Execute` bodies and the host's `Confirmations` were not.

> it runs as the caller now, through a session that confirms as the
> --- `backend/api/agent.go`

Distinct identity: the supplied action-card route names the click as its endpoint but records it only in summary; this route carries the claim, re-check, finish and continuation checks, which differ from the prepare-time checks of the parent.

#### WF-RTE-action-refresh

Label: Expired card refresh

Part of: [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card)

- Endpoints: a person's refresh of their own action (`RefreshFoundryAgentAction`) yields the same action with a redrawn card and a new confirmation.
- Progression: read the caller's action, open a session as the caller with a `refreshSink`, then `PrepareAgain`, which runs `prepareForPerson` without a model; the sink redraws the card and stores the new sealed confirmation.
- Owner: the API handler; the person triggers it.
- Context, state and action effects: replaces the action's display, confirmation and expiry; changes no product state.
- Who proposes, decides and can veto: the original model proposal stands unchanged; the person requests the refresh; code re-validates as the caller now and refuses what they may no longer do.
- Answer oracle: none.
- Operating mode: open requests.
- Improvement triggers: inapplicable — a refresh renews a confirmation, not the proposal.
- Trigger: the person's refresh after expiry.
- Proposed change: a renewed card and confirmation for the same payload.
- Admission: code re-validation and card-target checks as the caller.
- Rejection ability: code refusal in the tool's words; the person can still dismiss.
- Rollback or recovery: inapplicable — nothing executes.
- Guidance that shaped the proposal: the stored payload; no model call.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: the refreshed action.
- Later read-back: a later click claims the refreshed action under [WF-RTE-click-execute](#wf-rte-click-execute).
- Delegated visibility: inapplicable — no model or sub-agent is involved.
- Selection predicate: the caller's own action id.
- Invalidation or expiry: the new confirmation's expiry.
- Activation or effect: uninspected — no trace.
- Evidence limits: the handler and `refreshSink` were read; the store's `RefreshFoundryAgentAction` was not.

> RefreshFoundryAgentAction prepares the caller's action again, as the caller
> --- `backend/api/agent.go`

#### WF-RTE-turn-retry

Label: Turn attempt retry

Part of: [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn)

- Endpoints: a failed Founder attempt is re-queued after backoff or ended as failed; a lost lease settles nothing.
- Progression: `process` runs `Runner.Run` under a renewed lease; on error, `fail` classifies an `agent.Failure` as permanent or retryable, re-queues with `RetryBackoff` while `Attempts < MaxAttempts`, gives the attempt back when the worker is stopping, and otherwise ends the turn with the person-facing message.
- Owner: `foundry-agent-worker` (code rule).
- Context, state and action effects: the turn's status, retry time and error; the next attempt resumes from the committed transcript.
- implementation conclusion status: wired
- operation conclusion status: uninspected
- Immediate return: a `Finished` event with status `failed` and the reason when the turn ends; otherwise nothing new to the person.
- Later read-back: the retried attempt reads the transcript committed so far; tool calls left unanswered run again with the ask's client token and the stored prepared action.
- Delegated visibility: inapplicable — retry is code-only.
- Selection predicate: turns whose attempt returned a non-permanent error and whose attempts remain.
- Invalidation or expiry: `MaxAttempts`; a permanent `Failure`.
- Activation or effect: uninspected — no trace.
- Evidence limits: worker and loop code read; the values of `MaxAttempts` and `RetryBackoff` come from configuration not traced.

> Founder stopped without finishing %d times; send your message again.
> --- `backend/workers/foundry-agent-worker/task.go`

### Claims

none declared in this member

### Evidenced absences

none declared in this member

### Behavioral-authority paths

#### WF-BAP-action-result-text

Label: Action result instruction

- Consumer: the Founder model on the `action_result` continuation turn.
- Channel: the turn's opening user message, built by `actionResultText` from the action's operation, id, status, error and untrusted result, followed by a status-specific instruction (SRC-1, `backend/agent/prompt.go`).
- Force: natural-language instruction. Code separately prevents re-running an action whose end was `unknown`; the instruction to read state first has no code enforcement.
- Horizon: that continuation turn, and later turns of the thread while the message survives compaction ([RT-BAP-thread-history](runtime.md#rt-bap-thread-history)).

> Go on from here: tell the person what happened and what comes next.
> --- `backend/agent/prompt.go`

## Annotations

#### On [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card)

- Workflow role: the proposal half of the traced workflow; its click half is [WF-RTE-click-execute](#wf-rte-click-execute) and its expiry recovery is [WF-RTE-action-refresh](#wf-rte-action-refresh).
- Turn ending: storing a card does not end the turn in code; the model is told to stop, and the turn ends when it stops calling tools or hits a limit.
- Verification points: sink operation set, prepare-time validation as the person, card-target checks, `TargetNamedByUser`, payload-hash dedupe and `maxPending`.

#### On [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask)

- Workflow role: Founder's only delegation to another model-driven agent in the traced workflow; an isolated frame returning a compact result.
- Delegation controls: at most three asks per turn; a forced client token from turn and tool-use ids makes a replayed ask reuse its question.

#### On [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn)

- Workflow role: runs twice in the traced workflow, once for the request and once as the `action_result` continuation; attempt failure is handled by [WF-RTE-turn-retry](#wf-rte-turn-retry).
