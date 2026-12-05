---
type: agentic-system-analyses/types/agentic-system-memory-report.md
description: "How FreeHand edits, summarizes, reloads and branches model context, and which retained session records reach people or providers."
run-id: AAS-2026-12-05-freehand-10ee08ec852a-01
source-identity: "https://github.com/microsoft/freehand"
reviewed-boundary: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
---

# FreeHand memory report

## Boundary and evidence

FreeHand stores the conversation the next model call can receive in a session file. It also retains material for different readers. A person can inspect an event after the model has edited it out, and can restore workspace files without rewinding the conversation. These findings concern the enclosing runtime at the revision above. The evidence is SRC-1 in the boundary's Source register. The paths below identify direct implementation reads unless marked supplied. The shipped prompt supplies design intent. No session from an actual execution was supplied.

| Entry point or operation | SRC-1 path | Coverage and limit |
|---|---|---|
| Headless start, resume, interactive submit, external-process sync | `src/freehand/cli.py`, `src/freehand/runtime/agent.py`, `src/freehand/session.py` | [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn). Session ID or working directory selects a conversation. Saved hash and pending-edit state govern adoption. |
| Model edits via bash, person edits in terminal editor, browser context inspector | `src/freehand/ui.py`, `src/freehand/control.py`, `src/freehand/prompt.md` | [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit). Browser rows show previews and apportioned token estimates. The inspector reads current items. |
| Automatic summary, overflow recovery and rejected parts | `src/freehand/runtime/compaction.py`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py` | [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary), [MEM-OBJ-summary](#mem-obj-summary), [MEM-OBJ-reasoning-payload](#mem-obj-reasoning-payload). Copilot rejects the capped summary request before inference. |
| Adapter conversion, provider cache hints, Responses reasoning check | `src/freehand/runtime/providers.py`, `src/freehand/cli.py` | [MEM-OBJ-reasoning-payload](#mem-obj-reasoning-payload), [MEM-OBJ-reasoning-summary](#mem-obj-reasoning-summary). Provider-side cache contents and inference are inaccessible. |
| Bash output, user-shared shell, hook refusal, MCP dispatch | `src/freehand/runtime/agent.py`, `src/freehand/control.py`, `src/freehand/hooks.py`; supplied `src/freehand/mcp.py` | [RT-RTE-command-execution](runtime.md#rt-rte-command-execution). Only bash is advertised by the main loop. MCP server state and user-installed hook scripts have no supplied contents or verified later readers. |
| Session instructions, project trust, named commands and skill selection | `src/freehand/session.py`, `src/freehand/usercommands.py`, `src/freehand/cli.py` | [RT-BAP-session-instructions](runtime.md#rt-bap-session-instructions), [MEM-RTE-project-instructions](#mem-rte-project-instructions). Shipped templates provide standing instructions. Files can also change through use. |
| Rewind, branch, export, trace, trash, restore and permanent deletion | `src/freehand/control.py`, `src/freehand/runtime/calltrace.py`, `src/freehand/workbench.py`, `src/freehand/cli.py`, `src/freehand/snapshots.py` | [MEM-OBJ-journal](#mem-obj-journal), [MEM-OBJ-calltrace](#mem-obj-calltrace), [MEM-OBJ-snapshots](#mem-obj-snapshots), [MEM-RTE-session-branch](#mem-rte-session-branch). Session and workspace have separate lifetimes. |
| Optional suggestion, title and silence reminder | `src/freehand/suggestions.py`, `src/freehand/session.py`, `src/freehand/runtime/progress.py` | [MEM-RTE-suggest-message](#mem-rte-suggest-message), [MEM-OBJ-journal](#mem-obj-journal), [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn). Copilot rejects the capped suggestion request before inference. Only the reminder goes directly into foreground input. |
| Desktop and service, Copilot SDK step, Harbor collection | Supplied `desktop/main.js`, `src/freehand/server.py`, `src/freehand/copilot_bridge.py`, `src/freehand/integrations/harbor.py` | [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn). Desktop reaches the controller. Copilot imports translated history into a disposable session for one step. Harbor retrieves the harness directory. External scoring, SDK retention after cleanup, and a route from trial scores back into later sessions are unestablished. |

## Core ideas

A retained transcript item has at least three possible readers. Adapter code treats roles, signatures and call IDs as structured fields. A provider interprets the accepted message or reasoning payload. A person sees a rendering that can expose only a short preview. The journal and request trace supply further views with different histories. SRC-1 `src/freehand/runtime/providers.py`, `src/freehand/control.py`, `src/freehand/runtime/calltrace.py`. [RT-OBJ-transcript](runtime.md#rt-obj-transcript).

The foreground model can decide what to forget, rewrite, or bring back through bash. A human edit has the same local file loader. With compaction enabled, code can independently choose a prefix and prepare a separate request to compress it. Copilot rejects its output cap before inference. The resulting prose can influence subsequent work as a user message even though the user never wrote or approved it. Source, message role and admission authority therefore require separate treatment. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/compaction.py`. [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary).

## Shared records

### Components

none declared in this member

### Operative objects

#### MEM-OBJ-last-good

Label: Last-good transcript copy

Distinct from [RT-OBJ-transcript](runtime.md#rt-obj-transcript). The session state directory holds a JSON copy of the active file from an eligible ordinary save. A pending edit prevents creation as well as refresh. A new branch can inherit that flag without inheriting the parent's recovery file. Startup can read it after a parse/access exception in decoding the current items. Within a turn, a recognized edit rejection can restore it and append a diagnostic for the model. This copy can contain recently appended items that have yet to reach a provider. It carries recovery authority at the loader. It has neither a per-item semantic verdict nor the human's reasons for the edit. SRC-1 `src/freehand/runtime/agent.py`. [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit) retains the save predicate.

#### MEM-OBJ-archive

Label: Compaction archive

Distinct from [RT-OBJ-transcript](runtime.md#rt-obj-transcript). Immediately before replacing the list, compaction serializes the original items to a uniquely named JSON file in the output directory. Code records the path with the compaction event. Its contents can include opaque reasoning, images and full native fields omitted from the summarizer's text. The archive is a snapshot of the pre-compaction list, which may itself include older summaries or edits. The foreground reload and provider-rejection branches read the active or last-good file. No automatic replay of this archive by those branches was identified. SRC-1 `src/freehand/runtime/agent.py`. [MEM-OBJ-summary](#mem-obj-summary) retains the write passage.

#### MEM-OBJ-reasoning-payload

Label: Provider reasoning payload

Part of: [RT-OBJ-transcript](runtime.md#rt-obj-transcript)

Responses can retain provider-generated encrypted content as a JSON field. A later Responses request with storage off carries eligible items back to the provider. The local adapter tests field presence. The payload's internal encoding, exact information, verification and effect on inference remain opaque. Anthropic signed thinking includes readable text plus a signature, while redacted thinking carries opaque data. Its send filter checks the appropriate marker and can omit the whole resulting empty message. Chat has vendor-specific reasoning strings or details, retained and sent according to settings. It is unsafe to classify all three formats as encrypted or as learned parameters. Conversion between provider formats can discard reasoning. A recognized rejection can strip earlier reasoning, save the change and notify the next call. SRC-1 `src/freehand/runtime/providers.py`, `src/freehand/runtime/agent.py`.

> if keep_reasoning and it.get("encrypted_content"):
> --- `src/freehand/runtime/providers.py`

> if kind == "redacted_thinking":
>     return bool(b.get("data"))
> --- `src/freehand/runtime/providers.py`

#### MEM-OBJ-reasoning-summary

Label: Reasoning summary

Part of: [RT-OBJ-transcript](runtime.md#rt-obj-transcript)

Responses can keep the provider's readable summary alongside the opaque field. Its prose is a separate representation. FreeHand can display its text in an item preview and log streamed summaries separately in its call trace. This supports a human reader. It does not disclose the encrypted payload or measure what the provider uses. A summary alone does not qualify a Responses reasoning item for ordinary resend. The compaction serializer skips reasoning items altogether. SRC-1 `src/freehand/runtime/providers.py`, `src/freehand/control.py`, `src/freehand/runtime/calltrace.py`, `src/freehand/runtime/compaction.py`.

> texts += [str(part.get("text") or "") for part in item.get("summary") or [] if isinstance(part, dict)]
> --- `src/freehand/control.py`

#### MEM-OBJ-summary

Label: Rolling summary

Part of: [RT-OBJ-transcript](runtime.md#rt-obj-transcript)

After successful compaction, a labeled user item on disk holds model-authored prose from earlier turns, prior summary text when recognized, and possibly a separately summarized early portion of the current task. The suffix contains native items retained verbatim at this stage. A subsequent foreground call can interpret the summary as evidence about completed and pending work. A later summarizer recognizes its framing by string boundaries and can revise it. Copilot can encounter an existing summary in saved history, but its adapter rejects the capped request to generate a new one. No signature establishes authorship. The prompt requests decisions, constraints and evidence-bearing details. Fidelity, retained reasons and subsequent reliance depend on generated content. The separate pre-compaction JSON archive contains original items including parts the summarizer never saw. SRC-1 `src/freehand/runtime/compaction.py`, `src/freehand/runtime/agent.py`. [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary).

> previous = previous[len(PREFIX):-len(SUFFIX)] if start else ""
> --- `src/freehand/runtime/compaction.py`

> write_json(archive, {"items": original})
> --- `src/freehand/runtime/agent.py`

#### MEM-OBJ-journal

Label: Session journal

Distinct from [RT-OBJ-transcript](runtime.md#rt-obj-transcript). Software appends timestamped events to session JSONL. User messages, assistant prose, shell references, edit counts and rewind events have different display rules. The controller reads the derived timeline for replay, matches pictures by send time, and numbers nonqueued user messages for rewind. Shortening the foreground items can leave a visible message whose cut point no longer exists. Rewind events change the displayed history while earlier source entries can remain in the journal. Title and suggestion generators select text from this human-facing history. SRC-1 `src/freehand/control.py`, `src/freehand/session.py`, `src/freehand/runtime/agent.py`, `src/freehand/suggestions.py`.

> entry["n"] = asked               # which of the person's messages this is: what a rewind names
> --- `src/freehand/control.py`

#### MEM-OBJ-calltrace

Label: Call trace

Distinct from [RT-OBJ-transcript](runtime.md#rt-obj-transcript). A separate directory holds deduplicated JSON blobs and an append-only request/outcome/edit index. Hashes, preserved-prefix lengths, request frames and cache-point indices let the trace reader reconstruct a selected request. Returned values and edit deltas are raw operational evidence. The CLI can show or export a reconstructed request and verify its recorded hash. This checks local reconstruction, not server receipt, activation or model accuracy. The normal prompt loader does not inject trace history. The directory's location outside the session does not itself enforce access isolation from the agent's bash process. SRC-1 `src/freehand/runtime/calltrace.py`, `src/freehand/cli.py`, `src/freehand/runtime/agent.py`.

> frame[rec["key"]] = mark_cache_points([self.blobs[h] for h in rec["list"]], rec.get("cache_points"))
> --- `src/freehand/runtime/calltrace.py`

#### MEM-OBJ-snapshots

Label: Workspace snapshots

Distinct from [RT-OBJ-transcript](runtime.md#rt-obj-transcript) and the executing route [RT-RTE-command-execution](runtime.md#rt-rte-command-execution). A per-session JSON index identifies workspace checkpoints. Git objects store covered file contents in a repository keyed by resolved working directory, with a session-local repository supported for older sessions. An interactive checkpoint can run automatically before work. A person chooses a diff, file restore, undo or rewind. A successful restore changes the files that subsequent commands can read. A snapshot neither selects model messages nor guarantees coverage of ignored or oversized new files. A separate message record associates a turn with an item count and checkpoint. The controller can refuse restoration after intervening changes. SRC-1 `src/freehand/snapshots.py`, `src/freehand/control.py`.

> self.git_dir = own if (own / "HEAD").exists() else store_for(workdir)
> --- `src/freehand/snapshots.py`

### Routes

#### MEM-RTE-session-branch

Label: Session branch

Distinct from [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn). The user selects a session or reply. The terminal/CLI fork helper or controller copies selected conversation state into a new session. The branch has its own editable transcript. Both copy paths carry the parent's pending-edit flag in metadata and omit the parent's last-good file. The branch agent loads that flag before its first save. A clear flag lets the save create a local recovery copy. A set flag skips creation, leaving a recognized rejection without this rollback target until a later eligible save. The parent and branch ordinarily share the same working directory. SRC-1 `src/freehand/session.py`, `src/freehand/control.py`, `src/freehand/cli.py`, `src/freehand/runtime/agent.py`. [MEM-OBJ-last-good](#mem-obj-last-good).

- Immediate return: New session directory or its identifier.
- Later read-back: Opening the branch loads its saved items. The interface replays the copied journal with a rewind marker for an earlier branch point.
- Delegated visibility: A branch provider receives the converted items on a subsequent request. No separate child-agent result is merged back into the parent.
- Selection predicate: Whole current conversation or prefix through the requested reply. For an earlier reply the controller must locate the following user message in the current transcript.
- Invalidation or expiry: A context edit can remove the boundary needed for the cut. Later branch edits change the branch independently. Deletion or trashing changes its availability.
- Activation or effect: The copied history can guide a new invocation. Effects previously made in the working directory remain available to both sessions.
- Evidence limits: The copy list includes images, config, prompt, snapshot references and journal. It does not duplicate every file an old transcript path might name. No successful fork or later model choice was observed.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> meta = {**self.agent.meta, "status": "idle", "finish_summary": None}
> --- `src/freehand/control.py`

> self.edited_pending = bool(self.meta.get("transcript_edit_pending"))
> --- `src/freehand/runtime/agent.py`

> if self.edited_pending and exc.rejects_transcript_edit() and last_good.is_file():
> --- `src/freehand/runtime/agent.py`

> copy.items = list(items)
> --- `src/freehand/session.py`

#### MEM-RTE-project-instructions

Label: Project instruction authoring

The built-in init command connects the write capability of [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) to the later consumer in [RT-BAP-session-instructions](runtime.md#rt-bap-session-instructions). A person requests creation or improvement of repository instructions. The expanded task asks the model to inspect the repository and author a short root AGENTS.md. File-based commands or a skill of the same name can shadow the built-in. The model determines contents and whether to issue a write. Successful shell I/O can adopt a draft without a second human vote. A person can edit or remove the file or decline project trust. There is no supplied reference answer for project conventions. SRC-1 `src/freehand/usercommands.py`, `src/freehand/session.py`, `src/freehand/cli.py`.

- Immediate return: Expanded user message to the ordinary coding loop and its eventual reply.
- Later read-back: In a later trusted project start, discovery reads matching instruction files into the initial user message, clipping each to the configured function limit.
- Delegated visibility: Foreground model receives text and a file path. Actual follow-through depends on interpretation.
- Selection predicate: Built-in init resolves for the request. Later project eligibility and working-directory ancestry select files.
- Invalidation or expiry: File replacement or removal and changed trust affect a future load. Already copied text can survive in an existing session.
- Activation or effect: A durable instruction change is afforded. The implementation wires discovery and delivery of eligible existing files.
- Evidence limits: The request establishes neither an actual write nor factual accuracy, human approval of individual rules or improved future work.
- implementation conclusion status: afforded
- operation conclusion status: uninspected

> "Look through this repository and write an AGENTS.md at its root for coding agents that work here: "
> --- `src/freehand/usercommands.py`

#### MEM-RTE-suggest-message

Label: Suggest next message

Distinct from [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn). The enabled service selects recent displayed dialogue for an isolated prediction on an eligible completed turn. On a compatible provider the predictor proposes text, code checks response completion and format, and the person decides whether to use it. No expected next message is supplied to the check. SRC-1 `src/freehand/suggestions.py`, `src/freehand/control.py`, `src/freehand/web/suggestions.js`, `src/freehand/runtime/providers.py`.

- Immediate return: Pending or saved turn state. If Copilot rejects the cap and the turn is still current and uncancelled, the worker saves and publishes `failed` with empty text.
- Later read-back: Persisted proposal and status can be read on reload. Acceptance copies the text to the composer. Only a separate send admits it to foreground dialogue.
- Delegated visibility: The temporary agent prepares a tool-free request containing selected user/assistant text and a 512-token output cap. Copilot rejects the cap before SDK dispatch. The selected text stays local and this attempt yields no draft. Raw tool and reasoning entries have no selected role, though quoted material can occur within selected prose.
- Selection predicate: Current eligible turn, one attempt per turn, last eight matching entries, last 3,000 characters each, oldest entries dropped until serialized text fits 10,000 characters.
- Invalidation or expiry: Cancellation clears text and consumes the attempt. A stale completion is discarded. A pending attempt found on restart is treated as cancelled.
- Activation or effect: Up to 160 characters of single-line model text may become a user-editable draft. Sending or reliance was unobserved.
- Evidence limits: Field and budget filters cannot determine the provenance or sensitivity of every word in user and assistant messages.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> while recent and len(json.dumps(recent, ensure_ascii=False)) > MAX_CONTEXT_CHARS:
>     recent.pop(0)
> --- `src/freehand/suggestions.py`

### Claims

none declared in this member

### Evidenced absences

none declared in this member

### Behavioral-authority paths

none declared in this member

## Annotations

#### On [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary)

Code initiates this trace-fed transformation. The configured default reserves 16,384 tokens and aims to keep 20,000 recent tokens when enabled. It can reuse a measured token baseline only when both the retained prefix and request identity still match. Otherwise it estimates. The cut preserves tool pairing and avoids splitting an assistant output group. A split user turn can produce two prose sections. Tool output and old dialogue, including any earlier model or user edits, have mixed provenance. The isolated request contains serialized text, no declared tools and an output cap limited by the remaining window. Copilot rejects the cap before SDK dispatch. The selected history reaches no summarizing model on that path. The runtime records `compaction_failed` and leaves the original items in place. A threshold attempt allows the foreground turn to continue. Failed forced compaction on overflow ends the turn with `context_full`. Its errors stay outside the foreground context. On successful checks the loop persists the replacement, discards the temporary request and archives original items. The archive path is recorded in the compaction event. Shell access can afford inspection, while the next ordinary call automatically gets the summary and suffix. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/compaction.py`.

> tasks.append((prepared["prefix"], "", True))
> --- `src/freehand/runtime/agent.py`

#### On [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit)

The model can use a shell command to shorten individual results, substitute prose, reorder messages or add an image. The terminal's context editor gives a human direct content control. The same changed bytes cannot identify which author produced them. JSON shape, a changed hash, and later API acceptance test separate properties. The discarded prefix may survive in recorded blobs. The unsaved tail remains. Disk edits have no mandatory rationale field. A later model can interpret retained reasons only if the replacement or another delivered item contains them. SRC-1 `src/freehand/ui.py`, `src/freehand/runtime/agent.py`, `src/freehand/runtime/calltrace.py`.

#### On [RT-RTE-command-execution](runtime.md#rt-rte-command-execution)

Full shell output goes to a turn/call file. The result includes a bounded head/tail view with a full-output path when clipped. The ordinary character limit defaults to 40,000; for files over four million bytes the preliminary decode already omits the middle. The path in a message is text until a later shell operation opens it. A human-run command has separate sharing control, can queue output during a turn, and can add shared text between turns. User-configured pre-bash hook rejection can supply a reason in lieu of command output. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/control.py`, `src/freehand/hooks.py`.

> shown = truncate_middle(text, int(self.cfg.get("tool_output_max_chars") or 40000), str(outfile))
> --- `src/freehand/runtime/agent.py`

#### On [RT-BAP-session-instructions](runtime.md#rt-bap-session-instructions)

Session creation copies the shipped prompt with applicable client additions. Start or API switch loads that session copy. Initial user/project instruction text has a default 40,000-character limit per file and an explicit path for the remainder. Skill discovery selects one entry per name, reads metadata from the first 8,000 characters and limits descriptions to 500. A later project entry can shadow the user's. The body is available through a separate read by the model. A selected file-backed slash command instead expands its body after stripping frontmatter. A project's trust decision controls automatic inclusion; it does not attest contents or name their author. Personal files and project files may have been supplied or changed by people, tools or earlier model actions. SRC-1 `src/freehand/session.py`, `src/freehand/usercommands.py`, `src/freehand/runtime/agent.py`.

## Write side

The foreground model, a human editor, and the automatic summarizer can each change future input. Their admission controls are independent. Providers produce ordinary response items. Code appends supported items and paired results, can synthesize missing result errors after interruption, and excludes classifier-refused content from the foreground transcript while retaining diagnostic records. Errors identifying rejected images or reasoning can trigger removal, a harness note and a saved replacement. A separate harness reminder derives from consecutive silent replies or elapsed time while silent and can insert a fixed instruction into the next request. The counter resets with foreground text. These mechanisms alter future input without anyone approving the exact message. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/progress.py`. [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), [MEM-OBJ-reasoning-payload](#mem-obj-reasoning-payload).

A manual edit can preserve any selected history, an interpreted summary or nothing from the saved prefix. Automatic compaction instead requires a completed, tool-free, nonempty reply and a smaller estimated replacement, and checks for a concurrent transcript change before adoption. An eligible save creates a separate last-good recovery copy. A branch whose first save inherits a pending edit can lack that copy. The original compaction archive, last-good file, journal and request trace are different retained results. None certifies the meaning of the new prose. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/compaction.py`. [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary), [MEM-OBJ-summary](#mem-obj-summary).

A human can rewind conversation, files or both. Conversation rewind persists the truncated items, marks the journal and trims message records. Code-only rewind can leave a harness note for the next model call. Conversation-only rewind can leave later changes on disk and report that divergence. The return to the editor can include the removed message. User-initiated trash moves the session out of ordinary lists; workbench restore moves it back and purge removes its trash directory. CLI session removal separately removes the sibling trace directory. The workbench purge branch only deletes the named trash directory. Shared workspace checkpoints and prior exports have independent lifetimes. SRC-1 `src/freehand/control.py`, `src/freehand/session.py`, `src/freehand/cli.py`, `src/freehand/workbench.py`, `src/freehand/snapshots.py`. [MEM-OBJ-snapshots](#mem-obj-snapshots), [MEM-OBJ-journal](#mem-obj-journal), [MEM-OBJ-calltrace](#mem-obj-calltrace).

## Read-back

**Automatic foreground supply.** Resume loads the saved list. Code pushes the selected instruction files at startup and the adopted summary or edited history on subsequent calls. Selection of a session by ID retrieves that session, without a content search across sessions. A recognized provider rejection can cause a rollback, synthetic error, or removal of invalid items. Provider cache breakpoints use earlier request ends as access metadata. A cache hint cannot establish what the provider retained. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/runtime/providers.py`, `src/freehand/session.py`. [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary).

**Requested access.** A model can request file contents through bash, including an advertised skill or the missing middle of command output. Its request selects a path and possibly a range. A person selects a session, journal timeline, rewind point, diff, or numbered trace request. Hash verification establishes that the local reader regenerated the recorded request bytes. A CLI diagnostic separately sends a returned encrypted reasoning item, first answer and follow-up question to Responses. Its test checks that the second response completes. It does not grade the answer or demonstrate dependence on the opaque item. SRC-1 `src/freehand/cli.py`, `src/freehand/runtime/calltrace.py`, `src/freehand/control.py`, `src/freehand/runtime/agent.py`. [MEM-OBJ-calltrace](#mem-obj-calltrace), [MEM-OBJ-reasoning-payload](#mem-obj-reasoning-payload), [RT-RTE-command-execution](runtime.md#rt-rte-command-execution).

**Isolated calls.** A successfully admitted summary enters the foreground transcript. A title and suggested question take different paths. On Copilot, the two capped helpers (summary and suggestion) stop before inference and produce neither derived text. Auto-title selects the first nonqueued user entry and first assistant text from the timeline, clips them to 2,000 and 1,000 characters, and uses a temporary session. Successful cleaning, no tool calls, and a second check for an existing human title allow the new name into session metadata for display and navigation. The suggestion has its own saved state and human admission step. For compatible foreground requests the Copilot provider imports supported event history for a single SDK step and returns the reply or calls to FreeHand. These temporary contexts expose selected values. A path or summary in a later message cannot itself dereference removed material. SRC-1 `src/freehand/session.py`, `src/freehand/suggestions.py`, `src/freehand/copilot_bridge.py`, `src/freehand/runtime/compaction.py`. [MEM-RTE-suggest-message](#mem-rte-suggest-message), [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn).

## Integration issues

- The runtime describes forks as copying snapshots. For current stores this includes the session index, with Git objects already shared by workdir. The older session-local repository is copied when present. Both branch paths can inherit a pending edit without a recovery file. The copy lists also omit the original output directory, so an inherited path can still depend on the source session. SRC-1 `src/freehand/session.py`, `src/freehand/control.py`, `src/freehand/snapshots.py`. [MEM-RTE-session-branch](#mem-rte-session-branch), [MEM-OBJ-snapshots](#mem-obj-snapshots), [RT-RTE-command-execution](runtime.md#rt-rte-command-execution).
- Copilot refuses the output caps for compaction and suggestions before dispatch. The selected history therefore cannot reach either helper model on this provider. The supplied runtime account includes this limit. SRC-1 `src/freehand/runtime/providers.py`, `src/freehand/runtime/agent.py`, `src/freehand/suggestions.py`. [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary), [MEM-OBJ-summary](#mem-obj-summary), [MEM-RTE-suggest-message](#mem-rte-suggest-message).
- The shipped prompt says an edited version is sent next. The supplied runtime already qualifies that claim. Projection, unsupported parts, request overrides and rejection matter. The CLI reasoning check cannot resolve how provider-side inference uses a replayed payload. SRC-1 `src/freehand/prompt.md`, `src/freehand/runtime/providers.py`, `src/freehand/cli.py`. [RT-CLM-context-management](runtime.md#rt-clm-context-management), [MEM-OBJ-reasoning-payload](#mem-obj-reasoning-payload), [MEM-OBJ-reasoning-summary](#mem-obj-reasoning-summary).
- Trace storage is described as outside the model's view. Ordinary foreground delivery excludes it, but the CLI has a real reader and effective filesystem access depends on deployment. No enforced access barrier or observed retrieval follows from the directory layout. SRC-1 `src/freehand/runtime/calltrace.py`, `src/freehand/cli.py`. [MEM-OBJ-calltrace](#mem-obj-calltrace), [RT-RTE-command-execution](runtime.md#rt-rte-command-execution).
- The author of an arbitrary file edit, fidelity of generated summaries, original provenance of installed project material, actual human acceptance of suggestions and external service retention remain unresolved. These limit attribution, activation and benefit. No new declaration is a proposed duplicate of a supplied record. SRC-1 `src/freehand/runtime/agent.py`, `src/freehand/session.py`, `src/freehand/suggestions.py`, `src/freehand/copilot_bridge.py`. [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [MEM-OBJ-summary](#mem-obj-summary), [RT-BAP-session-instructions](runtime.md#rt-bap-session-instructions), [MEM-RTE-suggest-message](#mem-rte-suggest-message), [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn).

## Limitations and checks

Source reads used the registered Git commit `ddfc641a3c62e972b70ceefa6d6d584ab5460648`; the prepared method checkout resolved to `ceceb140024e08a32571d7dfbe52ce07b564707d`. The implementation establishes local admission, delivery and recovery paths. It cannot establish provider-internal state, which options a deployment exercised, retained rationale in a particular generated summary, or a gain in coding performance. Deterministic memory-member validation passed.
