---
type: agentic-system-analyses/types/agentic-system-runtime-report.md
description: "How FreeHand runs coding turns, admits transcript and workspace edits, and returns control across local clients, provider adapters and Harbor."
run-id: AAS-2026-12-05-freehand-10ee08ec852a-01
reviewed-boundary: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
---

# FreeHand runtime report

## Runtime account

A fresh `freehand -p` invocation takes the task from an argument or standard input. The CLI creates a session directory with a time-and-UUID name, resolves the working directory, model, credentials and provider, expands an applicable slash command, and writes the initial context and request into the task file. The headless driver attaches user hooks and calls Agent.run. The agent acquires the session lock, loads state, configuration and prompt, and wraps the task as a provider-native user message. A resumed CLI request instead calls submit with the new message. It can reuse saved context even after the original process has exited. SRC-1 `src/freehand/cli.py`, `src/freehand/ui.py`, `src/freehand/session.py`, `src/freehand/runtime/agent.py`.

The model chooses whether to issue a command or reply. FreeHand decides when to send the next request, what tools to dispatch and when to stop. It rechecks transcript edits before calls and after the batch of tools, drains pending messages, optionally compacts, accounts for the response, and executes decoded calls in order. A nonempty completed reply without calls ends ordinary work. An incomplete reply gets another iteration. Three consecutive completed empty replies end in error. Refusal, cancellation, provider failures, context overflow, and configured turn or cost limits have separate exits. Limits apply at loop checkpoints and cost uses recorded usage. The runtime does not grade the work before returning. Headless completion writes a status and summary to result.md, saves metadata and transcript, and journals the finish. Inspect status as well as process exit code: even a turn-limit stop can return zero. Interactive completion leaves a session ready for another message. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/ui.py`. See [RT-RTE-coding-turn](#rt-rte-coding-turn), [RT-CMP-model](#rt-cmp-model).

The terminal and local web controller support intervention during a turn. A steerable Responses connection can send new input during generation. Otherwise the agent can deliver waiting input before a later call. A person can defer another turn, interrupt generation or the active command, rewind or branch. The desktop enters the local service through its client. The controller can replay events and watch another process's journal. A nonblocking advisory file lock coordinates cooperating run/submit callers on platforms with fcntl. Without that module the lock context yields directly. It does not serialize arbitrary external file writers. Fork creates a new session and copies selected conversation state and snapshots. Its ordinary destination shares the original working directory, so conversation branching does not roll back or isolate file effects. SRC-1 `desktop/main.js`, `src/freehand/server.py`, `src/freehand/control.py`, `src/freehand/ui.py`, `src/freehand/session.py`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`.

Four cases bound the controls on this loop.

1. **Workspace change.** The model's advertised local tool is bash. A shell process can run installed programs and modify files under its operating-system identity. A configured veto covers the command presented to the model's bash dispatcher. User shell, workbench, hooks themselves, and remote MCP operations have different executors. The deployed grants, installed hooks, network access and effective isolation are unknown. See [RT-RTE-command-execution](#rt-rte-command-execution). SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/hooks.py`, `src/freehand/control.py`, `src/freehand/workbench.py`, `src/freehand/mcp.py`.
2. **Replacement of model input.** A transcript edit replaces the previously saved prefix. Current-turn items added since that save survive. Provider adapters subsequently construct a request from the resulting list. For example, Responses omits reasoning without encrypted content. Anthropic filters invalid thinking blocks, can materialize file-backed image blocks including inside tool results, and translates some system messages to user text. Chat can normalize images, omit reasoning fields according to send settings, flatten tool results, and apply explicit request overrides last. A stored item is insufficient evidence of delivery. See [RT-RTE-transcript-edit](#rt-rte-transcript-edit), [RT-RTE-rolling-summary](#rt-rte-rolling-summary). SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`.
3. **Another agent host as provider.** The Copilot adapter starts a disposable SDK session, imports reconstructed message and tool events, asks for one model step, and returns pending calls to FreeHand. Declarations have no SDK handler. The bridge restricts available tools, disables ambient discovery and checks managed policy before import and after generation. It refuses unresolved or managed policy because the outer executor cannot enforce it. Cleanup attempts abort and delete under suppressed exceptions. The external SDK must honor those session options. The ordinary Chat adapter instead permits request_extra to replace wire fields including tools. A provider accepting additional tools could have separate effects. The FreeHand dispatcher still implements only bash. No such service activity was supplied. SRC-1 `src/freehand/copilot_bridge.py`, `src/freehand/runtime/providers.py`, `src/freehand/runtime/agent.py`.

> check_policy(await session.rpc.managed_settings.get())
> imported = sdk.SessionHistoryImportConversationRequest.from_dict({"events": history(request["items"])})
> --- `src/freehand/copilot_bridge.py`

4. **External task environment.** Harbor supplies a task and environment. Its FreeHand adapter copies the runtime, config, prompt and instruction into that environment, starts run.sh there, polls metadata and attempts to download the harness directory. The script starts Python once. A writable staged source file can change on disk without changing the running interpreter's code. A later launch would need to execute the changed source. Container permissions, external grading and actual trial outcomes are outside this executable loop. Transport defaults for benchmark runs can be changed by recognized adapter overrides. SRC-1 `src/freehand/integrations/harbor.py`, `src/freehand/runtime/run.sh`, `docs/benchmarks.md`.

Interactive support also issues separate model calls. Auto-title supplies at most 2,000 characters of the first request and 1,000 of the first reply to a temporary agent. It discards responses with calls and rechecks whether the person has already named the session. The optional next-question feature builds a separate tool-free request for a completed, current turn while idle. It selects user and assistant display entries, truncates each to its last 3,000 characters, keeps up to eight, then drops oldest entries to fit a character budget. The timeline normally strips an initial context block and distinguishes shared shell output. This selects by event kind and text boundaries, without inspecting what a person pasted or an assistant repeated. The helper sets a 512-token output cap. Copilot rejects that setting before SDK dispatch, so the selected text never reaches Copilot inference. On this error the worker records `failed` with empty text if the turn is still current and uncancelled. The service persists suggestion state. Accepting a displayed result writes it to the editor. Sending it remains the person's decision. Neither helper executes response tools in its own calling code. SRC-1 `src/freehand/session.py`, `src/freehand/control.py`, `src/freehand/export.py`, `src/freehand/suggestions.py`, `src/freehand/web/suggestions.js`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`.

> max_output_tokens=512, request_extra={}, parallel_tool_calls=True,
> --- `src/freehand/suggestions.py`

The source passages below describe implementation and the shipped prompt's stated intent. Coverage beyond the initial boundary anchors includes shell environment filtering, hook attachment, command expansion, suggestion generation and acceptance, and the Copilot session policy. No run trace or comparative result was supplied. Actual selection of these routes, model compliance, task success and benefits of editing remain unobserved.

## Shared records

### Components

#### RT-CMP-model

Label: Configured provider model

Distributed-parametric inference is external. FreeHand stores a symbolic model name, provider and endpoint configuration in session files. Gateway and deployment resolution and interactive model switching can change which model serves later calls. The revision pins the client source. It supplies neither a parameter snapshot nor an immutable binding from every configured name to weights. The client requests inference without updating parameters. Provider-side parameter change and endpoint resolution over time remain uninspected. The main turn, summary and auxiliary calls prepare different contexts for the configured provider. Copilot rejects the capped rolling-summary and next-question requests before inference. SRC-1 `src/freehand/session.py`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`.

> self.cfg.update(model=model, provider=provider, **settings)
> --- `src/freehand/runtime/agent.py`

### Operative objects

#### RT-OBJ-transcript

Label: Editable transcript

The session JSON file stores ordered provider-native items. Roles, types, call IDs and result associations are symbolic fields consumed by adapter code. Message text and tool output are interpreted by the model. Provider reasoning payloads can be opaque to FreeHand. The session also carries metadata, a last-good copy, journal and saved tool outputs. The journal serves interface history even if the foreground transcript has been shortened. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`, `src/freehand/control.py`.

### Routes

#### RT-RTE-coding-turn

Label: Coding turn

The person or task driver supplies an open request. The model proposes actions using the session prompt and accumulated evidence. The runtime selects the adapter, handles call IDs, runs valid local calls, returns results and applies the stop rules. A model reply is the ordinary completion decision. Neither an expected answer nor per-action human approval is an input to that rule. A Harbor trial can have an external evaluator. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/ui.py`, `src/freehand/integrations/harbor.py`.

- Immediate return: Provider reply or stop status to the client, paired tool results to the ongoing loop.
- Later read-back: Session reload supplies saved items and metadata to the resumed agent.
- Delegated visibility: Provider receives adapter-constructed input and tools. For a compatible foreground request, Copilot receives converted history for one SDK session. The capped rolling-summary and next-question requests stop in the local adapter.
- Selection predicate: Fresh task or submitted message, followed by calls or an incomplete response within the current budget.
- Invalidation or expiry: Completion or a stop ends this invocation. Resume, rewind, edits and branches change the next invocation's input.
- Activation or effect: Dispatch and continuation are wired. Task correctness and successful completion are unobserved.
- Evidence limits: Provider internals, deployed settings and actual requests were not supplied.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> status, summary = self.run_turn(interactive=False)
> self.finish(status, summary)
> --- `src/freehand/runtime/agent.py`

#### RT-RTE-command-execution

Label: Command execution and workspace changes

A model proposes a shell command under the user's task and prompt. The loop checks argument shape, timeout and any attached pre-bash hook. Valid dispatch starts a subprocess in the configured workdir, with process-group cancellation and combined stdout/stderr. Tool results include exit information and a bounded view of output, with full output on disk. A successful OS write admits a product change immediately. The client does not require a separate acceptance vote or reference answer. A command may itself run a test with an expected result. The request determines whether such a check occurs. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/hooks.py`.

- Immediate return: Tool result, validation message or hook refusal paired with the call.
- Later read-back: Changed files and saved output remain accessible to later processes with the requisite access.
- Delegated visibility: Shell receives a command, working directory and environment. MCP tools reached from shell receive the chosen arguments on a configured process or HTTP transport.
- Selection predicate: Valid bash call, timeout in range, snapshot event ready when installed, and no blocking hook result.
- Invalidation or expiry: Process timeout or cancellation can stop execution. Controller undo or selected-file restore requires a usable checkpoint and covered files. External service effects need their own recovery.
- Activation or effect: OS and external services determine which operations take effect. A nonzero exit can follow a partial write.
- Evidence limits: No grant inventory, checkpoint success, remote effects or benchmark result was supplied.
- implementation conclusion status: wired
- operation conclusion status: uninspected

The blocking hook is a **policy** owned by the user and implemented at tool_bash before launch. The headless UI and controller attach it. Bare Agent starts without the callback, including the staged container runner. Blocking hook failure, timeout or nonzero exit stops that dispatch. The person's independent shell uses inputs.run_shell and can share output with the model. Post-event hooks run user-configured programs. A snapshot-ready event allows the shell to proceed even if checkpoint creation disabled undo. Snapshot exclusions include ignored and oversized new files. Shell environment filtering defaults to inheritance, supports exclusions and final explicit settings, and supplies the session path. None of these checks changes the OS identity. MCP server names may enter the initial context, schemas and results can be requested on demand, and a configured POSIX stdio server can persist across calls. Actual grants and responses depend on configuration. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/shellenv.py`, `src/freehand/hooks.py`, `src/freehand/ui.py`, `src/freehand/control.py`, `src/freehand/snapshots.py`, `src/freehand/mcp.py`, `src/freehand/integrations/harbor.py`.

> blocked = self.pre_bash_hook(cmd)
> if blocked:
>     return f"bash: blocked by hook: {blocked}"
> --- `src/freehand/runtime/agent.py`

#### RT-RTE-transcript-edit

Label: Transcript edit admission

The shipped prompt asks the model to remove, shorten or reorganize history as needed. Bash or a person's edit can supply a replacement. A changed file hash triggers parsing. The loader accepts an items list in a mapping or a bare list, checks for dictionary elements, and appends the unsaved tail. Malformed input leaves prior items in memory with a diagnostic. At the provider, structural acceptance supplies a compatibility signal. It provides no semantic oracle for accuracy, safety or task relevance. The edit can persist until changed, carried into a branch, or partly lost in format conversion. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`, `src/freehand/session.py`, `src/freehand/prompt.md`.

- Immediate return: Loaded replacement and queued diagnostic, or prior in-memory items after a parse error.
- Later read-back: Subsequent calls consume adapter-selected content. Restart reads saved items and metadata.
- Delegated visibility: The inference provider receives its serialized view. The Copilot bridge reconstructs events from supported roles and parts.
- Selection predicate: Different saved-file hash and accepted local shape. Provider validation occurs later.
- Invalidation or expiry: A recognized rejection with pending edit and available last-good copy can restore the saved baseline. Other failures have separate handling.
- Activation or effect: The model input can change. Preservation of important information and changes to later choices are unobserved.
- Evidence limits: File shape and provider acceptance cannot verify a summary or certify the literal contents of the next wire request.
- implementation conclusion status: wired
- operation conclusion status: uninspected

Recovery is a **protocol** owned by Agent. Last-good is written on an ordinary save with no pending edit. This can include newly appended content that has yet to be sent. It is a recovery baseline, not a byte-for-byte archive of a successful wire request. Effort errors and enabled compaction's overflow branch take precedence over edit rollback. The remaining edit-rejection predicate accepts HTTP 400, narrowly matched content-schema 422s and certain in-stream tool-history validation errors. The service must return a recognized diagnostic. Startup has a different loader: it indexes the saved mapping by items and falls back on a parse/access exception there. Unpaired calls, rejected images or rejected reasoning have separate repair paths. SRC-1 `src/freehand/runtime/agent.py`.

> self.items = items + tail
> --- `src/freehand/runtime/agent.py`

> if good and not self.edited_pending:
>     shutil.copyfile(self.h / "transcript.json", self.state_dir / "transcript.last_good.json")
> --- `src/freehand/runtime/agent.py`

#### RT-RTE-rolling-summary

Label: Rolling summary admission

Optional compaction gives code the initiation and admission decisions. FreeHand prepares a separate request for prose under a fixed summary prompt. Code picks a cut with no open tool pair, keeps recent native items, and may summarize the early part of a split user turn separately. The serializer projects supported text, skips reasoning items and clips recognized tool-result output at 2,000 characters. Chat and Anthropic have explicit conversions before serialization. Copilot's chat-shaped tool messages can take the generic role/content branch during local serialization, which can retain text beyond that clipping limit. The summary request has separate prompt/items, empty tool declarations and an output-token cap of at least 256. A smaller budget fails during preparation. Copilot rejects any such capped request locally with HTTP status 400 before calling the SDK bridge. Consequently even the locally retained tool text cannot reach a Copilot summarizer through this path. Cancellation and usage accounting are shared. SRC-1 `src/freehand/runtime/compaction.py`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`.

- Immediate return: Copilot cap rejection records `compaction_failed` and returns false with the original history intact. A threshold attempt lets the foreground turn continue. Failed forced compaction on recognized overflow returns `context_full` from the turn loop. A successful replacement consists of a labeled summary plus the retained native suffix.
- Later read-back: After successful admission, the next foreground request and session resume use the replacement. A later summary can receive the previous summary. Original items are archived on disk.
- Delegated visibility: On a provider that accepts the request, the summarizer receives the serialized selection, previous summary when applicable and instructions. On Copilot these inputs stay local. The foreground model receives the replacement through its adapter.
- Selection predicate: Enabled, threshold exceeded or forced on recognized overflow, and a suitable cut exists. Disabled by default.
- Invalidation or expiry: Adapter rejection prevents generation. Refused, incomplete, empty, tool-bearing or insufficiently smaller output fails admission. A detected intervening transcript change also prevents replacement. Overflow retry is bounded.
- Activation or effect: Successful admission changes future input. The size estimate and output checks do not assess factual fidelity.
- Evidence limits: No reference summary, actual compaction or measured benefit was supplied.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> or cfg.get("max_output_tokens")):
> --- `src/freehand/runtime/providers.py`

> if cap < 256:
>     raise ValueError("not enough context space to generate a summary")
> --- `src/freehand/runtime/agent.py`

> if not summary or _compaction.estimate(replacement) >= _compaction.estimate(original):
> --- `src/freehand/runtime/agent.py`

### Claims

#### RT-CLM-context-management

Label: Context management

FreeHand asks the agent to manage its own context so it can spend less on irrelevant material and do better work. The runtime affords editing and an optional independent compactor. The evidence supports the instruction and wiring. It supplies no causal comparison of quality or overhead. SRC-1 `src/freehand/prompt.md`, `src/freehand/runtime/compaction.py`.

> You can edit it to remove, shorten or reorganize anything
> --- `src/freehand/prompt.md`

### Evidenced absences

none declared in this member

### Behavioral-authority paths

#### RT-BAP-session-instructions

Label: Session instructions

The model receives the session prompt through the adapter's instruction channel. The startup context block can additionally carry user instructions, trusted project instructions, skill names/descriptions/paths, and configured MCP names as user-message text. A matched skill expansion asks the model to read its file. A file-backed slash command can supply its body directly. These are instructions interpreted by the model. The trust choice gates automatic project instruction and skill discovery in the relevant client, without revoking the shell's ability to read files. Session creation can copy settings and prompt, and fork copies them again. Editing the session prompt on disk has a verified consumer at prompt load on start or API switch. A file change alone does not demonstrate immediate reload. Edited source, skills or settings have effects only when a consumer reads them. Recovery may require restoring the relevant file or selecting another configuration. SRC-1 `src/freehand/session.py`, `src/freehand/usercommands.py`, `src/freehand/cli.py`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`.

> listed = skills(cwd, project)
> --- `src/freehand/session.py`

## Annotations

none
