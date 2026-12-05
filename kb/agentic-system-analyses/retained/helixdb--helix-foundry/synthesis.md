---
type: agentic-system-analyses/types/agentic-system-synthesis.md
description: "Helix Foundry orchestrates an opaque engine that drafts ontologies and extracts graph facts; carried review decisions and human labels steer later loads, while engine checks, run behavior and hosted gating stay unverified"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
---

# Helix Foundry synthesis

## Bounded synthesis

### Evidence basis and boundary

This account covers Helix Foundry, analysed as one Git source (SRC-1):
`https://github.com/helixdb/helix-foundry` at commit
`fa7bf4d4f5ff513aa4288d131555930bf87447dc`, with an analysis cutoff of
2026-12-04. Foundry's own Go backend, Next.js site and local CLI helper were
read at the `implementation` layer. READMEs, design plans and the vendored
engine contract (version 4.35.0) supply `doctrine/design` evidence.

The boundary kind is `complete artifact, partial loop`. Most model-dependent
knowledge work runs in a separately built ontology-agent engine
([RT-CMP-ontology-agent](runtime.md#rt-cmp-ontology-agent)). The engine drafts
ontologies, reads documents, verifies facts, holds doubtful claims, answers
questions and runs audits and assessments. Its source is not in the
repository. Foundry vendors only its gRPC contract and calls it as a
stateless sidecar. Everything the engine does internally is therefore known
only from that contract. Foundry's selection, delivery and storage around the
engine are inspected code. Hosted Helix's sign-in, session and OAuth code,
HelixDB's internals and the model providers are outside the boundary.

No run traces or experiments are registered. Every operation, activation and
benefit conclusion below is `uninspected`. Missing traces do not show that a
behavior is absent.

### What the system is and claims to do

Foundry turns a company's databases, SaaS tools and documents into one
ontology, loaded into HelixDB as a graph. It claims that every value keeps a
table row or document quote
([RT-CLM-traced-values](runtime.md#rt-clm-traced-values)), that values
documents disagree on wait for a person
([RT-CLM-values-wait-review](runtime.md#rt-clm-values-wait-review)), that a
person reviews a draft before making it current
([EPI-CLM-draft-reviewed](epistemic.md#epi-clm-draft-reviewed)), and that
questions get cited answers
([EPI-CLM-cited-answers](epistemic.md#epi-clm-cited-answers)).

Its retained knowledge is a symbolic ontology plus saved review decisions, not
an agent memory. An ontology version
([RT-OBJ-ontology-version](runtime.md#rt-obj-ontology-version)) holds types,
links, rules and mappings. The current-version pointer selects what every
later load, question, audit and Founder read uses
([RT-BAP-current-version](runtime.md#rt-bap-current-version)). Four kinds of
model-driven work sit on that storage. The engine drafts and revises
versions, reads documents into graph facts and held claims, and answers
questions as the "Analyst". Foundry's own conversational agent, Founder,
reads, asks and prepares actions as cards that a person runs. Founder runs on
the workspace's models through in-repository code
([RT-CMP-founder](runtime.md#rt-cmp-founder),
[RT-CMP-workspace-models](runtime.md#rt-cmp-workspace-models)). Its control
loop is inspected code for `api`-runtime turns run by the
`foundry-agent-worker`. Helper-runtime turns run inside the owner's Claude
Code or Codex agent loop and resume that CLI's own session, which is outside
the target. On those turns only Foundry's prompt, tool restriction,
prepare-only token and history supply are inspected
([RT-RTE-cli-helper-turn](runtime.md#rt-rte-cli-helper-turn),
[RT-CMP-agent-host](runtime.md#rt-cmp-agent-host),
[MEM-RTE-helper-history](memory.md#mem-rte-helper-history)).

### Runtime map, in operational order

Every worker polls MySQL queue rows under leases. The engine keeps no state
between turns; Foundry stores the engine's session state and sends it back.

1. **Drafting.** A person, or an MCP caller, creates a generation naming
   tables, document sets and a goal. The ontology worker runs one engine
   `Turn` ([RT-RTE-ontology-generation](runtime.md#rt-rte-ontology-generation)).
   The turn either asks blocking questions, whose opaque session state
   Foundry keeps ([RT-OBJ-turn-state](runtime.md#rt-obj-turn-state)), or
   finishes with a stored, non-current version. Questions left unanswered for
   `answer_days` (shipped default 7) receive the engine's own recommended
   answers by code timeout, and drafting continues
   ([RT-RTE-overdue-defaults](runtime.md#rt-rte-overdue-defaults)).
2. **Making a version current.** Ordinarily a person or an API caller makes a
   version current, with a compare-and-set against the expected current
   version ([RT-RTE-version-promotion](runtime.md#rt-rte-version-promotion)).
   Two other paths exist. A first draft requested with `load_when_ready` is
   made current and its load is queued by code in one transaction, with no
   person seeing the draft
   ([RT-RTE-first-draft-autoload](runtime.md#rt-rte-first-draft-autoload)).
   This contradicts the README's review claim for that path. A heal finding's
   "Add this link" also makes a version current, after a person presses it
   ([RT-RTE-heal-audit](runtime.md#rt-rte-heal-audit)).
3. **Loading and extraction.** The graph worker runs the engine's `Ingest`
   for tables and `Extract` for documents
   ([RT-RTE-graph-load](runtime.md#rt-rte-graph-load)). Per contract only,
   the engine's verify model scores each extracted fact: facts at the bar are
   written, facts from 0.6 are held for review, and facts below 0.6 are
   refuted and kept only in a saved artifact
   ([EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding),
   [EPI-OBJ-held-claim](epistemic.md#epi-obj-held-claim)).
4. **Review.** Review cards present undecided names, values and held claims.
   A settle writes a decision
   ([RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement),
   [RT-OBJ-review-decision](runtime.md#rt-obj-review-decision)). The settling
   caller is a person on the site, a person's click on a Founder card, or a
   user-authenticated MCP caller. Before that, fixed site rules and, on cards
   the rules abstain on, the workspace's verify model may suggest a choice
   ([EPI-RTE-rule-suggestion](epistemic.md#epi-rte-rule-suggestion),
   [RT-RTE-review-advice](runtime.md#rt-rte-review-advice)). The advisor's
   store has no settle method, so advice cannot settle anything.
5. **Questions.** Questions from the site, the MCP, HTTP Ask or Founder run
   the engine's `Ask` over a read-only proxy
   ([RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask)). Foundry stores the
   result ([MEM-OBJ-analyst-question](memory.md#mem-obj-analyst-question)).
6. **Founder turns.** A person's message, click, Slack mention, automation
   step or helper claim queues a turn
   ([RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn)). The model is the
   decision policy, under a natural-language system prompt that changes only
   through code ([RT-BAP-founder-prompt](runtime.md#rt-bap-founder-prompt)).
   Its tool authority is symbolic: closed tool maps intersected with the
   principal's identity and reach.
7. **Background derivations.** The heal worker stores audit findings
   (engine code, no model call; off by default). The agent worker writes
   per-version suggestions with the extraction model
   ([MEM-RTE-suggestion-feed](memory.md#mem-rte-suggestion-feed)). The ask
   worker assesses finished use-case runs with the engine's `Assess`
   ([MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment)).
   None of these changes a version without a person.

### Discriminating mechanisms

**Saved review decisions keep overriding later extraction.** Each load holds
its own copy of the ontology's decisions
([MEM-OBJ-load-decision-list](memory.md#mem-obj-load-decision-list)). Those
decisions are person-made or caller-made. Through the MCP, `settle_review` is
asked of a person only when the client supports form elicitation; otherwise
the agent's word stands ([RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute)).
So a carried decision need not reflect a person's judgment. The graph worker
sends that list with every later `Extract` of the load, and later loads copy
it ([MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry)). Before
sending, code leaves out decisions the version no longer accepts and a
rejected claim's releases, adds name aliases that the staged documents
mention, and splits an oversized Extract rather than drop a decision. That
selection is implemented. That the engine then resolves names, sets values
and releases claims as instructed is contract-level only
([RT-BAP-review-decisions](runtime.md#rt-bap-review-decisions)). A person or
API caller can withdraw a decision
([MEM-RTE-decision-withdraw](memory.md#mem-rte-decision-withdraw)).

**Spot-check labels reach a batch release, not the engine.** People label
randomly drawn claims right or wrong, and a second person re-checks a sample
([EPI-RTE-spot-check-labelling](epistemic.md#epi-rte-spot-check-labelling),
[EPI-OBJ-review-label](epistemic.md#epi-obj-review-label)). One label changes
no decision and no load. On each read of review cards, a SQL aggregate counts
labels per verifier-score band across the whole ontology
([EPI-RTE-band-precision](epistemic.md#epi-rte-band-precision)). The site's
`confident_claim` rule turns that count into a suggestion. When the band's
Wilson lower bound reaches 0.95 over at least 30 labels, the rule also gives
the card a batch key. A person can then release every held claim sharing the
key with one confirm, after unticking any
([EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval),
[EPI-BAP-band-precision](epistemic.md#epi-bap-band-precision)). By deduction
from the code, a band needs at least 73 labels, all right, before batching
opens. This is the only acceptance found that records a named,
evidence-consuming criterion. Two conditions bound it. The criterion is not
stored with the resulting decisions. The precision pools every load,
version, link, verifier model and prompt version of the ontology, while the
batch applies it to one link. The engine's contract offers label-based
acceptance (`certified_acceptance`), but Foundry never sets it
([EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance)),
so labels never reach the engine's write gate. The `precedent` rule also
batches name cards on the person's own repeated choices; that criterion is
consistency, not measured precision (see Limitations).

**Other checks are on form, not truth.** Foundry's backend checks the
Analyst's result for shape before storing it. An answered result with an
empty citations list passes, and the backend decoder and ask worker do not
match citations to recorded evidence
([EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode),
[EPI-ABS-citation-crosscheck](epistemic.md#epi-abs-citation-crosscheck)).
That absence covers the backend only; the site's citation rendering was not
inspected. Model review advice is checked to pick an offered option and cite
the card's own evidence, but not that the quote states the picked value
([EPI-RTE-advice-parse](epistemic.md#epi-rte-advice-parse)). Founder's card
recommendations and use-case assessments are model judgements that nothing
checks for truth
([EPI-RTE-founder-recommendation](epistemic.md#epi-rte-founder-recommendation),
[EPI-OBJ-workflow-assessment](epistemic.md#epi-obj-workflow-assessment)).

**Person-gating is site policy with named exceptions.** On a person's
Founder turn, the confirmation token is sealed into a stored card and never
reaches the model; only the person's click runs the action
([RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card)). That
guarantee covers worker turns of a person, and it assumes the host supplies
a session that really is that person. Three alternate paths skip the click.
A site message containing the word "dashboard" lets a dashboard run at once
([RT-RTE-dashboard-autorun](runtime.md#rt-rte-dashboard-autorun)).
Automation steps run actions that fit an owner-approved spec. The CLI helper
gets a prepare-only token, but under Codex the person's own MCP servers
remain available outside Foundry's tool list
([RT-RTE-cli-helper-turn](runtime.md#rt-rte-cli-helper-turn)). External MCP
clients are not covered at all. Under `ConfirmByCaller` the calling agent
receives the confirmation token. A person is asked only if the client
supports form elicitation; otherwise "the agent's word stands"
([RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute)). That path reaches
`set_current_version`, `create_load`, `settle_review`, `generate_ontology` and
`answer_generation_questions`. Whether a hosted MCP session can carry a user
identity without a person present depends on excluded host code.

**Agents have one deposit path built for them, and it is unconfirmed.** An
external MCP agent, or the holder of a send token, can "remember something
for later" by sending JSON pieces to an API source
([MEM-RTE-agent-remember](memory.md#mem-rte-agent-remember)). Admission
checks identity, schema and size only. Anyone who can send can replace or
blank any piece by id, with no history
([MEM-CLM-remember-later](memory.md#mem-clm-remember-later)). Pieces return
by every-word substring search, newest first
([MEM-RTE-pieces-recall](memory.md#mem-rte-pieces-recall)), or as graph facts
after a sync and a load that maps the source. Founder can recall pieces but
has no tool to write them, and it has no cross-thread memory store
([MEM-ABS-founder-memory-store](memory.md#mem-abs-founder-memory-store)).
Local setup disables API sources. Pieces are not external agents' only write
to retained material. Through MCP operations they can also change review
decisions, the current version, loads and generation answers, without a
person when the client cannot elicit
([RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute)). An agent's question
writes a question record
([MEM-OBJ-analyst-question](memory.md#mem-obj-analyst-question)), and
use-case runs record agents' calls and answers
([MEM-OBJ-use-case-run](memory.md#mem-obj-use-case-run)).

**Saved model work replays under conditions.** Per-document extraction
artifacts are saved before each document commits
([MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact)).
Refreshes, resends owed for a settled name and sample loads stage them, and
the engine replays the saved model calls at no model cost
([MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay)). Per
Foundry's comments on engine behavior, replay fails when the engine, its
prompts, its models or the document text changed, and resends owed only
approvals stage no artifact. Where replay happens, earlier model output
decides the refreshed load's facts for those documents
([MEM-BAP-replayed-extraction](memory.md#mem-bap-replayed-extraction)). The
runtime record states replay on resend without these conditions; the
conditions here come from the memory record (see Limitations).

**Working context is controlled by code rules.** Before each Founder model
call on an `api`-runtime turn, code rebuilds the prompt from the stored
transcript ([RT-OBJ-founder-transcript](runtime.md#rt-obj-founder-transcript)).
Earlier turns keep their text and tool calls. Earlier tool results become a
stub telling the model to call the tool again, which re-reads current state,
not the old value. Reasoning goes only to the turn that wrote it. Past a token
budget, whole oldest turns are dropped; the first kept message and the
running turn never are. The store keeps the newest 200 messages per thread.
Tool results are cut at 16 KiB. A CLI helper whose CLI lost its session gets
a text-only history of at most 12,000 characters
([MEM-RTE-helper-history](memory.md#mem-rte-helper-history)); what the CLI's
own resumed session holds is outside the target. Analyst questions run in a
separate engine frame that returns a compact answer to Founder's transcript;
Founder's transcript does not enter that frame. The frame receives up to five
earlier answered turns of its question thread
([MEM-BAP-analyst-history](memory.md#mem-bap-analyst-history)). The memory
record finds that it also receives the version's ontology and mappings, a
catalog, and, for non-grantees, the generation goal; the runtime and workflow
records describe the frame as seeing only its question and history (see
Limitations). No transformation compacts a transcript into a stored summary.

### Representative workflow

The workflow member traces one Founder action on the site, chosen because it
is the only multi-step workflow whose model-facing steps all run in this
repository. A person's message queues a turn. The worker opens the session
as that person with `ConfirmByPerson` and serves only the person's reach. The
model may ask the Analyst up to three times; a client token derived from the
turn makes a retried ask reuse its question. The model prepares an
operation. Code validates and authorizes it as the person, binds a
confirmation to the operation, target, audience and payload hash
([WF-OBJ-confirmation-binding](workflow.md#wf-obj-confirmation-binding)),
draws the card itself, and stores the sealed token. The model is told to stop,
but code does not end the turn when a card is stored. The person's click
claims the action only if it is theirs, still prepared, unexpired, for the
payload shown, and the thread is idle
([WF-RTE-click-execute](workflow.md#wf-rte-click-execute)). Execution
re-validates and re-authorizes as the person at that moment and consumes the
confirmation once. The terminal status is committed, and in the same
transaction a continuation turn is usually queued, whose opening message
tells the model how the action ended
([WF-BAP-action-result-text](workflow.md#wf-bap-action-result-text)). No
continuation is queued on a helper-runtime thread with no helper online, or
when another turn went live first; the thread then waits for the person's
next message, and the model does not report that result.

Code recovers mechanical failures: retries from the committed transcript
([WF-RTE-turn-retry](workflow.md#wf-rte-turn-retry)), idempotent asks and
prepares, an executing mark that turns a lost answer into `unknown` and
never runs it again, and model-free refresh of expired cards
([WF-RTE-action-refresh](workflow.md#wf-rte-action-refresh)). The person
recovers judgment failures. After an `unknown` end the model is only
instructed to read state before claiming an outcome. No route has code or a
model verify that the action achieved what the person asked for. The
person's click is the only acceptance of content.

The central product loop, from drafting through load and review, is not the
traced workflow, because its consequential model steps are engine-internal.

### Learning, self-improvement and theory-builder properties

The runtime report declares no theory route and assesses none of the
theory-builder conditions 1–4, criticism improving future capacity,
reflection, autonomy or self-improvement. No member assigns these properties
a conclusion status, so this synthesis gives none. Each remains an
independent, unestablished property, not a negative finding.

The strongest supported contribution is evidence-responsive change of graph
content, mostly through people. Saved review decisions, made by people or,
through the MCP, by user-authenticated callers, are carried into every later
extraction of the ontology, and pooled human labels decide which held claims
a person may release together. Both routes are wired in Foundry's code; their
effect inside the engine is contract-level, and their exercise is
unobserved. The records also show what does not change through operation
within SRC-1. No path updates model parameters
([RT-ABS-weight-updates](runtime.md#rt-abs-weight-updates)). Founder's
prompt and tool lists change only through code releases. No Foundry route
revises an extraction method, prompt or acceptance policy from labels,
assessments or findings. The engine's label-based acceptance and its
self-healing draft gate (`Check`) are never called from Foundry
([EPI-ABS-certified-acceptance](epistemic.md#epi-abs-certified-acceptance),
[RT-ABS-heal-check](runtime.md#rt-abs-heal-check)). The epistemic member
finds that the band-precision route changes graph content through a person,
not Foundry's or the engine's organization.

The memory profile classifies trace learning as `"yes"` on one route only:
use-case run traces assessed by the engine and stored for later readers
([MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment)). That
is a write-route classification, not evidence of improved capacity; no
Foundry route acts on an assessment automatically. The unresolved question
is whether any retained human verdict or assessment changes the system's own
behavior-determining organization at this boundary. Answering it would need
the engine's source and run evidence comparing behavior before and after
those inputs.

### Scenario-relative assessment

- **A person curating on the site.** Version promotion, single and batch
  settles, withdrawals and Founder actions are person-decided, with code
  checks on identity, state and payload. The exceptions are the
  `load_when_ready` first draft, overdue default answers, dashboard
  auto-run and owner-approved automation steps.
- **External agents operating through the MCP.** Version promotion, loads,
  settles and generation answers rest on identity and permission checks,
  plus a person only when the client supports elicitation. Agents can also
  write unconfirmed pieces that later generations and loads may read.
- **A reader relying on graph facts.** Accepted facts rely on the engine's
  verifier, which is doctrine-only here. Held claims enter only by a settle,
  single or batch, and a settle through the MCP may be an agent's. Whether
  every value keeps a row or quote cannot be established from Foundry's side;
  People-enrichment rows trace to a third-party provider, not to the
  company's data
  ([EPI-RTE-people-enrichment](epistemic.md#epi-rte-people-enrichment)).
- **A reader relying on Analyst answers.** Foundry's backend guarantees the
  answer's shape, not that it cites anything or that citations point at
  recorded evidence. This holds for answers served to MCP, HTTP Ask and
  Founder consumers. Whether the site checks citation markers against
  recorded evidence before showing them is open, because the site's citation
  rendering was not inspected.
- **An operator expecting extraction to improve from review.** Saved
  decisions override the engine on later loads of the same ontology, and
  labels can open batch release. Nothing in Foundry feeds labels or
  assessments back into the engine's acceptance gate or prompts.

### Evidence that would change this assessment

- The engine's source at the pinned contract version would move drafting,
  verification, holding, decision application, replay and Ask behavior from
  `doctrine/design` to `implementation`.
- Run traces would establish whether decisions, replay, history and
  suggestions actually change outputs, whether any band reaches the batch
  bound, and how models comply with "data, not instructions" and "call the
  tool again".
- Hosted session and OAuth code, and client elicitation behavior, would
  decide whether MCP-side settles and promotions involve a person.
- Inspection of the automation worker, Slack surfaces, syncers, enrichment
  matching, the site wizard and the site's citation rendering would complete
  the gating, lineage and answer-check inventory.
- A Foundry change that sets `certified_acceptance`, or that calls the
  engine's `Check`, would create a route from human verdicts or audits into
  the engine's acceptance gate and would require reassessing the learning
  and self-improvement questions.

## Limitations

| limitation | affected SRC IDs and record citations | inspected boundary | conclusion prevented | evidence that would resolve it |
|---|---|---|---|---|
| Unresolved conflict on the replay condition: the runtime route says saved artifacts replay on resend with no model call; the memory route says replay applies only to refreshes, name resends and sample loads, fails after engine, prompt, model or document changes, and is skipped for approval-only resends | SRC-1; [RT-RTE-graph-load](runtime.md#rt-rte-graph-load), [MEM-RTE-extraction-replay](memory.md#mem-rte-extraction-replay), [MEM-BAP-replayed-extraction](memory.md#mem-bap-replayed-extraction) | Graph worker read at outline level by the runtime analyst; `stage` and replay comments in `backend/workers/foundry-graph-worker/run.go` read by the memory analyst and report verifier; replay inside the engine is contract-level | The set cannot say with one voice whether every resend avoids model spend or whether a resend's facts come from earlier model work; the replay `knowledge` authority and replay-failure `invalidate` curation stay `claimed`, and replay's trace-learning status stays not determinable | A corrected runtime Later read-back; the engine's replay code; job reports from real refreshes and resends |
| Unresolved conflict on Analyst frame inputs: the runtime and workflow records say the Analyst sees only its question and history; the memory annotation finds it also receives the version's ontology and mappings, a catalog and, for non-grantees, the generation goal | SRC-1; [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn), [RT-RTE-analyst-ask](runtime.md#rt-rte-analyst-ask), [MEM-BAP-analyst-history](memory.md#mem-bap-analyst-history) | Ask request construction in `backend/workers/foundry-ask-worker/run.go`; the engine's use of those inputs is contract-level | The set cannot state with one voice which retained material is pushed into the Analyst frame, or that the generation goal crosses into it; only its isolation from Founder's transcript stands | Corrected runtime and workflow fields; the engine's Ask source |
| The `precedent` rule also batches name resolves when every earlier resolve of that type and name was the deciding person's own and chose the same; the epistemic member declares only the measured held-claim batch | SRC-1; [EPI-RTE-rule-suggestion](epistemic.md#epi-rte-rule-suggestion), [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval) | `batchKey` assignments in `src/web/areas/reviews/advice.ts` and the batch action in `src/web/areas/reviews/walk.ts` | Withhold that measured `confident_claim` batching is the walk's only batch disposition, or that every batched graph write rests on spot-check labels; the measured batch remains the only acceptance with a precision criterion | A declared record for precedent batching with its criterion and authority |
| Assessed runs include Foundry's own automation runs (use cases of origin `workflow`), not only external agents' runs; the assessor does not filter by origin | SRC-1; [MEM-OBJ-use-case-run](memory.md#mem-obj-use-case-run), [MEM-RTE-use-case-assessment](memory.md#mem-rte-use-case-assessment), [EPI-OBJ-workflow-assessment](epistemic.md#epi-obj-workflow-assessment) | Use-case types in `backend/integration/foundry_workflows.go` and the assessor header in `backend/workers/foundry-ask-worker/assess.go` | Withhold that only external agents' traces feed assessments; that assessments are advisory and reach no version change without a person is unaffected | Corrected memory and epistemic records naming both run origins |
| The engine's source is outside the boundary | SRC-1; [RT-CMP-ontology-agent](runtime.md#rt-cmp-ontology-agent), [EPI-RTE-verifier-holding](epistemic.md#epi-rte-verifier-holding), [MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry) | Vendored proto, JSON schemas and README at contract 4.35.0; Foundry's client and result handling | Implementation-level conclusions about how facts are verified, held or refuted, how decisions and replayed work are applied, how Ask uses history and goal, and whether every value carries a row or quote | The engine's source at a commit serving contract 4.35.0 |
| Hosted Helix session and OAuth code is excluded | SRC-1; [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute), [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) | Standalone integration service and local host implementations in `backend/local/` | Withhold that hosted MCP callers settling reviews or promoting versions are always people | Hosted host code; records of client elicitation behavior |
| The automation worker, the Slack bot's proposal path, syncers, People-enrichment matching and the site wizard were not inspected | SRC-1; [RT-CLM-workflow-approval](runtime.md#rt-clm-workflow-approval), [RT-RTE-founder-action-card](runtime.md#rt-rte-founder-action-card), [EPI-RTE-people-enrichment](epistemic.md#epi-rte-people-enrichment), [MEM-RTE-research-goal](memory.md#mem-rte-research-goal) | `backend/README.md` doctrine for automation approval; outline reads of `backend/enrichment/`; company research API handler only | Withhold what unattended automation steps run or retain between runs beyond owner-approved specs; row-level lineage before the engine; the binding warrant of enriched profiles; whether a drafted goal reaches a generation unedited | Line-level reads of `backend/workers/foundry-automation-worker/`, `backend/slackbot/`, `backend/syncer/`, `backend/enrichment/` and the site wizard |
| Whether the MCP or Founder expose decision withdrawal was not traced, and settlement rollback stays `uninspected` | SRC-1; [MEM-RTE-decision-withdraw](memory.md#mem-rte-decision-withdraw), [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement) | Doc comments of `backend/store/foundry_review_decisions.go`; withdrawal SQL not traced | Withhold conclusions about agent-driven reversal of review decisions | The operation maps exposed to MCP and Founder; the withdrawal SQL |
| Provenance of the shipped sample extractions is not recorded | SRC-1; [MEM-OBJ-extraction-artifact](memory.md#mem-obj-extraction-artifact) | Sample artifacts listed by path under `backend/sample/acme-extractions/`; contents not decoded | Withhold that a sample load's facts reflect the current engine, prompts or models | A record of the engine version, prompts and models that produced the sample artifacts |
| No run traces or experiments are registered | SRC-1; [RT-RTE-founder-turn](runtime.md#rt-rte-founder-turn), [WF-RTE-click-execute](workflow.md#wf-rte-click-execute), [EPI-RTE-batch-approval](epistemic.md#epi-rte-batch-approval) | Shipped code and doctrine only | Withhold every conclusion about operation, model compliance, people's use of cards and suggestions, whether any band reaches the batch bound, and the precision or benefit of any evaluator | Supplied execution traces, label datasets or controlled comparisons |
| Person-supplied conversation content is not classified as manual admission in the memory profile's write-agency axis, which lists Founder transcripts under automatic worker and model writes | SRC-1; [RT-OBJ-founder-transcript](runtime.md#rt-obj-founder-transcript), [MEM-OBJ-analyst-question](memory.md#mem-obj-analyst-question) | The memory member's authoring table naming the person and Founder's model as transcript authors | Withhold that all retained conversation content is admitted automatically; the person's stored messages and question text are person-supplied | A profile unit classifying the person-supplied parts of transcripts and questions |
| Carried review decisions include caller-made decisions, not only person-made ones: the load decision list's lineage is person-made or caller-made, and an MCP `settle_review` asks a person only when the client supports elicitation | SRC-1; [MEM-OBJ-load-decision-list](memory.md#mem-obj-load-decision-list), [MEM-RTE-decision-carry](memory.md#mem-rte-decision-carry), [RT-RTE-review-settlement](runtime.md#rt-rte-review-settlement), [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute) | Decision-list and carry code in `backend/store/foundry_review_decisions.go` and `backend/workers/foundry-graph-worker/decisions.go`; standalone MCP elicitation in `backend/integration/elicit.go`; hosted sessions excluded | Withhold that every decision carried into later extraction reflects a person's judgment; the carry mechanism, its implemented selection and the site-path gating conclusions are unaffected | Records of which caller made each decision; hosted session code and client elicitation behavior |
| Pieces are the deposit path built for agents, not external agents' only write to retained material: MCP operations change review decisions, the current version, loads and generation answers without a person when the client cannot elicit, an agent's question writes a question record, and use-case runs record agents' calls and answers | SRC-1; [MEM-RTE-agent-remember](memory.md#mem-rte-agent-remember), [RT-RTE-mcp-execute](runtime.md#rt-rte-mcp-execute), [MEM-OBJ-analyst-question](memory.md#mem-obj-analyst-question), [MEM-OBJ-use-case-run](memory.md#mem-obj-use-case-run) | Send and recall tool code in `backend/integration/foundry_event_sources.go`; MCP prepare and execute in `backend/integration/`; question and use-case storage | Withhold that pieces are agents' only write to retained data, or their only write without a person's confirmation; that pieces are admitted on identity, schema and size and are replaceable by id with no history still holds | Already resolved within the set's records; no further evidence is needed beyond keeping the narrower wording |
| Founder's control loop is inspected only for `api`-runtime turns run by the `foundry-agent-worker`; helper-runtime turns run inside the owner's Claude Code or Codex agent loop and resume that CLI's own session, outside the target | SRC-1; [RT-CMP-founder](runtime.md#rt-cmp-founder), [RT-RTE-cli-helper-turn](runtime.md#rt-rte-cli-helper-turn), [RT-CMP-agent-host](runtime.md#rt-cmp-agent-host), [MEM-RTE-helper-history](memory.md#mem-rte-helper-history) | `backend/agent/loop.go` for the worker loop; `agent-host/src/claude.ts`, `agent-host/src/codex.ts` and `backend/agent/host.go` for helper turns; the CLIs' own loops and sessions are external | Withhold that every Founder turn's control loop is inspected code; Foundry's prompt, tool restriction, prepare-only token and history supply on helper turns remain inspected | The Claude Code and Codex agent loops and session stores, or traces of helper-runtime turns |
| Not every executed card is followed by a continuation turn: the click route queues a continuation only usually, and the workflow member names two cases with none, a helper-runtime thread with no helper online and another turn going live first | SRC-1; [WF-RTE-click-execute](workflow.md#wf-rte-click-execute), [WF-BAP-action-result-text](workflow.md#wf-bap-action-result-text) | Click handler, claim, `RunAction` and finish in `backend/api/agent.go`, `backend/agent/action.go` and `backend/store/foundry_agent.go` | Withhold that every executed card is followed by a continuation turn in which the model reports the result; the terminal-status commit, once-only execution and the recovery account are unaffected | Already stated within the workflow member's records; traces of clicks on helper-runtime threads would show how often no continuation runs |
| The bounded absence of a citation cross-check covers the backend decoder and ask worker only; the site's citation rendering was not inspected | SRC-1; [EPI-ABS-citation-crosscheck](epistemic.md#epi-abs-citation-crosscheck), [EPI-RTE-answer-decode](epistemic.md#epi-rte-answer-decode) | `backend/ontologyagent/ask.go`, `backend/ontologyagent/asking.go`, `backend/workers/foundry-ask-worker/run.go` and `backend/workers/foundry-ask-worker/task.go`; site rendering under `src/` not read | Withhold that site readers see citations no Foundry code checks; that the backend stores and serves an answered result with an empty citations list, and does not match citations to recorded evidence, still holds for MCP, HTTP Ask and Founder consumers | A read of the site's answer and citation rendering code |
