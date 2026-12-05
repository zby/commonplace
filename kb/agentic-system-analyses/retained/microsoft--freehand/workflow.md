---
type: agentic-system-analyses/types/agentic-system-workflow-report.md
description: "How a Harbor benchmark task reaches FreeHand’s container runtime, and which results return to the trial host."
run-id: AAS-2026-12-05-freehand-10ee08ec852a-01
reviewed-boundary: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
---

# FreeHand workflow report

## Workflow account

The Harbor benchmark path exposes both ends of a coding task. Harbor supplies the instruction, a task environment and a context object for reporting. FreeHand’s host adapter stages the request and starts a headless agent inside that environment. The agent can change task files there. The host collects the session separately. This path makes it possible to trace who owns the next decision and what crosses back after the model stops. SRC-1 `docs/benchmarks.md`, `src/freehand/integrations/harbor.py`. See [WF-RTE-harbor-trial](#wf-rte-harbor-trial).

**Prepare the task.** The adapter queries the container user and tries session directories in order until it can write one. Setup checks for Python, attempts installation if needed, and checks again. Failure to find a writable root or obtain Python raises a setup error. For a fresh trial, the adapter prefixes the instruction with an environment note naming the user and the default task directory, packages the runtime, prompt and configuration, and uploads them to a staging directory. A container command copies them into the session directory as the task user. The adapter checks that command’s return code before launching. The environment note literally names `/app` even though the configured shell working directory can be overridden. SRC-1 `src/freehand/integrations/harbor.py`, `src/freehand/runtime/agent.py`.

**Run the task.** The launcher starts one Python agent. On a fresh session the agent wraps the task file as a user message. The configured provider receives the prompt, adapter-prepared history and tool declaration. The model chooses a command or reply. The container agent dispatches shell calls, pairs the results with the calls and decides whether to request another step. A failed command gives the model evidence for a further attempt. The model decides whether to repair the work or run a task-specific check. The ordinary completed reply ends the turn without any required comparison to a reference answer. Limits or errors can also end it. SRC-1 `src/freehand/runtime/run.sh`, `src/freehand/runtime/agent.py`. See [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) and [RT-RTE-command-execution](runtime.md#rt-rte-command-execution).

**Return the result.** On the normal finish path the agent writes status and summary to the session’s `log/result.md` and saves the transcript and metadata. Shell effects already reside in the task environment. The host polls metadata for usage and cost while the runner is active. When the runner returns, the host logs its exit code. Cleanup attempts one final metadata refresh followed by a download of the session directory to the trial logs. A nonzero runner return alone triggers neither another model turn nor rejection by the adapter. A final refresh exception can skip the download, and a download exception can leave the host without the session files. Either exception is logged. The metadata’s logs path therefore cannot certify delivery. Harbor’s subsequent grading is external. No supplied execution or score establishes that a task passed, a repair worked or the host obtained a complete copy. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/integrations/harbor.py`.

## Shared records

### Components

none declared in this member

### Operative objects

none declared in this member

### Routes

#### WF-RTE-harbor-trial

Label: Harbor trial handoff

The host adapter owns staging, launch and collection. This route encloses [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) and crosses the host–container boundary before and after that turn. [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) describes the inner model-to-shell handoff. Implementation evidence here extends inspection of the host adapter to its setup checks, handling of runner exit, and ordering of final refresh and download. SRC-1 `src/freehand/integrations/harbor.py`, `src/freehand/runtime/run.sh`, `src/freehand/runtime/agent.py`.

- Immediate return: The adapter’s run method returns control to Harbor with usage and metadata in the supplied context if refreshed. Successful download places the session under the trial logs.
- Later read-back: uninspected — the adapter exposes a session copy for later inspection. No later trial consumer reading that copy was traced.
- Delegated visibility: The container agent gets the staged prompt, config and task, plus access to its working directory. The host refresh reads session metadata. Its final download requests the session root, which by default is separate from the task working directory.
- Selection predicate: Harbor invokes the FreeHand adapter for the trial. A successful harness install precedes launching the staged runner.
- Invalidation or expiry: Collection runs on leaving the runner call. An install error occurs before this collection block. Failed collection has no retry in that block.
- Activation or effect: The code wires a container launch, context updates and best-effort session transfer. Task success and transfer completion are unobserved.
- Evidence limits: The pinned adapter implements these handoffs. Actual task images, provider replies, trial artifacts and Harbor grader results were not supplied.
- implementation conclusion status: wired
- operation conclusion status: uninspected

The launch and cleanup have different acceptance conditions. Setup can reject a failed install. Once launched, a returned exit code is logged, and artifact collection is attempted even after an unsuccessful run. The adapter has no task answer oracle at either checkpoint. SRC-1 `src/freehand/integrations/harbor.py`.

> r = await environment.exec(f"bash {self.root}/src/run.sh", cwd=self.root, env={"FREEHAND_SESSION": self.root})
> log.info("freehand: run.sh exited %s", r.return_code)
> --- `src/freehand/integrations/harbor.py`

> await self._refresh(environment)
> await environment.download_dir(self.root, self.logs_dir / "harness")
> --- `src/freehand/integrations/harbor.py`

### Claims

none declared in this member

### Evidenced absences

none declared in this member

### Behavioral-authority paths

none declared in this member

## Annotations

#### On [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn)

In a fresh Harbor trial, the turn’s immediate client is the staged runner. The status and summary are available to the host through collection. The runner’s exit code carries less information than the status because several stop conditions share zero. The outer handoff and its collection limits are recorded in [WF-RTE-harbor-trial](#wf-rte-harbor-trial).
