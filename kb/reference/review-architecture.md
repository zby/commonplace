---
description: "How review separates Workjig execution, retained observations, replaceable current results, captured validation contracts, freshness and isolated single-assessment fixtures"
type: types/note.md
tags: []
---

# Review architecture

Review and editing run as Python workflows over the headless runtime, behind two
commands split by note authority ([ADR 139](./adr/139-only-commonplace-revise-writes-a-note.md)):
`commonplace-review` (read-only on notes) and `commonplace-revise` (the only
review/editing command that writes a note). Code owns the control flow, every check
that can be checked and every write to the checkout. Workers only judge and write
their output files. Durable state consists of run-owned observations and
captured evidence and replaceable current results per (note, criterion)
pair.

For operation, see [the review-system overview](./README-REVIEW-SYSTEM.md) and the
`cp-skill-review` / `cp-skill-automated-revision` skills.
[ADR 127](./adr/127-review-runs-as-workflows-over-result-files.md) records
the workflow decision (command names amended by ADR 139, stops/publication by
ADRs 132–138); [ADR 132](./adr/132-review-atoms-retain-observations-behind-current-results.md)
records the typed review, retained-observation and fixture boundary;
[ADR 133](./adr/133-edit-operations-run-alone-through-one-typed-route.md)
extends that boundary to edit operations;
[ADR 135](./adr/135-improvement-procedures-are-three-plans-on-one-runner.md)
makes the revise workflow the one runner of the improvement procedures; the
rewrite workflow ports the edit path of
[multistage writing](../instructions/cp-skill-write-multistage/SKILL.md). Exact module responsibilities and behavior belong to `commonplace.lib.review_workflows`,
`commonplace.headless`, `commonplace.cli.review_workflows`, and `commonplace.cli.revise`
(inspect via `commonplace-source`).

Workjig launches each worker in the checkout through the harness's headless
mode ([ADR 119](./adr/119-analysis-workers-launch-through-workjig.md)). The
worker loads the project's normal configuration and the profile's flags.

## Ownership

A workflow is ordinary Python that branches only on what code parsed: a
typed outcome, a decision schema, an edit's bounds. A worker receives its
inputs as files Workjig writes for each launch, so it judges captured text,
not the live file, and the result hashes exactly that text. A worker writes
only its declared outputs, or a problem file when it cannot do the job. Code
turns an accepted output into a result file or a write to the checkout. Asking and publishing are separate: `gates.ask()` returns each
accepted review without publishing a current view; its captured inputs and
completed typed artifact remain in the run. The sweep publishes each result
as its answer arrives; so does the review step of the full procedure, which
runs through the sweep.

An edit reaches the checkout only through code. Each edited text is checked
first; frontmatter `title`, `type` and `brief` and the H1 must be
kept, `user-verified` removed after a body change, and no validation failure or warning
added. The built-in `repair-claim-title` is the sole H1 exception: it keeps the
path, body, and other frontmatter unchanged, and refuses to edit a verified note.
A published H1 that changes the slug adds `relocation` to the publication
record. The session agent then uses the [move procedure](../instructions/approve-a-text.md#relocate-a-retitled-note)
after old-path revision work settles; the workflow does not move files. A text from an edit operation also keeps every link target the result
does not name as removed and every quoted span. Every revision pass candidate
comes from `edit_operations.ask()`, which also serves `commonplace-revise try`. An accepted text stays in memory and in the run's `artifact/`
directory, and the next step works on it. Code writes a text atomically and
only over the text the run last knew: its start text, or the text the run
last published itself. A revise run publishes without a stop, before a
per-item entry's proposals and when it ends. With `--apply-proposals`,
per-item entries apply their changes without a stop or an answers file
([ADR 148](./adr/148-revise-can-apply-per-item-proposals-without-an-operator-decision.md)). A rewrite candidate that
changes the note, and a revise candidate that adds a validation warning,
are held; `commonplace-revise publish RUN` writes one on the operator's word. Any other text in
the note is a change made outside the run: the run writes nothing and
reports a conflict that names the file holding the proposed text.

In a full revise run, each publication or validation hold triggers a forced
review of the criteria targeted by finding fixes applied since the previous
publication. The sweep receives that exact text, including a held candidate
that differs from the note on disk. It keeps its observations and completed
results under `rechecks/` in the revise run. The `rechecks` field in
`report.json` and any `continuation.json` identifies the candidate, the
original finding copy, both criterion outcomes and their findings. An
unfinished check records its problem and leaves a continuation item.
Publication proceeds independently. Shared results retain their original
freshness hashes, so a change to the parts a criterion watches still appears
in `commonplace-review status --stale`.

Every invocation of a revise or rewrite workflow is a new run, named by its
UTC start time under the note's path. The run records its start text's hash
and the captured brief's hash in `start.json`. No run is repeated or resumed
([ADR 138](./adr/138-a-stop-ends-the-run-and-naming-its-output-is-the-approval.md));
Workjig's call records serve retries within one invocation. A run ends at
its first stop. What a revise run could not finish is its continuation
record, `continuation.json`: the text it was made for and one item per piece
of unfinished work, each with the actor expected to resolve it, the items
to settle first, the command or instruction step that proceeds and the
evidence. A session agent continues from it; nothing in code schedules it.
A new revision run is a fixed plan (`--plan`, `--pass`, `--finding`, or
`apply` over decided answers), `commonplace-revise triage`, `--quick` or
`--full`; a bare `commonplace-revise NOTE` runs the default, `--full`. Within the
selected mode, ordinary intermediate work is preauthorized. Revision retains
its generated plan for inspection and runs it after validation; `--plan`
also supplies a validated override of a stopped plan, without approval.
Editing the retained plan alone is not an override.

Fixed-plan execution constructs no assessment request. Editors in both modes
receive the execution instruction and the assigned pass, not the planning
procedure. A single criterion through `commonplace-review` is report-only and never
selects subsequent work.

A later command acts on a stop's output by naming the file or the run, and
naming it is the operator's approval: `commonplace-revise apply FILE` for
decided proposals or findings, `commonplace-revise publish RUN` for a held candidate. There is
no separate approval step and no key. Each command checks its own input. An
answers file must pass the validator against its question; proposals must
have been made for the note's current text under the current brief; a held
candidate is published only over the text it was held over, under the
captured brief, while the candidate, its diff and a rewrite's accepted
review are unchanged. The consuming run keeps a copy of each answers file
in its `answers/`; `commonplace-revise answers record FILE` keeps a file nothing consumes. Code
cannot tell whether the operator gave the word; that rests on the
instructions a session agent follows.

Unsettled plain-wording and abstraction selections require the operator's
answer per proposal, in an [answers](../types/answers.md) file whose
question is the proposing run's edit result. These temporary
procedure-development points retain each answer with the operator's reason
for a rejection or deferral, in the kept answers. Approved items are
published when applied, with no second approval of the whole text. Removal
needs separate authorization after selection rules and checks have been
revised and evaluated on retained and fresh examples. This is not automatic
learning infrastructure; a lower proposal count does not establish
reliability.

Each publication is recorded in `published.json` with its text and diff
under `artifact/publications/`, its hash, the plan entries it covers, the
time and who decided it; `decisions` lists an automatic one as decided by
`automatic`. Nothing is committed; git shows and reverses the change. A held
candidate is `artifact/final.md` with `artifact/final.diff` and `held.json`,
which records the hashes `publish` checks. The candidate is a generated
output, not a revision input: start a new run to change it. Judgment stays
in instructions; prompts name inputs only.

A declared [write brief](../types/write-brief.md) is captured for revision
assessment and every pass. Its bytes
participate in those calls' identities, and `start.json` records their hash. A
worker reports a brief conflict as a problem, stopping the run. Code prevents
changing the declaration and checks that the captured brief is still current
before each publication and before applying named answers; it cannot verify semantic obedience. An amendment to the
commission must happen outside the run. Review workers do not receive this
input, and brief changes do not stale gate results.

A rewrite run (`commonplace-revise rewrite`) captures its commission, the note's write
brief, its sources and the note's contracts once, in `rewrite-inputs.json`;
every call receives the brief, and a changed commission or brief needs a
new run. One writer and an independent reviewer receive the sources, old note and bounded incoming citation passages. Neither the old text nor its citations are independent evidence. A source that git
ignores is referenced by path and SHA-256 and never copied into the run.
The review is a review operation run alone through the sweep: its criterion
is the rewrite's review instruction, its target the candidate text in place
of the note's file, and the rewrite's other inputs are operational inputs. It
publishes nothing while it runs. Its typed result is bound to the candidate
by its target hash; `fail` takes the one repair, and after `warn` or `pass`
the run holds the candidate. When the operator publishes exactly the judged
candidate, the workflow writes that result as the note's current result for
the criterion, so its freshness, status and triage are those of any result.
A revised candidate is not the judged text, and its review is not stored.

## Durable state and run state

| State | Location | Lifetime |
|---|---|---|
| result files | `kb/workflow-state/data/current/review/results/<note-path>/<criterion-id>.md` | until replaced by a later review of the pair or deleted as orphaned |
| full-pass packet (retired) | `kb/workflow-state/data/review/packets/<note-path>` in the migrated checkout | historical evidence from the retired full-pass workflow; current queries do not scan it |
| run directory | `kb/workflow-state/data/current/review/runs/v2/<stamp>/` for a sweep; `runs/v2/<workflow>/<note path without .md>/<stamp>/` for a revise or rewrite run, with `-<n>` on a collision; older revise and rewrite runs keep `<start-hash prefix>/` names | a sweep and its resumes; one invocation of a revise or rewrite command |
| observation | a run's `artifact/reviews/<id>/`, or `artifact/edits/<id>/` for an edit operation | one assessment or edit execution, including retries and replay; references keep exact Workjig inputs and outputs citable alongside controller-completed results |
| fixture | `kb/workflow-state/data/current/review/fixtures/<id>/` | one retained content baseline; each new trial owns independent mutable files and Git state |

A run directory holds Workjig's records under `calls/`, the profile and
options it opened with in `sweep.json`, a revise or rewrite run's
`start.json`, the answers files it consumed or recorded under `answers/`,
and accepted per-run artifacts under `artifact/` (the start text, the
assessment and plan, each accepted edited text, pending answers files, each
publication and its diff, and a held candidate). A run that published also
holds `published.json`, one that held a candidate `held.json`, and a revise
run that left work `continuation.json`. Its Workjig
records exist for replay inside the run and promise no format stability
across versions. The current result references its observation, exact target
capture and raw launch output. Historical run state is evidence, not an input
pool: workers receive only explicitly selected, self-contained operational
copies. Provenance links do not grant access to another run.

Workjig is the sole owner of execution inputs, tasks, attempts and raw outputs.
Observations reference those records rather than copying their input bytes or
mutable call status. Executor provenance not captured by Workjig is shared as
an immutable, hash-checked snapshot within each run. A completed review or edit
result adds controller-owned metadata and remains a distinct retained artifact;
an edit's unmodified candidate bytes stay with Workjig. Current results remain
replaceable views over that evidence.

When recording which model ran a review, keep the request distinct from the harness’s execution record. A matching result label is not independent evidence if it was copied from the request. In the [July 2026 Codex incident](../reports/retained/harness-sub-agent-model-selection-regression.md), both stored labels said Luna; the incident account reports that the child traces said Sol.

Fixtures are deliberately self-contained exports. Their copied inputs have a
separate retention boundary: they must remain usable without the source run.
Missing Workjig evidence blocks an export; it does not fall back to current KB
files. Historical observations with their own captures remain readable without
automatically rewriting or deleting those captures.

Result files are written atomically. One run holds a lock on its directory;
two runs over the same pair both write, and the later write stands.

## Freshness hash boundary

Freshness compares the note, criterion and captured output-contract fingerprint.
Apart from the operator's finding decisions, described below, a review with
supplied operational inputs, such as the compression synthesis
over its findings or the role report over the note's inbound contexts, has no freshness: those inputs are outside every hash, so
it publishes no current result and is always asked again.
The latter includes the library type/schema closure and the project collection
contract governing review results. Validation context is checked before workers
start; missing dependencies are controller failures, not requests for model correction.
Exact target byte hashes are separate from normalized freshness hashes. The criterion
hash covers the criterion file's whole text. When the operator rejected a
finding of the pair at a triage, it also covers those finding decisions:
the sweep captures them from the kept triage answers of the note's revise
runs (`decisions.review_inputs()`), asks the pair alone and supplies them as
the input `finding-decisions`, whose text states the reviewer's rule for
them. A pair without a rejection keeps the plain criterion hash, its call
and its inputs, so this input stales no other result. A new rejection, or a
changed one, stales only its pair, and status names the criterion as
changed. The note hash covers the parts
the criterion declares in `watches:` (title, description, body) under the
criterion's current text, or the whole note without a valid declaration.
Parts are normalized: the title is the first `# ` heading, and the body drops
blank lines and trailing spaces, so a whitespace-only edit changes nothing.
A criterion edit that changes `watches:` may therefore report both inputs
changed.

The prompt, type and collection wrappers and reading scope remain outside
freshness hashes; observation records identify the invocation and executable
separately.
Judgment-bearing text therefore belongs in criterion files, where the hash
sees it ([ADRs 038](./adr/038-type-conformance-reviews-use-the-type-spec-as-the-gate.md)
and [041](./adr/041-collection-conformance-reviews-use-collection-md-as-the-gate.md)
apply this to their wrappers). A prompt change is part of each call's
identity, so a resumed run asks those calls again, but it stales no result. A
prompt change that shifts judgments needs a deliberate `--force` sweep.

Linked files a worker reads, including the one path a criterion may derive
from a link ([ADR 073](./adr/073-untracked-source-snapshots-require-ingest-grounding.md)),
are reading context, not freshness inputs.

## Controlled trials and historical state

Fixtures reconstruct the committed tree, retained target and criterion,
available dirty content and library, with hash checks. Missing historical
dirty content requires exact repair; it is not silently replaced. Creation
explicitly selects the current executable as a substitute baseline. Dependency
artifacts, user-level configuration and effective tool availability remain
recorded gaps, not claims of environment equivalence. Every trial bypasses
freshness skips and never publishes into the live result store. Resume stays
within that trial; it is not an independent observation. An edit fixture
reruns one edit execution from its captured operation, input text, supplied
inputs and contract, through `commonplace-revise try --fixture`; a review fixture runs
through `commonplace-review --fixture`, and each command refuses the other's fixture.

The runtime accepts one result format and one active run namespace (`runs/v2/`).

## Criterion identity

A criterion is named by its artifact identity, and its text is read through
the library resolution. In this checkout the library is `kb/`, so every
criterion is a repository path. In an installed project, the gate catalog,
global types and the critique instruction are `commonplace:<path>`
identities, while project type specs and `COLLECTION.md` contracts are
repository paths ([ADR 086](./adr/086-projects-read-the-library-from-the-installed-package.md)).
The criterion id that keys a result file follows from the identity, so both
layouts store results the same way.

## Checkout guard

`gates.checkout_state()` records `HEAD` and, for each path `git status` lists
(including untracked files) outside `kb/workflow-state/data/current/review/`, its status
code and content digest. A run compares the record before and after; a
workflow that writes the checkout drops its note when the note holds exactly
the final text the run applied. The guard can say that a path changed while the run was
open. It cannot attribute the change, and it misses ignored files and changes
undone before the run ended. It reverts nothing.

## Maintenance scope

Review this page when the ownership split between code and workers, the
durable state, the freshness inputs or the guard's claim changes. New
workflows, prompt wording, profile flags and command arguments do not by
themselves require an edit; source and `--help` own them.

## See also

- [ADR 118](./adr/118-analyses-run-as-a-workflow-over-headless-harnesses.md) — decided-by: the headless workflow runtime review shares with the analysis workflow
- [Storage architecture](./storage-architecture.md) — part-of: where review state sits among Commonplace's storage roles
