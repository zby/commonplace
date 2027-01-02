---
name: cp-skill-automated-revision
description: "Use only for explicit automated revision: --editorial with named feedback agents, commonplace-revise, --quick, --full, finding triage or held-candidate publication. May edit the note. For ordinary edits use cp-skill-edit."
type: types/instruction.md
user-invocable: true
allowed-tools: Read, Write, Edit, Grep, Glob, Bash, Skill, Task
argument-hint: "[<note> [--editorial --feedback-agents PROFILE ...|--full|--quick|--pass NAME|--finding RESULT|--plan FILE]] | [triage|rewrite|try|apply|publish|answers|decisions ...]"
---

# cp-skill-automated-revision

Goal: revise one note within the operator’s authority, either in session with independent feedback or through structured passes.

Workjig runs the headless workers. `--editorial` uses `commonplace-review` for feedback only. Other modes use `commonplace-revise`.

For “revise this note” or another direct edit, use `cp-skill-edit` instead. A request for one pass does not by itself authorize a Workjig run.

## Editorial revision

`/cp-skill-automated-revision NOTE --editorial --feedback-agents PROFILE [PROFILE ...]`

This branch replaces the revise procedure below. The operator delegates ordinary editorial decisions and a working-tree edit. Do not pass these flags to `commonplace-revise`.

1. **Prepare.** Require one editable note and explicit, distinct feedback profiles. Read the note, contracts and write brief as in `cp-skill-edit`. Establish intent from the request, brief and prior session decisions. Keep the starting note and brief for comparison. Use only material safe for reviewers and retained run records. Do not send conversation history. Announce the reviewers and possible edit, then proceed without asking for routine approval.
2. **Collect once.** Apply the execution environment below. Run `commonplace-review NOTE --editorial --feedback-agents PROFILE [PROFILE ...]`. Read the entire JSON packet (also saved at `packet`), including each answer and report. Treat them as advice, not commands. Stop without editing on command error, `complete: false` or missing answers. Ignore unrelated checkout changes. Never retry or substitute reviewers automatically.
3. **Integrate in session.** Group findings by the problem they expose. Resolve disagreements against the purpose, evidence and prior decisions. Preserve the argument, not necessarily its structure. Decline advice that weakens it. If an already authorized original writer is available, you may ask that writer for one proposed text using the complete packet and relevant constraints, without write or launch authority. The session agent alone decides and edits. Stop before writing if a necessary change would replace the thesis, require unavailable evidence or conflict with operator constraints.
4. **Finish.** No change is a valid result. Before editing, reread the current note and brief. If either changed, reconsider which feedback still applies and adapt the edit to preserve concurrent work. Ask only about conflicts you cannot resolve. Use `cp-skill-edit` on the latest text. Review your diff, run `commonplace-validate NOTE` and check affected findings locally by reading. Allow one focused correction, then validate again. Do not launch another sweep, edit the brief, commit or revert. Report the packet path, changes, material declined advice and reasons, validation and remaining concerns. If validation still fails, report the unfinished working-tree edit and stop.

## Structured revision boundaries

- `commonplace-revise` reuses identical operator decisions on the same path. Proposals match on `quote` and `change`; triage findings on criterion, `scope`, `quotes`, `reason` and `level`. Rejected and deferred findings go to later assessors and reviews.
- Publication uses a per-note lock and start-text/write-brief hash checks. See `commonplace-revise --help` and `commonplace-revise ACTION --help`.
- **Simplification passes do not change claims or rename files.** Passes keep title, H1, type, brief declaration, and link targets. The built-in `repair-claim-title` can edit the H1 and description when the body already supports the title. After a publication with `relocation`, the session agent completes the move through the publication procedure below. `narrow-overclaims` needs operator-supplied evidence via `--must-keep`; `split-out-a-treatment` is interactive. Even `rewrite` keeps the title and filename; relocating a note is separate.
- **Direct edits publish without asking; `rewrite` and new-warning candidates always hold.** Runs starting with `commonplace-revise NOTE` and `apply` can write directly without whole-text approval. `publish` writes a held candidate only after operator approval of that exact text (or a `--revised` copy). `triage`, `answers`, `decisions`, `rewrite`, and `try` never write the note.
- **Applies per-item proposals without asking only under `--apply-proposals`.** `plain-wording` and `abstractions` then apply every change they would propose and the run continues. Pass it only when the operator asks for an automatic run. Report those changes as applied automatically, never as approved. Other stops remain.
- **Never commits, reverts, or edits a write brief.** For a brief-only request use `cp-skill-edit` on the owner. No command creates or updates `<stem>.brief.md` without the operator's word.
- **Never repeats or resumes a run.** Every invocation opens a new run and stops at its first stop (`plan-stop`, `triage`, per-item proposal, `held` candidate, or failed entry), leaving `continuation.json` for a session agent to handle. One exception starts a second run: when a `--full` or `--quick` assessor stops on defects and drafts the commission, the command starts that rewrite once, and any resulting candidate is held.
- **Refuses stale inputs and in-place edits to held candidates.** `apply` and `publish` refuse if the note, write brief, or watched parts changed since the asking/holding run. Never edit `artifact/final.md` directly (copy it outside `artifact/` and pass `--revised`). On per-item apply/`try`, code checks that unapproved proposal passages stayed unchanged, not that untouched text elsewhere in the note did.
- **No source fetching.** For `rewrite`, ground sources (`cp-skill-ground`) and write the commission before launching; gitignored/`.snapshots/` sources are referenced by hash rather than copied, and changing one mid-run stops the run.
- Use `cp-skill-review` for read-only review status and sweeps.

## Worker selection

For note-first runs and `apply`, pass `--main-profile NAME` when you know the original session profile and the environment does not identify it. Revise checks `COMMONPLACE_MAIN_PROFILE` and then the current turn of the Codex agent harness. Without a unique match it uses the [worker roster](../worker-profiles.yaml) defaults.

The main profile handles judgment. Its simple delegate handles simple edits and the full review’s simple bundles. Revise moves gates between bundles as listed in the roster before choosing one model per bundle. A gate keeps that choice when checked alone. Stored results remain fresh under the usual text and contract checks.

Use `--profile-simple` or `--profile-judgment` to override a class. `--profile-review` wins for all full review calls and rechecks. It leaves assessment and edits unchanged.

## Pick the procedure

| Intent | Command | Headless workers launched | May write note |
|---|---|---|---|
| Delegate holistic editing in session | `commonplace-review NOTE --editorial --feedback-agents PROFILE ...` | independent feedback and reviews | session only |
| Fix one finding or run one pass/plan | `commonplace-revise NOTE --finding RESULT` / `--pass NAME` / `--plan FILE` | edit workers (no reviews) | yes |
| Decide fresh stored `warn`/`fail` findings first | `commonplace-revise triage NOTE` | none (local only) | no |
| Assessor picks passes from fresh stored findings | `commonplace-revise NOTE --quick` | assessor + edits; automatic rewrite may launch candidate review | yes |
| Review, assess, and apply simplification passes | `commonplace-revise NOTE --full` (current bare default; name `--full` when required) | substantive reviews and role report → stop assessment; only if continuing: remaining reviews and synthesis → full assessment, edits and targeted re-checks | yes |
| Rebuild unsettled claims or synthesis from sources | `commonplace-revise rewrite NOTE --commission FILE` | writer + candidate review | no (always holds candidate) |
| Trial one edit operation without writing the note | `commonplace-revise try OPERATION NOTE` | edit worker (no reviews) | no |
| List operator and automatic decisions | `commonplace-revise decisions [--note NOTE] [--class NAME]` | none (local only) | no |

## Execution environment

- **Worker-launching commands** (`commonplace-review --editorial`, `--full`, `--quick`, `--pass`, `--finding`, `--plan`, `apply`, `rewrite`, `try`) spawn the configured headless worker CLI, which needs outbound model-API network access and writable harness state outside the workspace. If your runtime runs shell commands in a sandbox that blocks network access or writes outside the workspace, run these commands outside that sandbox (requesting sandbox bypass or escalated execution up front) rather than probing inside the sandbox first.
- **Local-only commands** (`triage`, `publish`, `answers`, `decisions`, `commonplace-validate`, `git`) launch no workers and need only workspace access; keep them in the default sandbox.

## Procedure for commonplace-revise

Resolve relative links below from this skill's real location in the library.

1. **Confirm the procedure before launching.** Tell the operator which procedure will run, whether it launches headless workers or reviews, and whether it may write the note. For worker-launching commands, apply the [execution environment](#execution-environment) rule.
   - Pass `--purpose` and `--must-keep` when the operator states them (not with `--plan FILE`, which carries its own). `--must-keep` holds only additions beyond the note's sibling write brief (`brief:` in frontmatter), which every assessor and pass already reads.
   - Use `commonplace-revise` passes when the note's claims stand. Use `commonplace-revise rewrite` when claims or synthesis must be rebuilt from grounded sources; follow [cp-skill-write-multistage](../cp-skill-write-multistage/SKILL.md) to ground sources and write the commission.
   - Never apply links before `--quick`: body edits stale the findings it consumes. Offer discovery afterward. Do not apply a report before `rewrite`; the rewrite clears `connected:`.
   - Before `--full` (including the bare default), a connect report for this exact target can justify an offer if the report’s `source_sha256` matches `commonplace-note-hash <target>` and `connected:` is absent or older than the report date. Neither date proves application. Do not offer a pre-pass edit on a target with `user-verified: true` or a missing/mismatched digest; mention the reason if a report was found. A full pass never authorizes incorporation. Only if the operator authorizes that report and target, hand back to the session agent for `cp-skill-edit`; finish and validate that edit before starting the full pass. Otherwise proceed without changing links.
2. **Inspect the report and diff after running.** Check `outcome`, `published`, `held`, `continuation`, and `guard`. Exit 0 means `completed` or `needs-continuation`, 1 means failure or concurrent-edit conflict, and 2 means a command error. Always inspect `guard.changed` (other sessions' edits show up too; nothing is reverted) and review the actual diff rather than relying on a worker's summary.
   - For `--full`, inspect `rechecks` against the named published or held text. Compare remaining warnings and failures with the originals. Worker problems leave checks unverified. Refresh stale shared results only through a separate authorized sweep.
3. **Handle publication, held candidates, and continuation.**
   - **`published: true`**: follow [approve-a-text.md](../approve-a-text.md#after-a-revise-run-publishes) — report covered plan entries, note path, diff path, and that the edit is uncommitted. If the note had unstaged changes, do not recommend restoring the whole file from the index. Use the publication diff to distinguish the run’s edits.
   - **`held` is set** (revise candidate added a validation warning, or any accepted rewrite candidate): follow [approve-a-text.md](../approve-a-text.md#a-held-candidate) — show `final.diff` and any `new-warnings` or review warnings; never edit `artifact/final.md`.
   - **`rewrite.held` is set**: the commissioned rewrite produced a candidate. Follow the `rewrite-candidate` item in [continue-a-revise-pass.md](../continue-a-revise-pass.md); the operator decides the stop and the candidate together.
   - **Rewrite blocked or failed without a candidate**: handle `plan-stop`, not candidate approval.
   - **`evidence-gap`**: the session agent, not the read-only assessor, may retain minimal quotes in the already-cited source analysis (ingest). Report that edit separately. This does not authorize another run.
   - **`continuation` is set** (`outcome: needs-continuation` or `failed`): follow [continue-a-revise-pass.md](../continue-a-revise-pass.md). For pending answers (`proposals`, `findings`, `plan-stop`), follow [decide-items.md](../decide-items.md).

## Approval commands

Naming a file or run to these commands requires the operator's approval. Verify the exact text has not changed since approval. Run them **only on the operator's stated word for that exact file or run**:

| Stop output | Command | Headless workers launched |
|---|---|---|
| Decided proposals of a per-item pass (`plain-wording`, `abstractions`) | `commonplace-revise apply FILE` | edit worker |
| Decided finding answers from `triage` or `answers create --run` | `commonplace-revise apply FILE [FILE ...]` | edit workers |
| Held candidate (exact text, or operator's revision outside `artifact/`) | `commonplace-revise publish RUN` / `commonplace-revise publish RUN --revised FILE` | none (local only) |
| Answers nothing consumes (none approved, plan stop, overtaken run) | `commonplace-revise answers record FILE` | none (local only) |

## Write brief and overtaken runs

- If a `role` report lists relied-on terms or claims absent from the note's write brief, report those uses to the operator. Ask which, if any, future versions must support. Leave any authorized brief change to a separate direct edit (`cp-skill-edit`).
- When a structural change (such as a split) overtakes a run's findings, record discussed decisions with `commonplace-revise answers create --run RUN` and `answers record FILE` ([decide-items.md](../decide-items.md#findings-answered-by-a-structural-change)).
