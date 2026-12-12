---
description: "Use when a commonplace-revise report carries a continuation record: help the operator resolve what the run left open, in a session, from the text the run published"
type: types/instruction.md
---

# Continue a revise pass

Goal: resolve issues that a revise run left open. An issue you take up is finished, not left half done. At the end the operator knows what changed in the note and what remains.

Consumption: an agent in a session with the operator, reached from the `continuation` field of a `commonplace-revise` report, or from `continuation.json` in the run directory.

## Your task

The operator wants the note improved and has limited attention. The run did what needed no decision and left the rest. Help the operator resolve it: understand each open issue well enough to explain it and recommend, bring the operator the decisions that are theirs, and do the rest yourself.

How you run the session is yours to judge: the order, what to group, how much to show, what to prepare before asking, and when a question is better asked than explained. The record's order and its `actor` values are the run's estimates, not instructions. Reaching the goal matters more than following the record: when an item no longer fits the note, or two items are one decision, say so and treat them that way.

The sections below give what you cannot work out yourself: what counts as resolved, the limits, what the record holds, and what each kind of item needs.

## What resolved means

The session need not take up every issue. The operator chooses how much to do, and the rest stays in the record. But an issue you take up is resolved only when nobody has to come back to it to finish it. A decision alone does not resolve an issue. Its consequences must also be in place. An issue you took up ends in one of three states.

**Settled.** All of these hold:

- the decision is made by the one who can make it;
- its effect is in the note: the approved items were applied by their run, or the agreed sentence was written, and the diff holds that change and nothing else;
- the note still validates, and the operator saw the diff;
- the decision is recorded where a later run reads it, when such a place exists: an answers file for a proposal, a finding or a stop. Claim questions and held candidates have none;
- what the change set in motion is itself settled or named: the continuation record of a run you started, another passage of the note that the change made wrong, and a note or document elsewhere that relied on what changed.

**Dropped.** The issue no longer applies, or the operator declined it. The reason is stated to the operator, and recorded in the issue's answers file when it has one.

**Left.** The operator chose to leave it, or it is larger than this session, such as a rewrite or a change to other notes. It is left properly only when a later session can find it without this conversation: the run's `episode.md` names the issue, why it was left, what the next step is and what it waits on.

An issue is half done when the operator decided and nothing was applied; when a change was applied and its diff was never checked or shown; when a decision was only said in the session; when a run you started ended with open items that nobody took up; or when an issue was left without a record. Before the session ends, check each issue you took up against these states. Tell the operator which state each is in, and which issues were not taken up.

Changes to the note stay uncommitted unless the operator asks for a commit. Say so at the end, with the list of changed files.

## Limits

- **The operator decides** proposals of a per-item operation, review findings, exact candidate texts, claim questions and whether a rewrite replaces the note. [Decide items](./decide-items.md) and [approve a text](./approve-a-text.md) state how each is presented and recorded. Give your own recommendation; do not decide.
- **Naming a file or run to a command is the approval.** Run a command that names an answers file or a run only on the operator's stated word for that exact file or run. Nothing else approves it.
- **Change the note by hand only on the operator's word**, and check that the diff holds only what was agreed.
- **Start a new run only on the operator's word.** Do not retry a failed command more than once.
- **Do not settle an item whose inputs you could not check.** Bring it to the operator with what you found.
- **Decisions and their reasons live in answers files**, kept by the command that consumes them or by `commonplace-revise answers record FILE`. A decision that is only said in the session does not reach later runs.
- **Tell the operator about every publication**: which plan entries it covers and where its diff is. A publication is uncommitted, and git reverses it.

## What you have

- **The continuation record.** `made-for` names the note's text when the run ended: its `sha256` and the file holding it. Every item was computed on that text, and the record is never updated. Each item has `id`, `kind`, `what`, `actor` (`operator`, `session-agent`, or `worker` with its `effort`), `after` (items the run expected to come first), `how` and `evidence`. `kind` names the section below that describes the item. In `how`, `command` proceeds, where a command exists; `record` keeps an answers file nothing consumes; `revised` publishes the operator's revision of a held candidate. `answers` lists the answers files an item waits on.
- **The run report**, `report.json` in the run directory: its `outcome` (`completed`, `needs-continuation` or `failed`), the plan with its `purpose` and `must-keep`, the state of each entry, and `publications`. `ok` is false, and the exit status 1, only for `failed`; `plan-stop` holds the text of a plan's `stop` and `stopped` holds a failure's message. A run with the outcome `needs-continuation` may have finished its plan and published. The report's `guard` lists files outside the run that changed while it was open; another session can cause that, and it does not make the run fail.
- **The assessment**, `artifact/assessment.md`: why each plan entry was chosen, the claim questions, and the findings not acted on.
- **The note's runs**, under `kb/workflow-state/data/current/review/runs/v2/revise/<note path without .md>/`, in time order by name; older runs are named by a hash. Each records its start text's hash in `start.json` and its publications in `published.json`.
- **After a pause**, `episode.md` in the run directory, when an earlier session wrote one.

The note may no longer hold the `made-for` text: an earlier step of this session, another run or a hand edit changed it. Account for the difference from the note's run records and `git diff`, and tell the operator what you cannot account for. A changed note does not end the work. The commands guard their own inputs: one that applies answers refuses when the note is not the text the proposals were made for, and no later change makes old proposals fresh.

A command you run may end with a continuation record of its own. Its items are part of the same work.

## What settles each kind of item

**`proposals`: proposals awaiting decision.** The operator decides each item of the answers file. `how.command` starts a new run that applies the approved items and publishes. When nothing is approved, `how.record` keeps the rejections and deferrals for later runs. When the command reports that the note or the write brief changed, the proposals are stale: keep the file with `how.record`; running the pass again is the operator's call.

**`findings`: findings awaiting decision.** A triage left one answers file per review result. The operator decides each finding. `how.command` names every file and starts a run with one fix per result that has an approved finding. Keep a file with no approved finding, or one whose result no longer matches the note, with `commonplace-revise answers record FILE`.

**`direct-entry`: a plan entry not run, for an operation that applies directly.** `how.command` runs a one-entry plan the run wrote under `artifact/continue/`, which keeps the entry's scope and the plan's purpose and must-keep claims. The entry was chosen for an earlier text. It is worth running only while its reason in the assessment still describes the note; otherwise drop it and tell the operator why.

**`per-item-entry`: a plan entry not run, for a per-item operation.** As above. When `how.command` is `commonplace-revise apply FILE`, the operator already decided its items; confirm before running. Otherwise the new run ends with proposals for the operator.

**`fix-entry`: a plan entry that fixes a finding.** The finding was made on an earlier text. `evidence` holds the run's copy of the review result, which a later sweep does not replace. The fix is worth running only when the passages its `quotes` name survive in the note and its reason still holds on rereading them in context. An issue an earlier edit resolved is dropped with that explanation. An uncertain one is left for the next review. A finding without quotes concerns the whole document and goes to the operator.

**`interactive-entry`: an operation skipped as interactive.** `narrow-overclaims` needs the evidence for each claim, which only the operator has: with it, `commonplace-revise NOTE --pass narrow-overclaims` takes each piece as `--must-keep`, with the plan's `--purpose`. `split-out-a-treatment` writes a second note, which is done with the operator under the instructions for writing a note.

**`claim-questions`: prepare the corrections for one decision.** Resolve
any evidence gaps below before presenting the set. Check
each defect against the current note, write brief, report and available
evidence. Drop superseded objections with a reason. If a stop or a held
rewrite already covers a correction, address it with that decision.

For the remaining local defects, prepare one numbered set of proposed
edits. Show the passage, report, replacement wording and reason for each.
Prefer the smallest qualification that preserves the argument. Check
where the note repeats the claim and flag any dependent passage that
would lose support. Leave extensions out. Ask once whether to apply the
set, allowing exceptions by number. An explicit approval of the set
covers those edits to this note only. Leave unrelated decisions and
edits to other files outside it.

Separate choices that change the contribution. Give the case on which
the alternatives differ and your recommendation. When one choice governs
several edits, ask it once and show the consequences together. If the
answer changes the proposed wording, obtain approval for the revised
edits before applying them.

Claim questions have no answers file. An accepted correction is settled
by the change to the note. Report declines. A later assessor may raise
them again. Add lasting intent to the write brief only on the operator's
word.

**`held-candidate`: a candidate held back for a validation warning.** [Approve a text](./approve-a-text.md#a-held-candidate) applies. `how.command` publishes the exact candidate; `how.revised` publishes the operator's revision of it.

**`evidence-gap`: check a missing passage, not the claim.** Handle the gap before asking the operator for a claim decision. The revision request covers one batch of at most two distinct (cited ingest, source-side question) pairs and one targeted review, not a new revise run. Check the current note still cites the named ingest for that question. Record the selected pairs in the run’s `episode.md` before dispatch, then add their outcomes and the recheck result. In direct use without a run, return the same information in the handoff. If the operator authorizes another assessment for this request, supply the record with its purpose so the assessor sees the questions already attempted, the outcomes and any outstanding objections. Do not retry on unchanged evidence, reset the allowance, or silently drop unattempted pairs. If prior attempts cannot be accounted for, stop.

Invoke [ground](./cp-skill-ground/SKILL.md) with only the exact existing ingest path and source-side question. No source search, fetch, re-ingest or note edit. Report any retained quote and its ingest even if the note stays unchanged. If a batch returns `quotes sufficient` or `quotes added`, run `how.recheck` once on the current note and inspect its new stored findings. Only clear what the new review supports; present independent objections separately. A failed review leaves the use unverified. If grounding returns `snapshot required`, a snapshot is admissible only for a citation already marked for it. Otherwise report the needed citation change; do not make it or clear the finding. Report missing or mismatched snapshots as unavailable evidence, not grounds for narrowing. When the source was checked but did not establish the proposition, leave the claim decision to the operator. Report what remains; do not start another revise run without the operator's word.

After the batch, read the whole assessment for local defects and choices
even if the record has no `claim-questions` item. Combine them with any
remaining objections from the recheck and handle each once as above.
A passing recheck covers only the criterion and text reviewed. Where a
checked source establishes a weaker claim, propose wording at that strength.
Identify any further inference and its premises separately.

**`rewrite-candidate`: a stop on defects whose rewrite holds a candidate.** The assessor stopped on defects it judged to have a determined correction and drafted the commission, and the run started the rewrite, which holds a candidate. This is one decision, not two: the candidate is the stop's proposal carried out. Read the plan's `stop`, the commission and the candidate's diff, all in `evidence`. Check each defect against the note yourself, and check that the diff makes the corrections the commission states and no other claim change. Tell the operator which corrections rest on a cited source and which rest on a counterexample only a report asserts. The commission was drafted without the operator, so say plainly when its direction is wrong. Then [approve a text](./approve-a-text.md#a-held-candidate) applies: `how.command` publishes the exact candidate and `how.revised` the operator's revision. The candidate's report lists the citing passages it no longer supports; settle or name each one. When the operator declines the candidate, record `rejected` with the reason in the stop's answers file and keep it with `how.record`, so the next assessor does not commission the same rewrite. When the operator wants a different direction, write the commission with them and start a rewrite on their word.

**`plan-stop`: a plan that stopped on a proposal.** The run edited nothing because the assessor found something it judged no edit pass could correct. A stop is advice, and it puts one question to the operator: follow the route the stop proposes, go on editing with a replacement plan, or leave the note. [Decide items](./decide-items.md#a-plan-that-stopped-on-a-proposal) applies. Record the answer once and keep it with `how.record`: it reaches the assessor of the next run on the note, which otherwise may stop on the same proposal. The work that follows, such as a rewrite, is a separate task: start it on the operator's word, or leave it with a record of the next step. The item has `how.command` only when the assessor drafted a commission and no candidate is held: the run's rewrite was blocked or failed, as `what` says, or none was started. Read the commission and the rewrite run in `evidence` before recommending that command.

**`failure`: a worker or review failure.** The report states the failure. Repair its cause when you can, and tell the operator; otherwise say what failed and where its output is. The failed entry and those after it are items of their own.

**`stale-reviews`: stale reviews.** A publication makes stale the stored review results whose criterion watches the changed parts. `what` counts them and `how.command` lists them. The operator decides whether to review again. If a published retitle is waiting to move, finish the move before reviewing the new path.

After settling or leaving all work that needs the old path, check the run's
publications for a pending `relocation` and follow [relocate a retitled note](./approve-a-text.md#relocate-a-retitled-note).
If a later pass has published at that path, use its latest published text to
verify that the title still matches the pending move.

## When to recommend a new run

Continuing stops being the cheaper path when the record no longer describes the note. Recommend a new run when the note changed in a way no record explains and the operator does not want to continue on it, when leftover entries keep failing to fit the current text, or when the operator changed the note's purpose, scope or write brief during the session. Say what was done, what was dropped and why, and what remains. Published edits stay in place.

## Record the episode

Before the session ends, append a dated entry to `episode.md` in the run directory of the continuation record. A later session starts from it, so it states:

- each item taken up, and whether it was settled, dropped or left;
- for each item left: why, the next step and what it waits on;
- each change made to the note by hand, with what was agreed;
- each run the session started, by its directory;
- the items not taken up.

Add anything that took long and that the run could have prepared. Decisions and their reasons stay in the answers files; do not copy them. The entry approves nothing, and the next agent does not repeat the run.

## Verify

- Every issue taken up is settled, dropped or left as [what resolved means](#what-resolved-means) defines those states, and the operator was told which. The operator was told which issues were not taken up.
- No issue is half done: no decision without its effect, no applied change without a checked diff, no run of yours with open items nobody took up.
- The operator was told of each publication during the session, with its diff.
- No answers file or run was named to a command, and no operator's item decided, without the operator's word for it.
- The episode is recorded in the run directory.
