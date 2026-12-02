---
description: "Proposal: resolve missing evidence in an already-cited ingest before revision asks for a claim decision, without giving assessors write access."
type: reference/types/design-proposal.md
---

# Grounding before revision claim decisions

A revision can stop for two different reasons: the reviewer lacks the passage needed to judge a claim, or the passage does not support the claim as written. Only the second is evidence for changing the claim. This proposal would make revision try to resolve the first from the already-cited source before asking the operator to decide. It would allow a validated quote to survive even when the note stays unchanged.

## Current state (as of 2026-12-01)

[ADR 078](../adr/078-writers-invoke-grounding-and-evidence-stays-in-the-ingest.md) authorizes writing skills to invoke grounding and explicitly leaves review repair open. [Revision assessment](../../instructions/simplification-passes/revise-an-article-or-note.md) is read-only and directs the assessor to stop on a wrong or unsupported claim. For an unquoted, unmarked ingest link, the [grounding review](../../instructions/review-gates/semantic/grounding-alignment.md) must judge retained quotes. It may not silently consult the local snapshot instead.

The 2026-11-30 revision assessment of the adaptation-survey note (run `20261130T214235Z`) shows why the distinction matters. The ingests were subsequently grounded and the [retitled note](../../theory/agent-memory-requirements/adaptation-taxonomies-by-optimization-locus-omit-artifact-governance.md) rewritten separately (commit `bacb5401e`). The assessment identified both a missing passage for an update formula and a separate objection: agreement about memory as more than storage did not establish support for four requirements. A passage establishing the formula could resolve that part of the grounding finding without answering the thesis objection. This is a test of what must **not** be cleared, not an example of an avoidable stop. The frequency of revision stops caused solely by missing passages is unknown.

## Proposed revision contract

When revision would present a claim decision because a passage is missing, identify the exact cited ingest and the proposition attributed to that source. This rule belongs to the revision procedure, not to a particular command mode. It applies wherever revision assesses that gap. It does not turn a fixed wording pass into a source audit or a read-only review into an editing command.

Keep assessment read-only. The assessor would separate a grounding finding into distinct source-side questions. For example, “Does the survey give this update rule?” goes to grounding; “Does this corroborate four requirements?” stays with assessment. Carry any independent objection forward. The caller would invoke [the grounding skill](../../instructions/cp-skill-ground/SKILL.md) once per distinct (cited ingest, source-side question) pair, not once per review finding. That skill alone could retain quotes. No source search, ingest creation, snapshot fetch, or note edit is authorized by the handoff.

For an initial trial, allow one batch of at most two pairs per revision request, including subsequent invocations for that request. This is a cost limit, not a threshold for adequate evidence. Choose questions whose answers could change a disposition first; report unattempted pairs explicitly rather than treating them as unsupported. A new run must not reset the allowance or retry the same question on unchanged evidence.

| Grounding result | What revision could conclude or do |
|---|---|
| `quotes sufficient` or `quotes added` | Recheck the affected inference against the current note and retained passages. Continue if the claim stands and no other stop remains. If the evidence supports only a narrower claim, present that difference for decision. |
| `snapshot required` | A short extract cannot settle the question. Use the existing verified-snapshot review route only if the citation declares it. Otherwise report the required citation change; grounding alone does not authorize an edit to the note. |
| Snapshot absent, mismatched, or unverifiable | Report what prevented the check. Do not recommend narrowing on that basis or retry the same unchanged inputs. |
| Source checked but proposition not established | State what was checked and which claim remains unsupported. Leave narrowing, removal, or replacement to the operator. |

## Shared-write safeguard

A request to revise one note would authorize one additional kind of edit: retaining validated quotes in an ingest the note already cites. A successful append belongs to the ingest, not to a candidate revision of the note. Do not roll it back if the note later stops. Report the ingest path and retained quote separately from whether the note was published, held, or left unchanged.

Two notes can cite the same ingest. A note publication lock cannot protect that file. Before enabling automatic writes, the grounding writer must ensure that neither an append nor restoration after failed validation can overwrite another writer’s change. This guarantee must hold across grounding callers, not just between two revision commands. The writer may serialize changes per ingest or detect conflicts. In either case, it must not write a candidate based on stale bytes or restore an old copy over a newer edit. On an unresolved conflict, leave the other edit intact and report that the quote was not retained.

## Targeted recheck

A quote passing validation establishes that the words occur in the pinned source, not that they warrant the inference. Current review freshness checks the watched note text, the criterion and the output contract, not the cited ingest. After a batch returns usable evidence, the caller would request one forced `semantic/grounding-alignment` review of the current note, publishing its result to the ordinary review store for that note and criterion. That reviewer, not the assessor or grounding writer, owns the new verdict. A successful recheck replaces the stored result even if other findings still fail; `commonplace-review status` must show that result. A failed recheck leaves the use unverified. The revision contract would authorize this specific recheck, not arbitrary forced sweeps or invalidation of every note citing the ingest.

## Who invokes grounding?

**Preferred for a trial: the calling agent handles an evidence-gap continuation.** In direct use the agent receives the assessor’s questions. In a command run the runner would encode them in a new typed continuation for the agent, separate from a `plan-stop` that requires an operator decision. The agent runs grounding and requests the targeted review under the revision request’s bounded authority. It then uses the new verdict and any independent objections to continue the task. This reuses the [continuation procedure](../../instructions/continue-a-revise-pass.md), not an in-place resume: a stopped invocation stays closed. If further assessment is needed, a new invocation must receive the prior questions, attempts and outcomes. Without a calling agent the handoff remains pending; a bare CLI run would not complete this repair unattended.

**Alternative: the runner dispatches a grounding worker.** The same assessor output could drive a bounded worker phase in either assessed command mode. The runner would request the recheck and proceed in the same invocation, including without a session agent. This avoids carrying state between runs, but requires worker write authority for the named ingest and run accounting for that write even when the note never changes. It must not grant the assessor general access to edit `kb/sources/`. Either arrangement leaves the low-level assessment independent of its caller.

## Alternatives and adoption criteria

Keeping grounding manual preserves the single-note write boundary, but asks the operator to relay a source question even when a local passage settles it. Adding grounding only to `--full` preserves read-only assessment too, but the same evidence gap then receives different treatment in an ordinary assessed revision. Letting the assessor consult a private snapshot without retaining evidence avoids the shared write but leaves a later reviewer unable to reproduce the verdict from an unmarked citation.

The writing skills demonstrate the grounding handoff; neither revision path above exists today. Before adoption, demonstrate the following with controlled inputs:

- Direct use of the revision procedure and its quick and full assessment paths handle the same reported gap alike. A supported claim proceeds without requiring a rewrite or a second full review sweep.
- Pair that success case with an absence claim such as “governance is mostly invisible in the taxonomy.” When judging the whole taxonomy requires distributed context, a single example cannot clear the finding. For an unmarked link, `snapshot required` leaves the citation change outstanding; it does not count as an avoided stop.
- In a mixed case modeled on the adaptation-survey run, the new stored review clears the formula objection only if the passage supports it. The four-requirement objection still stops revision. The report identifies the retained quote and the unchanged note.
- Two notes sharing an ingest can request different quotes without loss, including when one append fails validation. An unavailable snapshot produces no ingest change and no claim verdict.

Until these conditions hold, keep grounding manual. Once the shared-write safeguard and targeted recheck pass these cases, the proposed default is to invoke grounding when a missing passage would otherwise stop an assessed revision. The revision request covers that bounded append and recheck without a separate approval for each quote. It does not authorize a new revision run. Automatic invocation could later be disabled without removing valid retained quotes. No change to review admissibility or to the operator’s authority over claims is proposed.
