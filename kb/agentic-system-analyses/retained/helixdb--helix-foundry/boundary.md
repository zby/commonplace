---
type: agentic-system-analyses/types/agentic-system-boundary.md
description: "Helix Foundry, an agent-drafted ontology and knowledge-graph builder with its own assistant agent, at commit fa7bf4d4f5ff513aa4288d131555930bf87447dc, analysed from its open repository without the source of its separately built ontology-agent engine"
run-id: AAS-2026-12-05-helix-foundry-91ed8e9c4ea7-01
result-disposition: complete
target-class: "memory/knowledge/context-engineering system"
boundary-kind: "complete artifact, partial loop"
reviewed-boundary: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
analysis-cutoff: "2026-12-04"
evidence-tier: code-grounded
source:
  kind: git
  identity: https://github.com/helixdb/helix-foundry
  revision: "fa7bf4d4f5ff513aa4288d131555930bf87447dc"
  path: /home/zby/llm/commonplace/related-systems/.revisions/helixdb--helix-foundry/fa7bf4d4f5ff513aa4288d131555930bf87447dc
  sha256: null
---

# Helix Foundry boundary

## Boundary and evidence

**Intended use.** Helix Foundry turns a company's databases, SaaS tools and
documents into one ontology loaded into HelixDB as a graph. An agent drafts
the ontology from the data and a stated goal; people review, version and load
it. The resulting graph is explored in a web UI and queried by an "Analyst"
(cited question answering), by Foundry's own conversational agent ("Founder",
called the Assistant in Go names) and by external agents through the Helix
MCP (SRC-1, `README.md`).

> Connect your databases, tools and documents, let an agent draft an ontology over them, and load it into [HelixDB](https://docs.helix-db.com) as one connected graph.
> --- `README.md`

**Target class.** `memory/knowledge/context-engineering system`. The system
produces, maintains, admits and serves retained knowledge (ontology versions,
loads, document extractions, held claims awaiting review, review decisions,
self-healing findings) that agents later consume through Ask, Read and MCP
tools. Model calls drive drafting, document reading, verification, question
answering, audits and the Founder agent's turns.

**Boundary kind.** `complete artifact, partial loop`. The repository is the
complete shipped Foundry artifact: the Next.js site (`src/`), the Go backend
with its API, workers, MySQL store and migrations (`backend/`), the local
install (`local/`, `compose.yaml`) and a local helper that runs the Founder
agent on a user's Claude Code or Codex CLI (`agent-host/`). The loop is
partial because the ontology agent engine, which performs most of the
model-dependent knowledge work, is a separately built image whose source is
not in this repository. Foundry vendors only its gRPC and JSON Schema
contract and calls it as a sidecar.

> The `ontology-agent` image Foundry runs beside its workers must be built from a commit that serves this contract.
> --- `backend/pb/proto/ontology_agent/v1/README.md`

> Copy the engine's `crates/extraction/tests/data/word_corpus.json` from that commit to `pkg/namewords/testdata/` and set `pkg/namewords/testdata/CONTRACT` to the new version
> --- `backend/pb/proto/ontology_agent/v1/README.md`

The local install pins that engine as a release image beside the images built
from this repository (SRC-1, `local/compose.yaml`), and describes its role:

> Drafts ontologies, reads documents and answers questions, on the AI provider you choose.
> --- `local/README.md`

**Functional inclusions.**

- Orchestration around the engine: the gRPC client and request/result
  handling (`backend/ontologyagent/client.go`, `backend/ontologyagent/`), the
  vendored contract (`backend/pb/proto/ontology_agent/v1/agent.proto` and its
  `schema/` files), and the workers that issue engine calls and persist their
  results: ontology generation and revision
  (`backend/workers/foundry-ontology-worker/task.go`), graph loads, resends,
  review cards and review advice (`backend/workers/foundry-graph-worker/task.go`),
  questions and workflow assessments
  (`backend/workers/foundry-ask-worker/task.go`), self-healing audits
  (`backend/workers/foundry-heal-worker/task.go`), documents and enrichment
  (`backend/workers/foundry-document-worker/task.go`,
  `backend/workers/foundry-enrichment-worker/task.go`).
- Model calls issued in this repository, not by the engine: the Founder
  agent loop, prompt, tools and transcript (`backend/agent/loop.go`,
  `backend/agent/prompt.go`, `backend/agent/tools.go`,
  `backend/agent/transcript.go`) with provider wires in `backend/agent/llm/`
  (`backend/agent/llm/llm.go`); review advice on abstained review cards
  (`backend/reviewadvice/prompt.go`); company research
  (`backend/companyresearch/prompt.go`); workflow suggestions
  (`backend/automation/suggest/prompt.go`); and the CLI-backed agent host
  (`agent-host/src/claude.ts`, `agent-host/src/codex.ts`).
- Retained state and its admission and review: the MySQL store and embedded
  migrations under `backend/store/`, review cards (`backend/reviewcards/`),
  review settlement (`backend/api/review_decisions.go`), agent questions to
  people (`backend/agentquestion/agentquestion.go`).
- Consumption paths: the MCP tools and HTTP Ask (`backend/integration/`,
  `backend/local/integration.go`), the read proxy (`backend/graphproxy/`),
  and the site's ontology, explore and ask areas under `src/web/`.
- Ingestion: connectors, syncers, file sources and document reading
  (`backend/connector/`, `backend/syncer/`, `backend/filesource/`,
  `backend/document/read/read.go`).

**Exclusions and access gaps.**

- *Ontology-agent engine source (access gap).* The engine that runs `Turn`
  (drafting), `Ingest`/`Extract` (document reading, verification, claim
  holding), `Ask`, `Read`, `Audit`, `Check`, `Revise`, `Title`, `Probe` and
  `Assess` is not in the repository. Its prompts, extraction and verification
  logic, Ask tool loop, graph-write semantics and model selection inside a
  call cannot be inspected. This prevents implementation-level conclusions
  about how drafts, extractions, held claims and answers are produced; the
  vendored proto, schemas and changelog support only `doctrine/design`
  conclusions about that behavior, and Foundry's own handling of the engine's
  results supports `implementation` conclusions on the Foundry side.
- *Hosted Helix (deliberate exclusion, unavailable).* Hosted Helix imports the
  backend as a library and supplies sign-in, roles, workspaces, plans and the
  WFE routes (`AGENTS.md`). Those host implementations are not in this
  repository, so hosted-only operation (plans, billing, hosted access
  enforcement beyond the module's interfaces) cannot be characterized. The
  local implementations of those interfaces (`backend/local/`) are included.
- *HelixDB (external dependency).* The graph database is a separate project
  pinned as an image. Its storage and query execution are not analysed; this
  prevents conclusions about graph-internal indexing or query semantics beyond
  what Foundry and the vendored contract state.
- *Model providers and the user's Claude Code or Codex CLIs (external
  dependencies).* Their behavior is outside the target.
- *Site presentation, mock and tests (deliberate partial exclusion).* UI
  styling, the mock WFE (`mock/`), docs capture (`tests/docs/`) and build
  tooling are excluded from mechanism analysis; they may be read as evidence
  of declared contracts (for example `mock/fixtures/` shapes) but are not the
  system's operation. Excluding them prevents no conclusion about the
  knowledge loop.
- No execution evidence: no run traces or experiments are registered, so no
  `observed run` or `causal experiment` conclusions are available.

**Coverage of top-level tracked entries.**

| Path | Status | Role | Material paths / conclusion an exclusion prevents |
|---|---|---|---|
| `backend/` | included | Go module: API, workers, store, Founder agent, MCP integration, engine client and contract | `backend/agent/`, `backend/ontologyagent/`, `backend/workers/`, `backend/store/`, `backend/integration/`, `backend/reviewadvice/`, `backend/reviewcards/`, `backend/automation/`, `backend/enrichment/`, `backend/document/`, `backend/connector/`, `backend/local/`, `backend/ai/`, `backend/pb/proto/ontology_agent/v1/`; `backend/slack/` and `backend/slackbot/` included as further Founder/notification surfaces, not yet inspected |
| `agent-host/` | included | Local helper running Founder turns on Claude Code or Codex | `agent-host/src/run.ts`, `agent-host/src/claude.ts`, `agent-host/src/codex.ts` |
| `contract/` | included (design) | Vendored REST and engine schemas used by the site | `contract/ontology_agent/`, `contract/foundry-integration.openapi.json` |
| `src/` | included for consumption and review UI; styling excluded | Next.js site and SPA, BFF allowlist, MCP Apps views | `src/web/`, `src/server/papi-allowlist.ts`, `src/mcp-apps/`; styling exclusion prevents no knowledge-loop conclusion |
| `local/`, `compose.yaml`, `Dockerfile` | included | Local install and image pins, including the engine image | `local/compose.yaml`, `local/README.md`, `local/acme/acme.sql` (sample data) |
| `examples/` | included | External consumer of HTTP Ask | `examples/ask_tool.py` |
| `AGENTS.md`, `CLAUDE.md`, `README.md`, `plans/` | included (doctrine/design) | Contributor and agent guide, overview, design plans | `AGENTS.md` (large; read by section), `plans/SOURCE_ACLS.md`, `plans/SIGN_IN_CONNECTORS.md` |
| `mock/`, `tests/`, `test-support/` | excluded from mechanism; usable as contract evidence | Mock WFE, unit, e2e, stack and docs tests | Not system operation; `tests/stack/` describes an end-to-end run but supplies no recorded trace |
| `scripts/` | excluded | Dev, contract sync and media tooling | Build-time only; prevents no knowledge-loop conclusion |
| `public/`, `.github/`, config files (`package.json`, `pnpm-lock.yaml`, `next.config.ts`, `tsconfig.json`, `eslint.config.mjs`, `postcss.config.mjs`, `vitest.config.ts`, `playwright*.config.ts`, `.env.example`, `.node-version`, `.prettierignore`, `.gitignore`, `.dockerignore`), `LICENSE`, `NOTICE` | excluded | Assets, CI and build configuration, licensing | Prevents no knowledge-loop conclusion |
| Ontology-agent engine (not in repository) | unavailable | Drafting, extraction, verification, Ask, Audit and other engine RPCs | Prevents implementation-level conclusions about engine-internal model use; see access gap above |

Founder runs on the workspace's provider through the in-repository wires,
not through the engine (`backend/README.md`), so its loop is inspectable:

> Package agent is Founder (the Assistant in Go's names): Foundry's own
> --- `backend/agent/loop.go`

> Each turn runs a model
> --- `backend/agent/loop.go`

**Frozen revision and cutoff.** Commit
`fa7bf4d4f5ff513aa4288d131555930bf87447dc` of `https://github.com/helixdb/helix-foundry`,
committed 2026-12-04; the analysis cutoff is that date. The vendored engine
contract is version 4.35.0 (`backend/pb/proto/ontology_agent/v1/schema/VERSION`).

**Overall evidence tier.** `code-grounded` for Foundry's own code, including
Founder, review advice and the orchestration of engine calls; engine-internal
behavior is limited to `doctrine/design` evidence from the vendored contract.

## Source register

| Source ID | Kind | Identity/location | Revision or capture | Evidence layer | Inspected scope | Citation anchors | Access gaps and conclusion prevented |
|---|---|---|---|---|---|---|---|
| SRC-1 | git | `https://github.com/helixdb/helix-foundry` | fa7bf4d4f5ff513aa4288d131555930bf87447dc | `implementation` (Go backend, site, agent host); `doctrine/design` (READMEs, `AGENTS.md`, vendored engine proto and schemas, plans) | Access root `/home/zby/llm/commonplace/related-systems/.revisions/helixdb--helix-foundry/fa7bf4d4f5ff513aa4288d131555930bf87447dc`. Initially inspected: full tracked file list; `README.md`; `AGENTS.md` (Commands, Layout, Rules, Backend excerpts); `backend/README.md` (engine, questions, healing, Founder sections); `local/README.md`; `local/compose.yaml` image pins; `agent-host/README.md`; `backend/ontologyagent/client.go`; `backend/pb/proto/ontology_agent/v1/README.md`; `backend/pb/proto/ontology_agent/v1/agent.proto` RPC list; `backend/agent/loop.go` header | `README.md`, `AGENTS.md`, `backend/README.md`, `local/README.md`, `local/compose.yaml`, `agent-host/README.md`, `backend/ontologyagent/client.go`, `backend/pb/proto/ontology_agent/v1/README.md`, `backend/pb/proto/ontology_agent/v1/agent.proto`, `backend/agent/loop.go` | The ontology-agent engine's source is not in this repository: engine-internal prompts, extraction, verification and Ask behavior are supported only at the `doctrine/design` layer. Hosted Helix's host implementations are absent: hosted-only operation cannot be characterized. No run traces: no `observed run` conclusions |
