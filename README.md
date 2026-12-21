# Commonplace

**An LLM wiki you and your agent maintain together, in Markdown and Git.**

Commonplace gives your agent tools to turn sources and project work into linked notes, check what those notes claim, and keep them useful as the project changes. Install it in your own repository or [browse ours](https://zby.github.io/commonplace/). We use it daily to maintain the research and instructions behind Commonplace itself.

## What you can ask your agent to do

- **“Where did we get this claim?”** Keep a local snapshot when you ingest a source. Retain the passages that support a claim and use `commonplace-verify-quotes` to check verbatim quotes against the source.
- **“Which rough notes get linked to most?”** `commonplace-promotion-candidates` ranks unstructured files by incoming links so you can decide which to develop first.
- **“What else in the wiki bears on this?”** `cp-skill-connect` proposes connections in a separate report. You choose which links to add.
- **“Can we rename this note without breaking links?”** `commonplace-relocate-note` previews the move and backlink updates before you apply them.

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

## Research: how knowledge systems learn from their work

Commonplace investigates open-ended learning in [localized forms](./kb/theory/definitions/representational-form.md#applying-the-labels). A system retains what it learns in natural-language claims and instructions and in formal-symbolic rules that software applies. Later work changes because people, agents or programs use what the system retains.

How can a system prepare for [uses it cannot anticipate](./kb/theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md) and still afford to find, use, check and revise what it learns? A reader can point to a stated rule. Establishing how it interacts with other rules can still be expensive or beyond the reader’s means.

We study how agents learn about their subject and how they learn to represent and organize what they know. We map the [design space of agent memory systems](./kb/agentic-systems/topics/memory.md) and investigate what limits their effectiveness. One limit is [how much information a model can use reliably](./kb/theory/soft-degradation-often-binds-before-the-hard-cap-when-evidence-fits.md) in a single call.

We use Commonplace to develop its own methods. Today [an operator](./kb/reference/commonplace-declared-frame.md#the-boundary) helps decide which changes to propose, which to reject and how to retain the results. Can agents with fixed model weights take over those decisions and sustain improvement on other work?

Our [LLM wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) keeps review instructions alongside research notes. When [using the wiki exposes a problem](./kb/theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) in an instruction, we can revise it and [later reviews use the change](./kb/theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md). This is one way a [reflective system](./kb/theory/definitions/reflective-system.md) can change its own methods.

Our research program asks: [What should one generation of AI agents leave for the next?](./kb/articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) We ask what the same record adds when a stronger model arrives and whether agents can improve their methods even without a model upgrade.

The [rendered site](https://zby.github.io/commonplace/) is the primary reading surface for the research. Key entry points:

- **Core theory:** the [selection-based view of learning](./kb/theory/definitions/selection-based-learning.md), the [proposal-selection loop](./kb/theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) Commonplace aims to automate, [local comparison suffices](./kb/theory/selection-based-learning-needs-only-a-local-comparison.md), [defining improvement for open-ended work](./kb/theory/defining-improvement-for-open-ended-work.md), and [on-balance judgment with an LLM](./kb/theory/on-balance-judgment-with-an-llm.md) (with [necessary preference](./kb/theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) as one formalization).
- **The judgment bet:** [Can an LLM judge which changes are worth making?](./kb/notes/can-an-llm-judge-which-changes-are-worth-making.md) — packet curation vs. tool-using inquiry under partial logs, a three-arm diagnostic test, and keeping evaluation rule, judge competence, and framework prompting apart.
- **Test program:** [How can we test whether an agent improves its own methods?](./kb/notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) — discriminating comparisons for admission, targeted correction, criterion revision, and whole-loop net gain, plus a proposed first routing-check experiment.
- **Continual learning:** [Deployed systems can learn from feedback with fixed model weights](./kb/theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md), the [continual learning index](./kb/tags/continual-learning-README.md), the [learning theory index](./kb/tags/learning-theory-README.md), and the published ECSA 2026 paper and ASISAS 2026 slides in [Articles](./kb/articles/README.md).
- **Self-improving and reflective systems:** the [self-improving systems index](./kb/tags/self-improving-systems-README.md), the [improvement loop index](./kb/tags/improvement-loop-README.md), the [robust comparison index](./kb/tags/robust-comparison-README.md), [Commonplace as a reflective system](./kb/theory/evidence/commonplace-as-a-reflective-system.md), and [What an Automated Reviewer Should Measure](./kb/articles/what-an-automated-reviewer-should-measure.md) (draft).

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
