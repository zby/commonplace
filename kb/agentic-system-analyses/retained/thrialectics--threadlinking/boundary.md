---
type: agentic-system-analyses/types/agentic-system-boundary.md
description: "Threadlinking's decision-capture, maintenance and retrieval system at Git commit 7ebdea7cb25f650f0a2970a7cc89275bf265d1a9."
run-id: AAS-2026-12-21-threadlinking-0f07283476dd-01
result-disposition: complete
target-class: "memory/knowledge/context-engineering system"
boundary-kind: whole-system
reviewed-boundary: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
analysis-cutoff: "2026-12-21"
evidence-tier: code-grounded
source:
  identity: https://github.com/thrialectics/threadlinking
  kind: git
  path: /home/zby/llm/commonplace/related-systems/thrialectics--threadlinking
  revision: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
  sha256: null
---

# Threadlinking boundary

## Boundary and evidence

Threadlinking is a **memory/knowledge/context-engineering system** for retaining the reasons behind code decisions and finding them in later work. It organizes snippets and file links into named threads. The shipped Claude Code instructions guide what to save and when to look it up; people can also use the CLI directly. (SRC-1 `README.md`, `skills/threadlinking/SKILL.md`, `src/index.ts`.)

> - **Snippets** are decision records: the why, alternatives considered, constraints.
> - **File links** connect files to the decisions behind them.
> --- `skills/threadlinking/SKILL.md`

The boundary is **whole-system** for Threadlinking, not for the enclosing Claude runtime. Both package binaries lead to in-repository callers of the memory operations. The CLI and MCP handlers write thread state through shared operations and read it back for later lookup, search, and export. The installer also supplies an edit hook that tracks candidate file paths and a session-start hook that invokes the CLI's `context` command. That command reloads retained state and prints a thread and pending-file summary; it does not itself replay decision snippets. The slash commands and review skill request those details through MCP. (SRC-1 `package.json`, `src/index.ts`, `src/mcp/server.ts`, `src/core/operations/snippet.ts`, `src/core/storage.ts`, `src/commands/init.ts`, `src/commands/track.ts`, `src/commands/context.ts`, `commands/context.md`, `skills/thread-review/SKILL.md`.)

> const META_INDEX_PATH = join(BASE_DIR, 'index.json');
> const THREADS_DIR = join(BASE_DIR, 'threads');
> const PENDING_PATH = join(BASE_DIR, 'pending.json');
> --- `src/core/storage.ts`

> command: 'npx threadlinking context',
> --- `src/commands/init.ts`

External dependencies are Node/npm, the local filesystem, the shell and `jq` for edit tracking, the JavaScript packages in the manifest, and the named MiniLM embedding model for semantic search. The implementation that invokes the dependencies is in scope; their internals, the actual model weights and downloaded artifacts are not frozen here. That prevents conclusions about dependency guarantees, exact deployed binaries or reproducible retrieval quality. Claude Code runs hooks, loads instructions and decides when to call tools; Claude Desktop is another documented MCP client. Neither host's implementation nor live sessions are included, so the analysis cannot establish that the host follows the capture rubric, that hook output reaches any particular model context, or that recall improves later decisions. (SRC-1 `package.json`, `src/commands/init.ts`, `src/mcp/index.ts`, `src/embeddings/embedder.ts`, `src/embeddings/index.ts`, `README.md`.)

The frozen source is commit `7ebdea7cb25f650f0a2970a7cc89275bf265d1a9` with applicability cutoff **2026-12-21**. Evidence is **code-grounded**: the pinned implementation and shipped instructions are available, but no runtime traces, installed package, CI results or outcome evaluations were supplied. Tests are inspected as source, not run; they cannot establish passing behavior or effectiveness. The table records initial, selective inspection, not a claim that every line in every included directory was read.

| Top-level tracked file or directory | Scope and role | Limit |
|---|---|---|
| `.claude-plugin` | Included: `plugin.json` and `marketplace.json` describe plugin identity and discovery (SRC-1 `.claude-plugin/plugin.json`, `.claude-plugin/marketplace.json`). | Metadata does not establish a successful install. |
| `.github` | Included as evaluation infrastructure: CI builds and runs tests across its OS and Node matrix (SRC-1 `.github/workflows/ci.yml`). | Run logs unavailable; no result by platform. |
| `.gitignore` | Included as packaging context: generated build output and local MCP config are ignored (SRC-1 `.gitignore`). | Not evidence of installed host configuration. |
| `.npmignore` | Included as packaging context alongside the package allowlist (SRC-1 `.npmignore`, `package.json`). | No tarball inspection; no claim about actual registry contents. |
| `CLAUDE.md` | Included as repository-level session, capture, retrieval and maintenance guidance, distinct from the generated global block (SRC-1 `CLAUDE.md`, `src/commands/init.ts`). | Guidance is not proof of host compliance. |
| `LICENSE` | Deliberately excluded: licensing text is not part of the memory loop (SRC-1 `LICENSE`). | No licensing analysis. |
| `README.md` | Included as user-facing use, setup, operation and maintenance guidance (SRC-1 `README.md`). | Scenarios illustrate intended use, not observed sessions. |
| `ROADMAP.md` | Deliberately excluded as evidence of shipped behavior: project roadmap (SRC-1 `ROADMAP.md`). | No claim about delivery of planned work. |
| `bin` | Included: the CLI and MCP launchers import their respective build outputs, traced to the TypeScript entry points (SRC-1 `bin/threadlinking`, `bin/threadlinking-mcp`, `tsconfig.json`, `src/index.ts`, `src/mcp/index.ts`). | Generated outputs not available at the pin. |
| `commands` | Included: `/threadlink` requests snippet/attach; `/context` requests list/show; `/explain` requests file lookup (SRC-1 `commands/threadlink.md`, `commands/context.md`, `commands/explain.md`). | These are host-facing instructions, not autonomous execution. |
| `docs` | Deliberately excluded as evidence of shipped behavior: the storage/correctness and redundancy refactor plans under `docs/plans/` (SRC-1 `docs/plans/2026-03-09-refactor-storage-correctness-and-performance-plan.md`, `docs/plans/2026-03-14-refactor-reduce-redundancy-plan.md`). | No account of refactor history or inference from a planned change alone. |
| `package-lock.json` | Included as dependency metadata; identified in the tree, not inspected beyond inventory (SRC-1 `package-lock.json`). | No lockfile-level dependency analysis. |
| `package.json` | Included: package entries, dependencies and build/test scripts (SRC-1 `package.json`). | Declared package contract only. |
| `skills` | Included: capture rubric, thread selection, retrieval cues, history review and maintenance suggestions (SRC-1 `skills/threadlinking/SKILL.md`, `skills/thread-review/SKILL.md`). | Review instructions are not an evaluator of recall quality. |
| `src` | Included: CLI registration and command handlers for setup, pending-file admission and reload, thread edits and cleanup; stdio MCP server and tool handlers; core per-thread and pending persistence, shared write, search, export, analytics, audit and pruning paths; embedding and vector-index code. Initial trace followed entry points and call sites into the state readers and writers, including `init` → `track`/`context` and MCP snippet/show/search → shared operations. (SRC-1 `src/index.ts`, `src/commands/init.ts`, `src/commands/track.ts`, `src/commands/context.ts`, `src/commands/update.ts`, `src/commands/rename.ts`, `src/commands/clear.ts`, `src/mcp/index.ts`, `src/mcp/server.ts`, `src/core/storage.ts`, `src/core/operations/snippet.ts`, `src/core/operations/attach.ts`, `src/core/operations/show.ts`, `src/core/operations/search.ts`, `src/core/operations/export.ts`, `src/core/operations/analytics.ts`, `src/core/operations/audit.ts`, `src/core/operations/prune.ts`, `src/core/operations/semantic.ts`, `src/embeddings/embedder.ts`, `src/embeddings/index.ts`.) | Source paths, not measured operation. |
| `tests` | Included as evaluation source: CLI subprocess checks, setup and instruction installation tests, lifecycle cases from capture and file association to retrieval and cleanup, and lower-level operations, audit, storage, ignore and validation tests. Initial inspection covered test names and selected call sites. (SRC-1 `tests/cli.test.ts`, `tests/init.test.ts`, `tests/lifecycle.test.ts`, `tests/operations.test.ts`, `tests/audit.test.ts`, `tests/storage.test.ts`, `tests/ignore.test.ts`, `tests/utils.test.ts`.) | No run results or effect on model behavior. |
| `tsconfig.json` | Included: maps `src` to `dist` (SRC-1 `tsconfig.json`). | No build verification. |
| `vitest.config.ts` | Included: selects Node test files (SRC-1 `vitest.config.ts`). | No test execution. |

## Source register

| Source ID | Kind | Identity/location | Revision or capture | Evidence layer | Inspected scope | Citation anchors | Access gaps and conclusion prevented |
|---|---|---|---|---|---|---|---|
| SRC-1 | git | `https://github.com/thrialectics/threadlinking` | 7ebdea7cb25f650f0a2970a7cc89275bf265d1a9 | implementation; doctrine/design | Access root: `/home/zby/llm/commonplace/related-systems/thrialectics--threadlinking`. Implementation: tracked tree, package and build configuration, both `bin` launchers, `src/index.ts`, `src/commands/init.ts`, `src/commands/track.ts`, `src/commands/context.ts`, `src/mcp/index.ts`, `src/mcp/server.ts`, `src/core/storage.ts`, operation and embedding call sites named above, and CI/test sources as scoped above. Doctrine/design: `README.md`, `CLAUDE.md`, both plugin manifests, the embedded instructions in `src/commands/init.ts` and `src/mcp/server.ts`, and the three command and two skill documents named above. | Implementation: [package](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/package.json), [installer](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/src/commands/init.ts), [storage](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/src/core/storage.ts), [MCP tools](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/src/mcp/server.ts). Doctrine/design: [README](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/README.md), [capture skill](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/skills/threadlinking/SKILL.md), [review skill](https://github.com/thrialectics/threadlinking/blob/7ebdea7cb25f650f0a2970a7cc89275bf265d1a9/skills/thread-review/SKILL.md). | Implementation: no deployed artifacts, host or dependency implementations, weights, or execution records were acquired; no deployed-behavior or effectiveness finding. Doctrine/design: instructions establish what the system asks of callers, not whether callers comply. |
