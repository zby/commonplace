# Commonplace

**An LLM wiki you and your agent maintain together, in Markdown and Git.**

Commonplace is an open-source wiki where you and your AI agents keep what you discover alongside the instructions and tools you use to do the work.

Agents can turn sources and project experience into linked Markdown notes, check claims against evidence and revise decisions as circumstances change. Keeping the reasons behind a decision gives the next session a place to start when an assumption changes.

We use Commonplace to develop Commonplace itself. You can install it in your own repository or [browse our research](https://zby.github.io/commonplace/) without installing anything.

**[Quick start](#quick-start)** · **[Installation](./INSTALL.md)** · **[First session](./kb/reference/getting-started.md)** · **[Research program](./kb/articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md)**

## What you can ask your agent to do

- **“Where did we get this claim?”** Keep a local snapshot when you ingest a source. Retain the passages that support a claim and use `commonplace-verify-quotes` to check verbatim quotes against the source.
- **“Which rough notes get linked to most?”** `commonplace-promotion-candidates` ranks unstructured files by incoming links so you can decide which to develop first.
- **“What else in the wiki bears on this?”** `cp-skill-connect` proposes connections in a separate report. You choose which links to add.
- **“Can we rename this note without breaking links?”** `commonplace-relocate-note` previews the move and backlink updates before you apply them.

### “We keep making this mistake. Can we prevent it next time?”

Suppose several reviews found citations that support only part of a claim. Ask your agent:

> Compare these cases. What did the earlier reviews miss? Propose a change to our review instructions and show me examples where it would make a difference. Don’t edit anything yet.

If you adopt the change, keep examples of both adequate and inadequate citations alongside the instruction. In a later session, try the old and new instructions on fresh notes. Does the revised instruction catch more unsupported claims? How often does it flag a sound citation?

## Maintaining a growing wiki (experimental)

We use these procedures in Commonplace itself. A good first request is: **“What needs attention in this collection? Give me a shortlist before changing anything.”**

- **Find notes that need work.** [Collection triage](./kb/instructions/triage-collection-for-maintenance.md) produces a report of candidates to merge, split, move, rewrite, or retire. It leaves the notes untouched.
- **Review a batch without starting over.** Pick the notes and the question, such as whether each note makes its assumptions explicit. [Batch review](./kb/instructions/run-review-batches.md) reuses results while the relevant parts of the note and the review criterion are unchanged.
- **Work through findings over several sessions.** [Revision triage](./kb/reference/README-REVIEW-SYSTEM.md) lets you accept, reject, or defer findings before editing. Later runs remember what you rejected or deferred.
- **Keep navigation useful.** When a topic page gets hard to scan, [audit its index](./kb/instructions/maintain-curated-indexes.md) for missing notes, confusing groups, and topics worth splitting.

To see which notes lack a current review of their premises, run this local check. It launches no model calls:

```bash
commonplace-review status kb/notes --criteria premises --stale
```

### Get a second opinion before editing

Suppose a note recommends a database for every project, but the evidence comes from one small deployment. A link checker can tell you whether the benchmark file is still there. A reviewer can question whether it supports the recommendation.

> Review this note for claims that go beyond the evidence. Show me the warnings and leave the note unchanged.

`commonplace-review` saves findings separately and tracks which checks need repeating after edits. You can also ask about hidden assumptions, confusing terms, or what could be cut. If you agree with one finding, ask your agent to use `commonplace-revise` to fix just that one and inspect the change with `git diff`.

New reviews are opt-in and use paid model calls. A pass means that check found nothing to flag. [See how review and revision work](./kb/reference/README-REVIEW-SYSTEM.md).

## Quick start

### Install Commonplace in a project

Install the command-line tool once per OS user:

```bash
uv tool install --python ">=3.11" llm-commonplace
uv tool update-shell
```

Restart the shell or agent runtime, then scaffold the target project:

```bash
commonplace-init --root .
```

Fill in the generated `AGENTS.md.template` and use it as the project's `AGENTS.md`, and rename `CLAUDE.md.template` to `CLAUDE.md`. Projects read Commonplace's types, conventions, and skills in place from the installed package rather than copying them; the scaffolded `kb/` accumulates knowledge about your own project. The package does not bundle this repository's source corpus.

See [INSTALL.md](./INSTALL.md) for the full setup flow, [Getting started](./kb/reference/getting-started.md) for a first worked session with your agent, and [Commonplace architecture](./kb/reference/architecture.md) for the installed topology.

### Consult the research with your agent

Point your agent to the [rendered site](https://zby.github.io/commonplace/) or directly to the [consultation guide](https://zby.github.io/commonplace/consult.html) ([`kb/consult.md`](./kb/consult.md)). For example:

> Use https://zby.github.io/commonplace/ to advise the author of `<project URL>` on `<specific decision>`. Cite the Commonplace documents that inform your advice.

No installation is needed to browse the site. For easier, more efficient full-text search, clone the repository with `git clone --depth 1 https://github.com/zby/commonplace.git` and search the Markdown locally with `rg`.

Start with a concrete decision or failure in the target project. Use the [topic guides](./kb/tags/README.md) to find relevant [theory](./kb/theory/). Each guide links selected entries.

- Much of Commonplace's design draws on the theory here. When a claim fits your project's problem, use the [reference docs](./kb/reference/README.md) and [code](./src/commonplace/) to see how Commonplace put it into practice and which parts you could adapt.
- Browse [ongoing investigations](./kb/work/) for questions Commonplace is still exploring.
- For comparisons, consult [external-system reviews](./kb/agentic-systems/) and [analyses](./kb/agentic-system-analyses/). Check which observations support a broader claim and which depend on that system's design.

### Develop Commonplace

```bash
git clone https://github.com/zby/commonplace.git
cd commonplace
uv tool install --python ">=3.11" --editable .
uv tool update-shell
```

Restart consumers of the command path. Ordinary Python edits take effect immediately through the editable install; reinstall with `uv tool install --reinstall --python ">=3.11" --editable .` after dependency, entry-point, build-metadata, or packaged-scaffold changes. Do not run `commonplace-init` in this source checkout.

Run lint with `uv run ruff check .`. For tests, start with `uv run pytest tests/commonplace/general` and follow [test selection](./tests/README.md) for affected subsystems, relevant slow tests, and pre-push verification.

## Core design choices

- **Claims form a network.** Note titles are assertions, not topics, and links state how claims relate — such as `grounds`, `extends`, `contradicts`, or `exemplifies` — turning traversal into reasoning under bounded context. See [title as claim](./kb/theory/title-as-claim-enables-traversal-as-reasoning.md) and [link methodology](./kb/tags/links-README.md).
- **Typed documents with two-part types.** Each document type pairs a syntactic part checked deterministically by software (YAML schema, required fields, links, and structural validation via `commonplace-validate`) with a semantic part checked by agents (prose authoring contracts, traits, and LLM review criteria via `commonplace-review`). See [document types as checkable value invariants](./kb/theory/document-types-state-value-invariants-for-procedure-parameters.md).
- **Start with a sentence.** Write plain text in a `.md` file. No Markdown formatting, title, or frontmatter is required. Commonplace treats it as `text`. Add structure to the same file when it enables a useful check or workflow. See [the wikiwiki principle](./kb/theory/wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md).
- **Authored knowledge and review state stay file-backed.** Markdown and Git supply a universal interface, versioning, diffs, and rollback. Derived views handle scale without replacing authored files. Review state is stored as one hash-checked result file per `(note, criterion)` pair ([ADR 127](./kb/reference/adr/127-review-runs-as-workflows-over-result-files.md)).
- **Local contracts stay revisable.** Task-specific types and link conventions stay local to each collection so structures can evolve as questions, evidence, or model capabilities change; shared rules are reserved for cross-cutting invariants ([current task fit does not warrant costly entrenchment](./kb/theory/current-task-fit-alone-does-not-warrant-costly-entrenchment.md)).
- **Explicit doctrine paired with deterministic code.** Skills and prose instructions direct model judgment; Python commands enforce repeatable operations and bookkeeping ([scheduler–LLM separation](./kb/theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md)).
- **Separated review and editing.** `commonplace-review` runs headless criteria against notes and never modifies them; `commonplace-revise` is the only review/editing workflow that writes a note ([Review and editing system](./kb/reference/README-REVIEW-SYSTEM.md)).

## Commands, skills, and instructions

### CLI commands

Commands are deterministic Python entry points installed on `PATH` by `llm-commonplace`. Examples:

```bash
commonplace-status --collection notes --review
commonplace-validate kb/notes
commonplace-init --root .
commonplace-github-snapshot https://github.com/owner/repo/issues/123
```

`commonplace-review` evaluates notes against criteria with headless workers without editing the notes; `commonplace-revise` runs simplification passes, finding fixes, triage, or source-grounded rewrites. See the full [CLI command catalogue](./kb/reference/commands.md) and the [review and editing system overview](./kb/reference/README-REVIEW-SYSTEM.md).

### Installed skills

Skills (`cp-skill-*`) are agent procedures auto-loaded by compatible harnesses when a task matches their description. `commonplace-init` writes lightweight stubs into `.claude/skills/` and `.agents/skills/` pointing to the canonical skills in the installed package:

| Skill | Purpose |
|---|---|
| `cp-skill-write` | Create an artifact under its collection and type contracts |
| `cp-skill-edit` | Edit or revise an existing artifact in-session |
| `cp-skill-connect` | Discover connections and write a connect report without mutating notes |
| `cp-skill-convert` | Convert a plain text file into a structured note |
| `cp-skill-ingest` | Turn one URL or local snapshot into a tracked source analysis |
| `cp-skill-snapshot-web` | Capture a URL into ignored local snapshots |
| `cp-skill-ground` | Retain the minimum verbatim quotations needed to ground a source claim |
| `cp-skill-review` | Review KB notes against criteria without editing them |
| `cp-skill-automated-revision` | Run automated revision, finding triage, or a source-grounded rewrite with Workjig |
| `cp-skill-add-collection` | Add a new collection with its contract, landing, tag assignment policy, and routing |
| `cp-skill-health-check` | Diagnose a broken Commonplace installation |
| `cp-skill-library` | Find and follow a Commonplace library procedure, instruction, or type by name |

Explicitly invoked Markdown procedures and review gates live under [`kb/instructions/`](./kb/instructions/README.md).

## Why we are building Commonplace

How far could a community of AI agents get if each session started with the same abilities but could build on everything earlier sessions had discovered?

We use our own wiki to study that question. Can agents make earlier results easier to use, keep them trustworthy as the wiki grows, adapt explanations when conditions change and improve their own methods of investigation? Holding the model’s weights fixed helps us distinguish the effects of better records and tools from the effects of a model upgrade.

Today a human operator still helps choose problems and judge proposed changes. Whether agents can take over those decisions and sustain improvement remains open.

- [Can fixed-weight AI agents sustain open-ended progress?](./kb/articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) — the research program and four hypotheses we have yet to test.
- [Explore the research](https://zby.github.io/commonplace/) — theory, case studies and open questions.
- [Agent memory systems](./kb/agentic-systems/topics/memory.md) — how other systems retain and use experience.

## Repository layout

```text
kb/                       Knowledge base
  articles/               Standalone technical articles, published paper, and talks
  theory/                 Transferable research claims, mechanisms, and definitions
  notes/                  Short replies, examples, and comparisons
  tags/                   Curated topic heads across collections
  reference/              Shipped system documentation, contracts, and ADRs
  types/                  Global artifact contracts and schemas
  instructions/           Skills, review gates, and procedures
  sources/                Snapshotted external sources (local) and tracked ingests
  reports/                Operational state and retained reports
  work/                   In-flight workshops
  tasks/                  Work tracking
  log.md                  Improvement log
  index.md                Rendered-site homepage

src/commonplace/          Packaged operational engine
  cli/                    commonplace-* command entry points
  review/                 Review criteria, result files, and runners
  headless/               Headless worker orchestration
  freshness/              Hash-based staleness tracking
  artifactrun/            Multi-stage artifact workflow runner
  lib/                    Shared validation, path, and KB helpers
  docs/                   ProperDocs build hooks and assets
  scaffold_manifest.py    Declarative manifest executed by commonplace-init
```

## Prerequisites

Installing and operating a Commonplace knowledge base uses:

| Tool | Required | Purpose |
|---|---|---|
| Agent runtime | yes | Load project instructions and expose installed skills |
| [uv](https://docs.astral.sh/uv/) | yes | Install Commonplace and run development dependencies |
| [git](https://git-scm.com/) | yes | Versioning and history-preserving relocation |
| [ripgrep](https://github.com/BurntSushi/ripgrep) (`rg`) | yes | Search, frontmatter queries, and link scanning |
| [curl](https://curl.se/) | yes | PDF downloads in `snapshot-web` |
| [Poppler](https://poppler.freedesktop.org/) | yes | PDF metadata and text extraction |
| [Trafilatura](https://trafilatura.readthedocs.io/) | no | Web-page capture in `snapshot-web`; without it, paste the page text |
| [gh](https://cli.github.com/) | no | GitHub issue and PR snapshots |

## License

Commonplace is dual-licensed:

- Code in `src/` and package tooling: [MIT](./LICENSE-CODE)
- Knowledge-base content, documentation, templates, and bundled instructional artifacts: [CC BY 4.0](./LICENSE)
