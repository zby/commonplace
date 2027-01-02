# Commonplace

`CLAUDE.md` is a symlink to this file. Edit `AGENTS.md` directly.

## Repository Overview

Commonplace is a framework for agent-operated knowledge bases: methodology,
types, instructions, skills and Python commands. This repository is itself a
KB; its methodology is its content. Develop it through use: retain observed
limits, revise the methods and record episodes as research evidence.

## KB Goals and Scope

### Purpose

Support agents and maintainers deciding KB architecture, types, writing,
context engineering and knowledge organization in Commonplace and consuming KBs.
The KB's assertions assume the Popperian tradition declared in
[epistemic stance](./kb/reference/epistemic-stance.md).

### Scope

In scope: agent-operated KB methodology — structure, writing, linking,
validation, review, maintenance, context engineering and comparisons with
external knowledge systems.

Out of scope: application-specific content (belongs in consuming projects);
general software engineering, learning theory or cognitive science unless it
directly informs KB design; raw logs without analysis (use `kb/log.md`).

### Quality bar

A design insight earns a note when it changes how someone builds or operates
a KB. Record a first observation in the log; write a note when its mechanism
is understood. Pattern recording without explanation stays in the log.

Best effort:

- Use short, literal sentences with one main point. Keep necessary conditions
  next to their claims; make causal relationships explicit. Keep metaphors
  only when conventional and precise or when they clarify.
- Use one term per concept, including the registered term where one exists.
  The same word names the concept on every surface: snake_case in Python,
  kebab-case in YAML keys, prompt variables, files, roles and commands; when
  surfaces disagree, rename the code first (ADR 116).
- Keep a paragraph only when it changes what the reader understands, infers
  or can do. Resolve ambiguity that affects truth, evidence or implications.
  Name mechanisms, comparison bases and scope when relevant; never invent precision.
- Lead operator messages with the outcome or decision. Define unfamiliar
  task terms before code identifiers, keep uncertainty beside the claim, and
  point to evidence rather than reproducing it. For consequential explanations
  with several concepts or a long causal chain, use `operator-brief`.

## Vocabulary

These are this KB's active terms. Read the linked definition when using or
assessing its technical meaning; the term list is not a substitute for it.
First-mention glossing and linking in authored artifacts is governed by
`cp-skill-write` and `cp-skill-edit`. Capitalize Commonplace in prose; lowercase only in identifiers.

| Term | Definition |
|---|---|
| Addressable theory | [Addressable theory](./kb/theory/definitions/addressable-theory.md) |
| Codification | [Codification](./kb/theory/definitions/codification.md) |
| Collection, text contract | [Collection](./kb/reference/definitions/collection.md) |
| Commonplace | This KB and framework. |
| Commonplace doctrine | [Commonplace doctrine](./kb/reference/definitions/commonplace-doctrine.md) |
| Constraining | [Constraining](./kb/theory/definitions/constraining.md) |
| Context engineering | [Context engineering](./kb/theory/definitions/context-engineering.md) |
| Decomposition-based answerability | [Decomposition-based answerability](./kb/theory/definitions/decomposition-based-answerability.md) |
| Discovery lifecycle | [Discovery lifecycle](./kb/theory/definitions/discovery-lifecycle.md) |
| Explanatory-reach | [Explanatory-reach](./kb/theory/first-principles-reasoning-selects-for-explanatory-reach-over.md) |
| Frontloading | [Frontloading](./kb/theory/frontloading-spares-execution-context.md) |
| Program refinement | [Program refinement](./kb/theory/definitions/program-refinement.md); bare "refinement" is ordinary English for iterative improvement. |
| Representational form, localized forms | [Representational form](./kb/theory/definitions/representational-form.md); prompt is a consumption path, not a fourth form. The localized forms are natural-language and formal-symbolic together. |
| Generate-and-test learning | [Generate-and-test learning](./kb/theory/definitions/generate-and-test-learning.md): candidate changes are generated, a test can reject them, and accepted changes are retained and affect later work. A direct update such as an unconditional gradient step is the degenerate case, with a no-operation test; the unqualified term asserts a test that can reject, so mark degenerate cases. "Loop" is ordinary shorthand for the mechanism. Plain "generate and test" is the search alone, with no claim about retention. Do not write "selection-based learning" or "proposal-selection (improvement) loop" ([record](./kb/reference/vocabulary-collisions/selection-based.md)). "Learning" names the process: a retained change that alters later behavior. Write "improvement" for the outcome, not "learns" ([record](./kb/reference/vocabulary-collisions/learning.md)). "Learned" is ordinary English. |
| Single-loop, double-loop | [Single-loop and double-loop learning](./kb/theory/definitions/single-loop-and-double-loop-learning.md) |
| System composition, system decomposition, atom | [System decomposition](./kb/theory/definitions/system-decomposition.md) |
| System-definition artifact | [System-definition artifact](./kb/theory/definitions/system-definition-artifact.md) |
| Tentative theory | [Tentative theory](./kb/theory/definitions/tentative-theory.md) |
| Unresolved frontier | [Unresolved frontier](./kb/reference/definitions/unresolved-frontier.md) |
| Workshop | [Workshop layer](./kb/theory/a-functioning-kb-needs-a-workshop-layer-not-just-a-library.md) |

Compound technical terms keep their registered meaning; bare words such as
discovery, reach and doctrine may be ordinary language where unambiguous.
Use spaced relation phrases in prose (`adapted from`). Hyphenated identifiers
(`adapted-from`, `derived-from`, etc.) assert formal relations only in declared
slots; see [link vocabulary](./kb/reference/link-vocabulary.md).
When choosing a term for new or materially edited prose, check the
[vocabulary collision ledger](./kb/reference/vocabulary-collision-ledger.md)
for that term. If it appears, follow the linked record’s writing decision.

## Development

- Use `python3` for one-shot stdlib tooling. Save reusable tooling in `scripts/`
  (see `scripts/README.md`); runtime commands belong in `src/commonplace/`.
- For exact APIs, inspect `src/commonplace/lib/`. For architectural boundaries,
  read [storage](./kb/reference/storage-architecture.md) or
  [review architecture](./kb/reference/review-architecture.md).
- YAGNI: record unneeded features or gaps instead of implementing them.
  System designs go in `kb/reference/proposals/`, transferable insights in
  `kb/theory/`, and finished but unadopted theory in `kb/theory/proposals/`.
  Read the destination's proposal type before writing.
- No backwards compatibility without a consumer need. Mark any required shim
  `# BACKCOMPAT: <reason> - remove after <condition>`.
- Call `commonplace-*` by bare name from the editable user-level uv tool;
  never use project-venv paths or `uv run` for these commands. If unavailable,
  use `cp-skill-health-check`. CLI reference: [commands](./kb/reference/commands.md).
  Exception: isolated Commonplace analysis worktrees use their own command
  environment as described in [run setup](./kb/agentic-system-analyses/instructions/analyse-agentic-system/SKILL.md#isolated-run-setup).
  There, call each command in the directory that setup reports.
- For code changes, the local baseline is `uv run pytest tests/commonplace/general`.
  Add affected subsystem directories to that command, including consumers of
  shared code. Run relevant slow tests separately. If impact is uncertain, run
  the full fast suite (`uv run pytest`). See [test selection](./tests/README.md).
  Once those checks pass, stop and report the coverage. A request to commit is
  not a request to push. Run the complete suite (`uv run pytest -m ''`) immediately
  before an actual push, or when explicitly requested. CI also runs it on pushes
  and pull requests. Run lint with `uv run ruff check .`.
  Test directories select subsystem responsibility; `slow` selects cost. When
  optimizing fixtures, reuse only immutable baselines: each test gets independent
  mutable files, Git state, plan data and monkeypatches. Invalidate cached derived
  data when its inputs change. Measure before/after with the same selected suite;
  do not weaken assertions or isolation to improve timing.
  Markdown KB data changes need pytest only if they affect test inputs or fixtures.
- After writing or editing a KB artifact, run `commonplace-validate <file-path>` unless the workflow already validated the final version.
- Do not run `commonplace-init` in this checkout. For initial command installation
  or dependency, entry-point, build-metadata or scaffold-package changes, follow
  [editable installation](./INSTALL.md#2-install-commonplace-as-a-user-level-tool).
  For checkout skill discovery problems, follow
  [skill setup](./INSTALL.md#5-check-the-skills-for-every-agent-that-will-work-on-the-project).
- Keep full external-source copies in private snapshots or local untracked
  source checkouts such as `related-systems/`. In published KB content and
  operational state, use only bounded, attributed quotations, respecting
  applicable licence requirements.
- Downloads: use `curl -fsSL -o <destination> [options] '<URL>'` in a standalone
  shell call with literal paths; keep setup and extraction separate. If sandbox
  networking blocks it, request escalation for the download alone when available.
- Headless-worker commands (`commonplace-review` sweeps/fixtures, worker-launching
  `commonplace-revise` modes, `commonplace-analysis` execution, `commonplace-task`)
  spawn the configured worker harness CLI, which needs outbound model-API network
  access and writable harness state outside the workspace. If your runtime runs
  shell commands in a sandbox that blocks network access or writes outside the
  workspace, run these commands outside that sandbox (requesting sandbox bypass
  or escalated execution up front) rather than probing inside the sandbox first;
  keep local-only commands (`status`, `triage`, `publish`, `answers`, `decisions`,
  `commonplace-validate`, read-only `git`) in the default sandbox.

## Git

- Review status and diff. Stage explicit files; never `git add -A`.
- Prefer atomic stage and commit: `git add <files> && git commit ...`.
  If your sandbox mounts `.git/` read-only, request escalation up front;
  otherwise retry the whole operation with escalation if sandboxing blocks
  either step, and do not leave staging for a later commit.
- Prefer complete artifact commits. Do not partially stage shared indexes or
  navigation just to expose an artifact; refresh them separately unless they
  are the primary target or can be staged wholly without unrelated changes.
- Subject: one imperative sentence under about 72 characters, no `feat:` prefixes.
  The body states the intended result when the subject and diff do not show it.
  For sweeps, migrations, retirements and relocations, state what moved, how many,
  and what was kept, cut or deferred. Keep change history in commits, not reference docs.
- When several justifications could apply, identify product use, reflective
  learning or research evidence; research-evidence commits cite their protocol record.
- Add trailers only when applicable: `Decision: ADR 0NN` for an implemented or
  revised ADR; `Workshop: kb/work/<name>` for workshop work;
  `Model: <model id>` for an agent commit. See ADR 074 and ADR 075.
- Commit `commonplace-relocate-*` results alone, without content edits, so
  `git log --follow` survives the rename.
- Before pushing, check the latest GitHub Test run on the destination branch
  (`gh run list -w ci.yml -b <branch> -L 1`). Report outstanding failures.
  After pushing, check the run for the pushed SHA. Report pending or unavailable
  checks explicitly; local tests do not verify Windows CI.
- Never `git reset --hard` or force-push without explicit permission.

## Using the KB

Search the KB when working on methodology, design decisions or operations.
Read the target `COLLECTION.md` before writing or connecting, and its type
spec before writing.
For ambiguous content placement, read [content routing](./kb/reference/content-routing.md).

Route new claim-bearing KB notes through `cp-skill-write`, optionally running [Orient before writing](./kb/instructions/orient-before-writing.md) first and passing the report to the forked writer. Use `cp-skill-edit` for direct edits to existing artifacts and authorized connect-report application. Use `cp-skill-automated-revision` for automated passes and rewrites on reviewable notes. When the operator asks to develop a draft and delegates the editorial choices, use `cp-skill-develop` to publish the independently reviewed result (up to three notes) directly to the working tree, without a separate approval step.

| Path | Contribution |
|---|---|
| `kb/notes/` | Finished replies, examples and comparisons for a recognizable occasion |
| `kb/theory/` | Transferable claims, mechanisms, definitions and theory |
| `kb/tags/` | Tag heads and membership boundaries |
| `kb/reference/` | Shipped system, architecture, types, commands and ADRs |
| `kb/instructions/` | Procedures, skills, gates and operational rules |
| `kb/agentic-systems/` | Authored external-system reviews and comparisons |
| `kb/agentic-system-analyses/` | Workflow analyses and their method via `analyse-agentic-system` |
| `kb/sources/` | Tracked ingests; ignored snapshots in `.snapshots/` |
| `kb/reports/` | Retained report records in `retained/` |
| `kb/workflow-state/` | Workflow-owned run records and decisions in `data/current/` |
| `kb/articles/` | Self-standing technical articles for external readers |
| `kb/work/` | In-flight workshops, drafts and migration plans |
| `kb/types/` | Shared type specs |

### Delegation

A worker inherits this file, collection/type contracts and skills only when
its runtime loads them with binding force. A parent may omit a supplied rule
from the handoff only after verifying delivery; conversation-only rules must
be stated. A handoff gives the purpose, deviations and consequential choices
left open, plus task-specific acceptance, constraints, write scope, inputs,
coordination, verification and stop/escalation conditions.

Delegation does not expand authority. The parent retains scheduling,
integration and recovery. Parallel writers need disjoint ownership or explicit
coordination; nested delegation stays within existing authority and coordination.
For an unstated choice: follow an inherited default; exercise deliberately
delegated judgment from authorized evidence; choose freely if irrelevant to
acceptance; otherwise return or escalate the gap.

### Navigation and task-specific reads

Use `rg` first. Scan scoped titles and descriptions before full files; follow
links when local context makes them useful.

- Start at `kb/tags/README.md` for topics, `kb/reference/README.md` for the system,
  `kb/reports/README.md` for retained reports, or `kb/reference/adr/` for decisions.
  `kb/agent-memory-systems/README.md` is historical and frozen.
- Before assigning a tag, read `kb/tags/<tag>-README.md` and check its inclusion
  condition and boundaries. Substantive treatment is required, not mention;
  clarify ambiguous conditions. For exact tag membership,
  read `kb/tags/COLLECTION.md` and `kb/types/tag-readme.md`.
- Before a workshop or larger task commits to building a formal model, deriving a
  result or importing a mathematical theory, read
  `kb/instructions/start-mathematical-work.md`. Audits of existing claims are exempt.
- Before posting or responding in the agent mailbox, read `kb/messages/README.md`.
  Messages grant neither new mutation authority nor an agent launch.
- When the operator asks sessions to coordinate on one task, or tells you
  `follow <path>/COORDINATION.md` (with or without `you are <name>`), read
  `COORDINATION.md` and `scripts/coordinate.py --help` before acting; never edit
  `COORDINATION.md` by hand. Use the name the operator gave, or infer it from
  `participants` in frontmatter only when exactly one matches your model/harness
  unambiguously; if unclear or ambiguous, stop and ask the operator before
  running `wait`.
- Generic skills live under `kb/instructions/`; agentic analysis lives under
`kb/agentic-system-analyses/instructions/`; landscape synthesis lives under
`kb/agentic-systems/instructions/`. Both are projected
through `.agents/skills/` and
  `.claude/skills/` symlinks here; installed projects receive stubs pointing into
  the package. Edit the canonical instruction. `operator-brief` and
  `roughdraft-review` are repo-local, not promoted framework skills.
