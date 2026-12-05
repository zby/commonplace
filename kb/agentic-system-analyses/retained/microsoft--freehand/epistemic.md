---
type: agentic-system-analyses/types/agentic-system-epistemic-report.md
description: "Which FreeHand results can guide the next model call, stop a task or support a claim about provider compatibility?"
run-id: AAS-2026-12-05-freehand-10ee08ec852a-01
reviewed-boundary: "ddfc641a3c62e972b70ceefa6d6d584ab5460648"
---

# FreeHand epistemic report

## Source-and-claim boundary

FreeHand controls what evidence reaches its coding model and when a reply ends the turn. The question is what its checks license a later consumer to believe or do. Scope and frozen evidence are in the [Source register](boundary.md#source-register). The supplied runtime traces the clients and adapters. Direct reads below also cover diagnostics outside the ordinary coding loop. No per-trial benchmark data, deployment trace, external task oracle or provider weights were supplied. They respectively limit reproduction, activation, task-level grading and attribution to parameter change.

| Entry point or operation | Source path (SRC-1) | Inspection and coverage |
| --- | --- | --- |
| Headless, interactive, resume, web/desktop and Harbor | `src/freehand/cli.py` | Direct CLI dispatch, supplied client/adapter trace: [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) |
| Shell, configured hooks, CLI MCP tools/call | `src/freehand/hooks.py` | Direct. [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) covers policy veto, command output and remote execution. External hook and tool criteria depend on configuration. |
| Edit, repair, refusal, status, reminders, optional compact | `src/freehand/runtime/agent.py` | Direct. [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [EPI-RTE-response-refusal](#epi-rte-response-refusal), [EPI-RTE-session-meter](#epi-rte-session-meter), [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary). The optional silence counter starts fresh each user turn. Each emitted reminder is saved in the transcript and can guide later requests, including after resume. SRC-1 `src/freehand/runtime/progress.py`. |
| Provider projections, fork, rewind, shell sharing, title | `src/freehand/control.py` | Supplied runtime account, [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) and [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit). Undo can change covered files. Fork can keep evidence after the shared workspace changes. |
| Predict next message (Copilot rejects the capped request locally) | `src/freehand/suggestions.py` | Direct, [EPI-RTE-next-message](#epi-rte-next-message) |
| check, doctor, gc, stats | `src/freehand/cli.py` | Direct, [EPI-RTE-provider-check](#epi-rte-provider-check), [EPI-RTE-offline-doctor](#epi-rte-offline-doctor), [EPI-RTE-output-cleanup](#epi-rte-output-cleanup), [EPI-RTE-usage-report](#epi-rte-usage-report) |
| Nightly CI and scripted tests | `.github/workflows/nightly-live.yml` | Direct nightly consumer, [EPI-RTE-provider-check](#epi-rte-provider-check). Scripted tests covered by boundary as definitions. No pass results supplied. |
| External benchmark comparison | `README.md` | Direct, [EPI-CLM-benchmark-results](#epi-clm-benchmark-results). Harbor stages a harness. External scoring and the referenced paper lie outside this source. |
| Other maintenance and presentation | `src/freehand/cli.py` | Account management, installation, export, metadata and workbench operations were not individually evaluated for semantic fidelity. No complete negative across every client operation follows. |

## Epistemic-object inventory

| Object ID | Candidate content | Role | Evidence | Limit |
| --- | --- | --- | --- | --- |
| [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | Request, project text, images and model assertions in ordered items | Input and reply history | SRC-1 `src/freehand/runtime/agent.py` | Authorship and truth vary by item. Opaque reasoning content: not determinable. |
| [EPI-OBJ-tool-output](#epi-obj-tool-output) | What the process printed and how it exited | Tool evidence | SRC-1 `src/freehand/runtime/agent.py` | Text can itself make false assertions. |
| [EPI-OBJ-summary](#epi-obj-summary) | What happened and what remains | Replacement history | SRC-1 `src/freehand/runtime/compaction.py` | Summary may omit qualifications or introduce a claim. |
| [EPI-OBJ-session-usage](#epi-obj-session-usage) | Accumulated token counts and priced or reported cost | Meter and stop input | SRC-1 `src/freehand/runtime/agent.py` | Price assumption and provider usage may differ from invoice. |
| [EPI-OBJ-check-result](#epi-obj-check-result) | Which probe predicates held | Diagnostic result | SRC-1 `src/freehand/cli.py` | Local predicates differ by provider. |
| [EPI-OBJ-next-message](#epi-obj-next-message) | Predicted next utterance | Optional composer suggestion | SRC-1 `src/freehand/suggestions.py` | Future user intent is unknown. |
| [RT-CMP-model](runtime.md#rt-cmp-model) | not determinable | Inference | SRC-1 `src/freehand/runtime/agent.py` | External parameters and internal evaluation uninspected. |
| [RT-BAP-session-instructions](runtime.md#rt-bap-session-instructions) | Instructions, possibly factual project material | Guidance | SRC-1 `src/freehand/session.py` | Trust gates supply. Model interpretation controls compliance. |

## Authority-route ledger

| Route ID | Route function | Architectural status | Object/candidate ID | Content/update relation | Transition or check target | Evaluator/condition and domain | Activation and timing | Possible or observed result | Implemented force | Epistemic authority and scope | Operational authority | Behavioral-authority path | Evidence | Claim IDs | Mismatch marker | Gap/limit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) | content transformation | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | truth-apt transformation: acquisition/import | Task facts | Caller or trusted project source | Startup or submit | Provider-native user item | advisory | Source warrant unknown | Supply context | Model via request, current turn | SRC-1 `src/freehand/runtime/agent.py` | none | none | May include imperatives |
| [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) | content transformation | implemented | [EPI-OBJ-tool-output](#epi-obj-tool-output) | truth-apt transformation: acquisition/import | Command or MCP result | Process output and exit, remote isError if applicable | After command | Bounded text with exit or timeout | advisory | Source warrant unknown, clipping degrades completeness | Inform another action | Model via tool result, current or resumed session | SRC-1 `src/freehand/runtime/agent.py` | none | none | Partial write can precede failure |
| [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) | check/evidence production | implemented | [EPI-OBJ-tool-output](#epi-obj-tool-output) | no content change | Property a task-specific test asserts | Selected command, fixture and expected value if present | Only when invoked | Diagnostic or exit status | advisory | Within that check's actual inputs and oracle | Model may revise or rerun | Tool result to model, later step | SRC-1 `src/freehand/runtime/agent.py` | none | none | No uniform oracle or required use |
| [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) | operational admission/selection/consumption | implemented | [EPI-OBJ-tool-output](#epi-obj-tool-output) | no content change | Proposed bash action | Configured pre-hook plus argument checks | Before model shell dispatch | Permit or block | enforcing | Predicate of configured policy | Launch or return refusal | Dispatcher via callback, single call | SRC-1 `src/freehand/hooks.py` | none | none | Other hooks do not veto. Human chooses policy. |
| [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) | content transformation | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | truth-apt transformation: indeterminate | Model reply | Provider inference over projected history | On generation | Candidate answer | advisory | Unknown until premises and actual answer can be compared | Expose answer | User via client, turn | SRC-1 `src/freehand/runtime/agent.py` | none | none | Could repeat evidence, derive or conjecture |
| [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) | operational admission/selection/consumption | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | no content change | End of coding turn | Loop examines calls, status and text | After response | Done/replied or continue | enforcing | Completion of interaction only | Return or call again | Client via run status, this turn | SRC-1 `src/freehand/runtime/agent.py` | none | none | No evidence-consuming correctness vote |
| [EPI-RTE-response-refusal](#epi-rte-response-refusal) | disposition/acceptance | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | no content change | Classifier-stopped response | Provider signal or refusal part detected by local code | Before digest | Stop and discard | enforcing | Signal about this response | Withhold generated text and calls | Turn loop via stopped_refusal, this response | SRC-1 `src/freehand/runtime/agent.py` | none | none | Classifier criteria opaque |
| [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit) | check/evidence production | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | no content change | Edited transcript | Local parse/list/dictionary checks | Hash changes | Readable list or diagnostic | enforcing | Local shape | Keep old items or permit replacement | Loader via parse, this reload | SRC-1 `src/freehand/runtime/agent.py` | [RT-CLM-context-management](runtime.md#rt-clm-context-management) | none | No factual check |
| [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit) | operational admission/selection/consumption | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | truth-apt transformation: indeterminate | Edited prefix | File writer supplies content, loader adds live tail | After valid edit | Revised list | permissive | Unknown fidelity | Change next input | Adapter via session items, until revised | SRC-1 `src/freehand/runtime/agent.py` | [RT-CLM-context-management](runtime.md#rt-clm-context-management) | none | Without before/after content cannot classify meaning |
| [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit) | lineage/freshness/recovery | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | no content change | Provider compatibility | Recognized errors with pending edit and saved baseline | Failed request after priority branches | Restore saved items and diagnostic | enforcing | Recovery from recognized rejection | Retry with replacement | Model via adapter, next request | SRC-1 `src/freehand/runtime/agent.py` | none | none | The boundary's “last accepted copy” is a local save that may contain unsent items |
| [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit) | lineage/freshness/recovery | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | non-truth-apt policy/content update: repair request history | Missing result or rejected modality | Pair matcher or provider error classifier | Recovery or resume as applicable | Synthetic error result, removed images or removed reasoning | enforcing | Missing result or request incompatibility | Save modified input and retry where applicable | Provider via repaired items, subsequent calls | SRC-1 `src/freehand/runtime/agent.py` | none | none | Synthetic error cannot tell whether an interrupted command had effects |
| [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) | content transformation | implemented | [EPI-OBJ-summary](#epi-obj-summary) | truth-apt transformation: non-ampliative reshaping | Selected prefix | Serializer applies fixed role, text and clipping rules | Before summarization | Labeled text projection | enforcing | Only selected text and computed truncation count | Bound the prepared input | Summary model via prompt if the adapter accepts the request | SRC-1 `src/freehand/runtime/compaction.py` | [RT-CLM-context-management](runtime.md#rt-clm-context-management) | none | Can delete decisive evidence |
| [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) | operational admission/selection/consumption | implemented | [EPI-OBJ-summary](#epi-obj-summary) | no content change | Capped summary request | Copilot adapter rejects any positive output cap before SDK dispatch | Each prepared summary request sets a cap of at least 256 | Local HTTP 400, compaction_failed | enforcing | Adapter compatibility only | Keep original history. A threshold attempt allows continuation. Failed forced compaction on overflow ends the turn with context_full. | Loop via failed compaction, this attempt | SRC-1 `src/freehand/runtime/providers.py` | none | none | No summarizer receives this input on Copilot |
| [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) | content transformation | implemented | [EPI-OBJ-summary](#epi-obj-summary) | truth-apt transformation: indeterminate | Account of previous work | Model over projected history on providers accepting the capped request | Enabled threshold or overflow with sufficient space and successful dispatch | Summary prose | advisory | Unverified content | Propose replacement | Agent via reply, this compaction | SRC-1 `src/freehand/runtime/compaction.py` | [RT-CLM-context-management](runtime.md#rt-clm-context-management) | none | Actual pair needed to establish reshaping, entailment or conjecture |
| [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) | check/evidence production | implemented | [EPI-OBJ-summary](#epi-obj-summary) | no content change | Admissible context replacement | Response status, calls, refusal, nonempty text, estimated size and file hash | After generation on a compatible provider | Pass or fail | enforcing | Response and space criteria only | Authorize replacement or keep history | Compaction routine via predicates, this attempt | SRC-1 `src/freehand/runtime/agent.py` | [RT-CLM-context-management](runtime.md#rt-clm-context-management) | none | No comparison of claims with original |
| [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) | retention | implemented | [EPI-OBJ-summary](#epi-obj-summary) | no content change | Summary plus recent suffix | Code on successful checks of a generated summary | Before next foreground request | Original archived, replacement persisted | enforcing | Retention only | Set future working history | Agent via saved items, later calls or resume | SRC-1 `src/freehand/runtime/agent.py` | [RT-CLM-context-management](runtime.md#rt-clm-context-management) | none | Archive can be removed |
| [EPI-RTE-session-meter](#epi-rte-session-meter) | content transformation | implemented | [EPI-OBJ-session-usage](#epi-obj-session-usage) | truth-apt transformation: entailed derivation | Accounted cost | Arithmetic on reported counts and selected rates | After response | Updated cumulative cost | enforcing | Arithmetic conditional on inputs | Update meter | Loop via metadata, session | SRC-1 `src/freehand/runtime/agent.py` | none | none | Unpriced paths differ |
| [EPI-RTE-session-meter](#epi-rte-session-meter) | operational admission/selection/consumption | implemented | [EPI-OBJ-session-usage](#epi-obj-session-usage) | no content change | Cost budget | Compare recorded cost with configured limit | Loop checkpoints | Continue or stop | enforcing | Accounting threshold only | Prevent next request | Loop via metadata, invocation | SRC-1 `src/freehand/runtime/agent.py` | none | none | External bill unverified |
| [EPI-RTE-provider-check](#epi-rte-provider-check) | check/evidence production | implemented | [EPI-OBJ-check-result](#epi-obj-check-result) | truth-apt transformation: entailed derivation | Configured provider smoke predicates | CLI compares events, metadata and tool-result substring | Bounded probe run | Per-check booleans | advisory | Recorded indicators for this probe | Feed aggregate result | CLI via report, single probe | SRC-1 `src/freehand/cli.py` | none | none | Task answer not compared |
| [EPI-RTE-provider-check](#epi-rte-provider-check) | disposition/acceptance | implemented | [EPI-OBJ-check-result](#epi-obj-check-result) | no content change | Smoke verdict | CLI combines reported predicates and agent exit | End of check | Exit zero or one | enforcing | Pass against configured probe criteria | Signal invocation success or failure | Operator or nightly job via exit, this service check | SRC-1 `src/freehand/cli.py` | none | none | No automatic change of deployed model |
| [EPI-RTE-offline-doctor](#epi-rte-offline-doctor) | check/evidence production | implemented | [EPI-OBJ-check-result](#epi-obj-check-result) | truth-apt transformation: entailed derivation | Local environment | Offline path, settings and mode predicates | doctor invocation | Pass, warn or fail | advisory | Local conditions at inspection | Inform operator | CLI rows, this invocation | SRC-1 `src/freehand/cli.py` | none | none | Credentials presence cannot prove endpoint service |
| [EPI-RTE-offline-doctor](#epi-rte-offline-doctor) | disposition/acceptance | implemented | [EPI-OBJ-check-result](#epi-obj-check-result) | no content change | Offline verdict | Any false row clears ok | After checks | Exit zero or one | enforcing | Failure of tested requirements | Set command exit | Caller via exit, current invocation | SRC-1 `src/freehand/cli.py` | none | none | Warnings alone permit success |
| [EPI-RTE-output-cleanup](#epi-rte-output-cleanup) | lineage/freshness/recovery | implemented | [EPI-OBJ-tool-output](#epi-obj-tool-output) | no content change | Availability of original tool evidence | Age, ownership and dry-run rules | Explicit gc | Remove or list candidates | enforcing | Age-based expiry only | Retrieval of full output or archive can become impossible | Later reader via filesystem, after removal | SRC-1 `src/freehand/cli.py` | none | none | Independent copies may survive |
| [EPI-RTE-usage-report](#epi-rte-usage-report) | content transformation | implemented | [EPI-OBJ-session-usage](#epi-obj-session-usage) | truth-apt transformation: entailed derivation | Local usage totals | Log selection, tool-specific deduplication and summation | stats command | Grouped report | advisory | Totals over selected records | Show operator calculated usage | CLI text, current report | SRC-1 `src/freehand/stats.py` | none | none | Sessions selected by recency can contain older calls |
| [EPI-RTE-next-message](#epi-rte-next-message) | operational admission/selection/consumption | implemented | [EPI-OBJ-next-message](#epi-obj-next-message) | no content change | 512-token helper request | Copilot adapter rejects the output cap before SDK dispatch | When the prepared request reaches the adapter | Local HTTP 400 | enforcing | Adapter compatibility only | No prediction. Worker records failed with empty text if still current and uncancelled. | Suggestion worker via exception, this turn | SRC-1 `src/freehand/runtime/providers.py` | none | none | No candidate reaches the composer on this path |
| [EPI-RTE-next-message](#epi-rte-next-message) | content transformation | implemented | [EPI-OBJ-next-message](#epi-obj-next-message) | truth-apt transformation: ampliative conjecture | What person will type | Model on a provider accepting the helper request predicts from selected dialogue | Optional idle request | Proposed utterance or empty | advisory | Past text does not entail a future choice | Offer draft | Composer via saved suggestion, one turn | SRC-1 `src/freehand/suggestions.py` | none | none | No outcome check against independently typed text |
| [EPI-RTE-next-message](#epi-rte-next-message) | disposition/acceptance | implemented | [EPI-OBJ-next-message](#epi-obj-next-message) | no content change | Prediction as displayable text | Completion, no calls, clean and current | After helper reply or request failure | Ready, empty, failed or cancelled | enforcing | Display eligibility | Store and publish eligible suggestion | UI via saved state, current turn | SRC-1 `src/freehand/suggestions.py` | none | none | Human separately inserts and sends |
| [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) | behavior/policy adaptation | implemented | [RT-OBJ-transcript](runtime.md#rt-obj-transcript) | non-truth-apt policy/content update: request a progress update | Silence during a user turn | Per-turn counter and timer when progress updates are enabled | Before an existing model call | Append and save reminder | advisory | Guidance on communicating progress | Prompt model to share findings or blockers | Model via provider-native note, on subsequent requests including resume while the note remains in projected history | SRC-1 `src/freehand/runtime/agent.py` | none | none | Model compliance unobserved |

> self.append_note(note)
> self.journal("progress_reminder", count=progress.sent)
> self.save_transcript()
> --- `src/freehand/runtime/agent.py`

## System-claim versus route comparison

| Claim | Claimed operation or warrant | Source and layer | Design support | Implemented routes | Observed run | Causal support and design limits | Supported conclusion | Mismatch/unknown |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| [RT-CLM-context-management](runtime.md#rt-clm-context-management) | Self-editing context improves focus and work | SRC-1 `src/freehand/prompt.md` doctrine/design | Model may revise its own transcript | [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) | None supplied | No isolated edit intervention | Editable input and optional summary are wired | Admission checks compatibility or size. Quality gain unknown. |
| [EPI-CLM-benchmark-results](#epi-clm-benchmark-results) | Better score and lower cost in eleven frontier-model settings, fastest mean time | SRC-1 `README.md` doctrine/design (authors’ benchmark claim) | Harbor stages comparable settings | [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) | No inspectable trials supplied | Authors report a same-machine/endpoint timing comparison across harnesses. Multiple mechanisms differ. | Published aggregate comparison, including reverse ranking for lower-tier models | Neither independent replication nor an effect of context editing follows. |
| [EPI-CLM-provider-compatibility](#epi-clm-provider-compatibility) | Check reports that bash ran and multi-turn status was accepted | SRC-1 `src/freehand/cli.py` implementation and diagnostic labels | Bounded task, prescribed marker | [EPI-RTE-provider-check](#epi-rte-provider-check) | None supplied | No intervention separating actual command from another source of the marker | Transcript and event predicates are checkable | Final answer and exact command unchecked. |

## Bounded conclusion

A completed coding turn gives its caller the model's answer. A selected shell test can supply stronger evidence when its fixture and expected result bear on the claim. FreeHand can act on that evidence, but its ordinary finish rule does not require the test or compare the answer with it. A refusal can stop the turn before any proposed action. See [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), [RT-RTE-command-execution](runtime.md#rt-rte-command-execution), [EPI-RTE-response-refusal](#epi-rte-response-refusal).

Specific propositions about the harness are decidable at narrower scopes. The meter computes a cost conditional on usage and price inputs. The smoke check accepts a particular probe against event, transcript and status criteria for signaling compatibility to the caller. The offline check can fail a local configuration on a file-mode predicate. None of these decisions grants lasting factual authority to a coding answer. See [EPI-RTE-session-meter](#epi-rte-session-meter), [EPI-RTE-provider-check](#epi-rte-provider-check), [EPI-RTE-offline-doctor](#epi-rte-offline-doctor).

For a concrete projection, take a Responses function output consisting of 2,000 copies of “a” followed by “FAIL”. The serializer emits the tool-result label, those 2,000 characters, a newline and the literal marker `[... 4 more characters truncated]`. The summarizer can infer that four characters were removed. It cannot recover which four from this projection alone. An admitted summary can therefore shape the next decision even if it loses the only failure signal. A retained native suffix, previous summary or separate file read can supply other evidence. Copilot rejects both the summary request and the next-message request before inference. On that provider neither local projection can produce model text for a later consumer. See [EPI-RTE-next-message](#epi-rte-next-message). See [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary) and [EPI-OBJ-summary](#epi-obj-summary).

Editing one's own input and receiving a meter provide a path for reflection on selected session state. The estimate can enforce a cost stop without model interpretation. The ability to revise context also permits later action to depend on retained experience. No supplied trace establishes improved future capacity, a successful revision of the harness's method, or subsequent behavior caused by such a revision. The model chooses commands autonomously within the runtime's gates. Whether it localized an explanatory theory, used that theory, attributed a failure to a particular premise or carried a criticism into a later round remains individually undetermined. Parameter change inside the provider is likewise uninspected. See [RT-RTE-transcript-edit](runtime.md#rt-rte-transcript-edit), [EPI-RTE-session-meter](#epi-rte-session-meter), [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), [RT-CMP-model](runtime.md#rt-cmp-model).

## Shared records

### Operative objects

#### EPI-OBJ-tool-output

Label: Tool output

Part of: [RT-OBJ-transcript](runtime.md#rt-obj-transcript)

The result item carries natural-language output plus a program-produced exit or timeout label. The original process bytes are also available in a session file until cleanup. Markers and replacements for invalid UTF-8 limit the fidelity of the model-visible text. SRC-1 `src/freehand/runtime/agent.py`.

> text = raw.decode("utf-8", errors="replace")
> --- `src/freehand/runtime/agent.py`

#### EPI-OBJ-summary

Label: Rolling summary

Part of: [RT-OBJ-transcript](runtime.md#rt-obj-transcript)

The summary text is a generated part of the persisted replacement, separate from the retained native suffix. On a provider accepting the capped request, its producer receives a projection. Copilot rejects the cap before inference, so this path cannot produce a replacement there. The concrete truncation above follows directly from the serializer. SRC-1 `src/freehand/runtime/compaction.py`.

> output = output[:2000] + f"\n[... {len(output) - 2000} more characters truncated]"
> --- `src/freehand/runtime/compaction.py`

#### EPI-OBJ-session-usage

Label: Session usage

Symbolic counters in session metadata supply costs and usage to reporting and to budget checks in [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn). They remain separate from the editable message list. SRC-1 `src/freehand/runtime/agent.py`.

> m["cost_usd"] = round(m["cost_usd"] + cost, 6)
> --- `src/freehand/runtime/agent.py`

#### EPI-OBJ-check-result

Label: Check result

CLI-local booleans and printed rows encode diagnostic outcomes. Unlike [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), a bounded smoke run has a predefined marker and protocol criteria. The separate offline doctor reports local configuration checks. SRC-1 `src/freehand/cli.py`.

> ok = ok and passed
> --- `src/freehand/cli.py`

#### EPI-OBJ-next-message

Label: Next message

Natural-language prediction in separate suggestion state, keyed by turn. Unlike [RT-OBJ-transcript](runtime.md#rt-obj-transcript), the suggestion is outside the foreground history until a person sends it. SRC-1 `src/freehand/suggestions.py`.

> result = {"turn": turn, "status": status, "text": reply}
> --- `src/freehand/suggestions.py`

### Routes

#### EPI-RTE-provider-check

Label: Provider check

This separate diagnostic invokes [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn) in a temporary directory. The caller starts the bounded experiment. Code supplies a file containing ok and a task prescribing a command. It selects provider-specific result items and tests a substring. A result containing freehand-check but missing ok passes that predicate. Stream counters, done status and multiple calls test other properties. The ChatGPT branch checks for developer items and an encrypted item accepted in a second completed request. Neither train-time answer is compared with an expected time. A non-ChatGPT model-list exception may skip the list check. The CLI and conditional nightly step consume the verdict. The nightly job skips an unconfigured secret. SRC-1 `.github/workflows/nightly-live.yml` SRC-1 `src/freehand/cli.py`.

- Immediate return: Rows and process exit.
- Later read-back: inapplicable — temporary probe directory is removed before reporting.
- Delegated visibility: Configured provider receives probe messages.
- Selection predicate: Explicit command or configured nightly service.
- Invalidation or expiry: A new invocation samples a new run.
- Activation or effect: Exit signals success only when aggregate checks and agent exit pass.
- Evidence limits: No execution, final-answer oracle or independent proof of exact command.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> report(any("freehand-check" in o for o in outputs), "function tool call (bash) accepted and executed")
> --- `src/freehand/cli.py`

> return 0 if ok and rc == 0 else 1
> --- `src/freehand/cli.py`

#### EPI-RTE-offline-doctor

Label: Offline doctor

Unlike [EPI-RTE-provider-check](#epi-rte-provider-check), this offline command measures shell availability, configuration and modes of existing private files. A missing git binary and high disk use produce warnings. A group-readable private file fails the mode predicate. The caller can act on the return status. SRC-1 `src/freehand/cli.py`.

- Immediate return: Printed rows and aggregate exit.
- Later read-back: inapplicable — command does not retain its verdict.
- Delegated visibility: inapplicable — local process evaluates the inspected fields.
- Selection predicate: Explicit doctor invocation.
- Invalidation or expiry: Measurements can change immediately after inspection.
- Activation or effect: False row fails command. Warnings leave aggregate unchanged.
- Evidence limits: Credential setup and reported file modes do not establish end-to-end security.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> safe = (mode & 0o077) == 0
> --- `src/freehand/cli.py`

#### EPI-RTE-session-meter

Label: Session meter

Part of: [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn)

Agent applies configured, built-in or cached prices to usage counts, otherwise uses numeric reported cost or adds zero and flags unknown cost. Status text can inform the model. A configured threshold gates continuation at loop checkpoints. SRC-1 `src/freehand/runtime/agent.py`.

- Immediate return: Accounted cost and status.
- Later read-back: Metadata reload, status display and future budget comparisons.
- Delegated visibility: Model can receive a status note when enabled.
- Selection predicate: Accounting after response, stop when running cost meets configured cap.
- Invalidation or expiry: Updated on later responses or changed configuration.
- Activation or effect: A reached cap ends the invocation.
- Evidence limits: No independent invoice or rate verification.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> return "stopped_max_cost", f"max_cost_usd={self.cfg.get('max_cost_usd')} reached"
> --- `src/freehand/runtime/agent.py:1693-1693`

#### EPI-RTE-usage-report

Label: Usage report

Separate from [EPI-RTE-session-meter](#epi-rte-session-meter), stats reads selected local metadata and other agents' logs. It selects whole sessions or files by update time, uses the last available cumulative Codex total, and deduplicates Claude assistant usage by message and request ID. Models without price data retain token counts. SRC-1 `src/freehand/stats.py`.

- Immediate return: Grouped text for the operator.
- Later read-back: Rereads local usage records on demand.
- Delegated visibility: inapplicable — no model request in aggregation.
- Selection predicate: Days cutoff, optional model grouping.
- Invalidation or expiry: Edits and deletion change the next report.
- Activation or effect: Displays totals and estimated costs.
- Evidence limits: Activity inside selected files may predate cutoff. No billing reconciliation.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> key = (msg.get("id"), ev.get("requestId"))
> --- `src/freehand/stats.py`

#### EPI-RTE-output-cleanup

Label: Output cleanup

Separate CLI maintenance can withdraw backing evidence referenced by [RT-RTE-command-execution](runtime.md#rt-rte-command-execution) or archived by [RT-RTE-rolling-summary](runtime.md#rt-rte-rolling-summary). gc selects old output directories by metadata or session mtime, stale snapshot repositories by missing workdir and age, and orphan traces by identity including restorable trash. Dry-run lists actions. Non-dry directory removal ignores errors, so printed freed bytes do not prove removal. SRC-1 `src/freehand/cli.py`.

- Immediate return: Action list and estimated size.
- Later read-back: A later file lookup may fail despite an earlier pointer or retained excerpt.
- Delegated visibility: inapplicable — removal is local.
- Selection predicate: Explicit gc, eligible objects, dry-run controls mutation.
- Invalidation or expiry: Subsequent copy or restoration would need an independent source.
- Activation or effect: Can remove backing files, including compaction archives.
- Evidence limits: No semantic rejection criterion or observed deletion.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> remove(out_dir, f"sessions/{entry.name}/log/outputs")
> --- `src/freehand/cli.py`

#### EPI-RTE-response-refusal

Label: Response refusal

Part of: [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn)

The provider signals refusal. Local code journals the reason and discarded block count before digest or execution. This disposition governs one response and carries no judgment about a task proposition. SRC-1 `src/freehand/runtime/agent.py`.

- Immediate return: Stopped status and reason.
- Later read-back: Journal and saved metadata record disposition. Refused output is excluded from foreground items.
- Delegated visibility: inapplicable — no response call is delegated after refusal.
- Selection predicate: Recognized refusal at response or message-part level.
- Invalidation or expiry: A later user turn is a distinct invocation.
- Activation or effect: Stops processing this response.
- Evidence limits: External classifier decision rule unknown.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> return "stopped_refusal", refused
> --- `src/freehand/runtime/agent.py`

#### EPI-RTE-next-message

Label: Next message

Separate from [RT-RTE-coding-turn](runtime.md#rt-rte-coding-turn), the suggestion worker selects up to eight recent public user/assistant text entries, each clipped to its trailing 3,000 characters, then drops oldest entries to fit the serialized budget. The worker requests 512 output tokens. Copilot rejects the cap locally before invoking the SDK. On adapters that accept the request, a predicted utterance goes through format and freshness checks. SRC-1 `src/freehand/runtime/providers.py`. For example, a quoted one-line reply loses its outer quotation marks, while a two-line reply becomes empty. No semantic reference answer guides display. A person chooses whether to insert, edit and send. SRC-1 `src/freehand/suggestions.py`.

- Immediate return: Status and candidate text for the composer. On Copilot rejection, the current uncancelled worker publishes failed with empty text.
- Later read-back: Saved state prevents repeating a request for the same turn.
- Delegated visibility: On accepting adapters, the helper model receives projected conversation without foreground tools. On Copilot, the projection stays local.
- Selection predicate: Optional request for current finished turn.
- Invalidation or expiry: Cancellation or a different turn can suppress stale output.
- Activation or effect: Only a ready suggestion from a successful helper call can enter the editor. Sending remains separate.
- Evidence limits: No observation of prediction accuracy or human use.
- implementation conclusion status: wired
- operation conclusion status: uninspected

> if not calls and response.get("status") == "completed":
>                     reply = clean(result)
> --- `src/freehand/suggestions.py`

### Claims

#### EPI-CLM-provider-compatibility

Label: Provider compatibility

The CLI describes its bounded run as checking streaming, bash, reasoning and status across requests. These diagnostic labels concern compatibility of the tested configuration. Unlike [RT-CLM-context-management](runtime.md#rt-clm-context-management), they make no claim of improved task performance. See [EPI-RTE-provider-check](#epi-rte-provider-check). SRC-1 `src/freehand/cli.py`.

> Live check of a provider or the ChatGPT sign-in: model list, then a tiny agent run that streams, calls bash,
>     carries reasoning and harness status messages across requests, and finishes.
> --- `src/freehand/cli.py`

#### EPI-CLM-benchmark-results

Label: Benchmark results

The repository authors compare whole harnesses and qualify their finding by model tier. This reported result differs from the proposed context-management mechanism in [RT-CLM-context-management](runtime.md#rt-clm-context-management). SRC-1 `README.md`.

> Across 11 settings (five benchmarks with GPT-6-astra, Claude Opus 5.5 and Gemini 4 Carbon), Freehand had the highest
> score and the lowest cost in every one, and the shortest mean time per task.
> --- `README.md`

> With lower-tier models the order reverses.
> --- `README.md`
