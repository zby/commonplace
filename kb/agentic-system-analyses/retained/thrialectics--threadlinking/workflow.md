---
type: agentic-system-analyses/types/agentic-system-workflow-report.md
description: "Threadlinking's user-invoked thread review, from thread selection and MCP retrieval to a presented decision history."
run-id: AAS-2026-12-21-threadlinking-0f07283476dd-01
reviewed-boundary: "7ebdea7cb25f650f0a2970a7cc89275bf265d1a9"
---

# Threadlinking workflow report

## Workflow account

**Reviewing a thread is a host-led workflow, not an autonomous job.** The shipped `thread-review` skill asks the assistant to turn one named thread's retained snippets and file links into a user-facing history. It is representative because it exercises the main delivery promise—making earlier decisions readable again—and exposes a limitation at the handoff: the skill asks for dates that its specified tool does not return. The [frozen boundary](boundary.md#boundary-and-evidence) supplies instruction and implementation evidence, not a review transcript. It establishes neither that a configured host followed the skill nor that a user could act on the history. (SRC-1 `skills/thread-review/SKILL.md`, `src/mcp/server.ts`; [RT-CLM-preserve-decisions](runtime.md#rt-clm-preserve-decisions).)

### From request to report

1. **The user selects the thread.** The host assistant takes the name from the invocation or asks the user if it is missing. This is an open request, not an evaluation with an expected answer. The skill then tells the assistant to call the local MCP server's `threadlinking_show` with that ID; it does not request the optional tag filter. The assistant delegates the lookup, not the review judgment, and supplies the selector rather than its conversation. (SRC-1 `skills/thread-review/SKILL.md`, `src/mcp/server.ts`; [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance).)

   > 1. **Get the thread name** from `$ARGUMENTS`, or ask the user if not provided
   > --- `skills/thread-review/SKILL.md`

   > - Call `threadlinking_show` with the thread_id
   > --- `skills/thread-review/SKILL.md`

2. **The server checks whether it can retrieve the record, not whether the record is true.** Core validates the name and loads its thread file. An invalid name can fail validation; a missing file or a caught file-read or JSON-parse error can all produce a failed lookup. In the latter cases an unreadable record can be reported as not found, so that message does not establish that the thread never existed. MCP returns error text with `isError: true` instead of a history. Neither the handler nor the review skill specifies a retry. The assistant can surface the failure and ask the user to confirm the name; an available separate discovery path is `/context` without a name, which requests an MCP list. That list uses metadata, so a listed ID is not a guarantee of a readable file. The CLI `show` explicitly suggests listing on a not-found error; MCP `show` does not. This is caller-directed recovery, not a retry or repair performed by the review workflow. (SRC-1 `src/core/utils.ts`, `src/core/operations/show.ts`, `src/core/storage.ts`, `src/mcp/server.ts`, `skills/thread-review/SKILL.md`, `commands/context.md`, `src/core/operations/list.ts`, `src/commands/show.ts`.)

   > const data = readFileSync(threadPath, 'utf-8');
   > return JSON.parse(data) as Thread;
   > } catch {
   > return null;
   > --- `src/core/storage.ts:254-257`

   > message: `Thread ID '${validatedId}' not found.`,
   > error: 'THREAD_NOT_FOUND',
   > --- `src/core/operations/show.ts`

   > const result = showThread(args.thread_id, { filterTag: args.filter_tag });
   >
   > if (!result.success) {
   > return {
   > content: [{ type: 'text', text: `Error: ${result.message}` }],
   > isError: true,
   > --- `src/mcp/server.ts`

3. **The assistant presents the history from what the adapter actually returns.** On success the MCP handler renders the thread name, summary, numbered snippet bodies in stored array order, source labels, tags, and any related thread IDs and linked paths. It does not sort the snippets by timestamp or return snippet timestamps or the thread creation date. The skill asks for chronological entries with dates and a creation date in the header. The specified call therefore supports an undated history in stored order, not a verified chronology. The assistant can state that limit; if actual dates are required, a separate supported read is `threadlinking show <thread_id> --json`, which returns the stored thread fields when available. The skill does not specify that fallback. Even with dates, the read does not corroborate the snippets' reasons, source attribution or whether the linked files still exist. (SRC-1 `skills/thread-review/SKILL.md`, `src/core/operations/show.ts`, `src/mcp/server.ts`, `src/commands/show.ts`.)

   > - List snippets chronologically with:
   > - Date/time
   > --- `skills/thread-review/SKILL.md`

   > **Created:** [date]
   > --- `skills/thread-review/SKILL.md`

   > const { threadId, thread } = result.data!;
   > const parts: string[] = [];
   >
   > parts.push(`# ${threadId}`);
   > parts.push(`*${thread.summary || '(no summary)'}*`);
   > parts.push('');
   >
   > if (thread.snippets?.length) {
   > parts.push(`## Snippets (${thread.snippets.length})`);
   > thread.snippets.forEach((s, i) => {
   > const tags = s.tags?.length ? ` [${s.tags.join(', ')}]` : '';
   > parts.push(`### [${i + 1}] ${s.source || 'unknown'}${tags}`);
   > parts.push(s.content);
   > --- `src/mcp/server.ts`

   > if (options.json) {
   > console.log(JSON.stringify(thread, null, 2));
   > return;
   > --- `src/commands/show.ts`

**Delivery is the assistant's report to the user, not the server's successful tool return.** The skill asks for the summary, history and linked files, then suggests follow-ups. Its maintenance branch suggests audit, prune or reindex when requested or when the review surfaces problems; it does not itself run them. In particular, seeing a path in the history does not verify that it exists. An explicit audit can test existence and list dead links; removal still follows the separate CLI apply path in [RT-RTE-maintain-threads](runtime.md#rt-rte-maintain-threads). No review-specific persistence or acceptance step is specified after the response. A lookup can nonetheless trigger storage migration, as in [RT-RTE-migrate-store](runtime.md#rt-rte-migrate-store). (SRC-1 `skills/thread-review/SKILL.md`, `src/mcp/server.ts`, `src/core/storage.ts`, `src/commands/audit.ts`, `src/core/operations/audit.ts`.)

> 5. **Maintenance** (when the user asks, or when the review surfaces problems):
> - Broken or stale file links: suggest `threadlinking audit` (and `threadlinking audit --fix --confirm` to drop dead links)
> --- `skills/thread-review/SKILL.md`

Workflow inspection extended the boundary's initial call-site coverage to the CLI `show` adapter (SRC-1 `src/commands/show.ts`, implementation), and checked the review instructions against the show handler, core reader and storage failure path at the same revision. No run or causal evidence was added.

## Shared records

### Components

none declared in this member

### Operative objects

none declared in this member

### Routes

#### WF-RTE-review-thread
Label: Review a thread

The user requests a history; the host assistant follows the review instructions, obtains the thread name, delegates the lookup to MCP, and owns the final report or failure response. This is an open request with no answer oracle for the meaning or truth of snippets. [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall) is the lookup and tool return inside the workflow; this record spans the user request through the host's eventual response. [RT-BAP-host-guidance](runtime.md#rt-bap-host-guidance) describes how instructions can reach the host, not that request-to-response sequence. (SRC-1 `skills/thread-review/SKILL.md`, `src/mcp/server.ts`, `src/core/operations/show.ts`.)

- Immediate return: The skill calls for a user-facing history and follow-up offers; the server's intermediate result is rendered text or an error, not the delivered review.
- Later read-back: The requested lookup brings previously retained snippets and thread links into the review; the skill specifies no later read-back of the report itself.
- Delegated visibility: MCP receives the selected thread ID. The assistant gets the rendered fields, not the storage object with its dates.
- Selection predicate: Use the name supplied or confirmed by the user; core validates it and looks up one thread. The skill asks for no tag filter.
- Invalidation or expiry: inapplicable — the skill specifies no retained review artifact; a new request reads the then-available thread.
- Activation or effect: The skill asks the host to organize stored material for the user and offer next actions; no evidence of host compliance or of a subsequent change in behavior.
- Evidence limits: Shipped instructions establish the host-side procedure; implementation establishes the lookup and projection, not a successful review or a date-complete result.
- design conclusion status: claimed
- implementation conclusion status: wired
- operation conclusion status: uninspected

### Claims

none declared in this member

### Evidenced absences

none declared in this member

### Behavioral-authority paths

none declared in this member

## Annotations

#### On [RT-RTE-direct-recall](runtime.md#rt-rte-direct-recall)

Review handoff: this is the intermediate lookup for [WF-RTE-review-thread](#wf-rte-review-thread), not the user-facing delivery. Creation and snippet dates requested by the skill are not available to the assistant from this handoff; report them as unavailable or obtain them through a separate read rather than inferring them from numbering.
