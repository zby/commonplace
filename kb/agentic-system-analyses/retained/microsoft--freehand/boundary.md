---
type: agentic-system-analyses/types/agentic-system-boundary.md
description: "FreeHand’s coding-agent runtime, its shipped session clients and its Harbor adapter at commit ddfc641a3c62e972b70ceefa6d6d584ab5460648."
run-id: AAS-2026-12-05-freehand-10ee08ec852a-01
result-disposition: complete
target-class: enclosing runtime
boundary-kind: whole-system
reviewed-boundary: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
analysis-cutoff: "2026-12-05"
evidence-tier: code-grounded
source:
  kind: git
  identity: https://github.com/microsoft/freehand
  revision: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
  path: /home/zby/llm/commonplace/related-systems/microsoft--freehand
  sha256: null
---

# FreeHand boundary

## Boundary and evidence

This analysis covers how FreeHand runs a coding task and determines what the model sees on the next call. FreeHand qualifies as an enclosing runtime because its own turn loop calls the provider, interprets the response, executes requested shell actions, appends the results and decides whether to call again. The provider may reject an edited transcript. The loop can then restore the last accepted copy and tell the model why. The shipped prompt tells the model how its edits take effect. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`, `src/freehand/prompt.md`.

> self.items.append(self.provider.tool_result(call.get("call_id"), result))
> --- `src/freehand/runtime/agent.py`

> if not calls and resp.get("status") != "incomplete":
>     return ("replied" if interactive else "done"), reply
> --- `src/freehand/runtime/agent.py`

The whole-system boundary follows sessions through headless and interactive use, the local web service and its desktop client, and execution inside a Harbor task container. The Harbor adapter stages FreeHand’s runtime, launches it and downloads its session files. Harbor’s task environment and scoring are external. Likewise, the boundary includes FreeHand’s provider adapters, shell invocation and MCP client. Provider inference, the operating system, external commands and configured MCP servers supply behavior whose internals this revision cannot establish. SRC-1 `src/freehand/cli.py`, `src/freehand/control.py`, `src/freehand/server.py`, `desktop/main.js`, `src/freehand/integrations/harbor.py`, `src/freehand/mcp.py`.

The evidence tier is code-grounded at commit `ddfc641a3c62e972b70ceefa6d6d584ab5460648` with an analysis cutoff of 2026-12-05. The table records functional coverage. Initial inspection traced the material entry points and state consumers. Files grouped by role include supporting files inventoried in the tree without individual inspection.

| Tracked top-level entries (SRC-1) | Coverage | Role and limit |
|---|---|---|
| `src` | Included | `src/freehand/cli.py` starts the headless agent or interactive client. `src/freehand/session.py` prepares session state and project instructions. `src/freehand/prompt.md` governs model edits. `src/freehand/runtime/agent.py` reloads the transcript and writes turn state. `src/freehand/runtime/compaction.py` supplies the optional rolling-summary prompt. `src/freehand/runtime/providers.py` and `src/freehand/copilot_bridge.py` translate calls. `src/freehand/runtime/calltrace.py` records calls. |
| `src` (session consumers and integrations) | Included | `src/freehand/control.py` opens sessions and copies transcript state. The terminal UI, `src/freehand/server.py` and browser client under `src/freehand/web/` expose session operations. `src/freehand/snapshots.py` maintains working-directory checkpoints. `src/freehand/workbench.py` exposes user-operated workspace tools. `src/freehand/integrations/harbor.py` runs the container entry point `src/freehand/runtime/run.sh`. |
| `desktop` | Included | `desktop/main.js` connects the Electron client to the local service. `desktop/bundle_entry.py` enters the shipped CLI, and `src/freehand/daemon.py` manages service lifetime across window closures. |
| `pyproject.toml`, `install.sh`, `uv.lock` | Included | Installation and dependency surface. The console entry point and packaged prompt, web assets and runner are declared in `pyproject.toml`. |
| `AGENTS.md`, `README.md`, `docs` | Included | Project instructions can enter a session started in this repository. Usage, configuration, workbench and container documentation describe intended operation. `docs/benchmarks.md` describes evaluation through Harbor. Documentation and illustrations supply author claims only. |
| `tests`, `.github` | Included | `tests/test_runtime.py` scripts provider responses. `tests/test_compaction.py` exercises rolling summaries. Browser and desktop tests cover session consumers. `.github/workflows/nightly-live.yml` defines optional live-provider checks. These definitions establish what is checked. No results of those checks were supplied. |
| `scripts` | Included | The tree lists asset-generation utilities for file icons, model icons and model metadata consumed by the packaged product. Their implementation was not traced. |
| `README.es.md`, `README.fr.md`, `README.ja.md`, `README.ko.md`, `README.zh-CN.md` | Excluded | Localized introductions. Translation accuracy is outside this analysis. |
| `CHANGELOG.md`, `.gitignore` | Excluded | Release history and checkout housekeeping. The boundary supports neither historical reconstruction nor conclusions about untracked files. |
| `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `LICENSE`, `SECURITY.md`, `SUPPORT.md`, `THIRD_PARTY_NOTICES.md` | Excluded | Project governance, support and legal material. The analysis cannot assess compliance, incident response or support practice. |

## Source register

| Source ID | Kind | Identity/location | Revision or capture | Evidence layer | Inspected scope | Citation anchors | Access gaps and conclusion prevented |
|---|---|---|---|---|---|---|---|
| SRC-1 | git | `https://github.com/microsoft/freehand` | `ddfc641a3c62e972b70ceefa6d6d584ab5460648` | implementation, doctrine/design | Implementation covers the tracked tree, CLI and desktop entry points, session controller, model/tool loop, provider interface, compaction, snapshot and Harbor paths, and evaluator definitions. Doctrine/design covers the shipped runtime prompt, project instructions and benchmark setup. | Implementation [turn loop](https://github.com/microsoft/freehand/blob/ddfc641a3c62e972b70ceefa6d6d584ab5460648/src/freehand/runtime/agent.py), [controller](https://github.com/microsoft/freehand/blob/ddfc641a3c62e972b70ceefa6d6d584ab5460648/src/freehand/control.py), [Harbor adapter](https://github.com/microsoft/freehand/blob/ddfc641a3c62e972b70ceefa6d6d584ab5460648/src/freehand/integrations/harbor.py). Doctrine/design [model instructions](https://github.com/microsoft/freehand/blob/ddfc641a3c62e972b70ceefa6d6d584ab5460648/src/freehand/prompt.md), [benchmark setup](https://github.com/microsoft/freehand/blob/ddfc641a3c62e972b70ceefa6d6d584ab5460648/docs/benchmarks.md). | The acquired input supplies no independent execution trace or controlled comparison. It cannot establish deployed reliability, benchmark reproducibility or the effect of transcript editing on task success. |
