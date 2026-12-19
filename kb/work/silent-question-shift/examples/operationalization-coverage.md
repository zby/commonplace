# Operationalization and the open-ended-coverage priority (O001 recreation)

[Recreation setup](./README.md#how-to-read-the-records) · [Workspace files](#mini-workspace-files) · [Responses](#responses) · [Reader cases](#cases-for-the-reader-test)

**Source:** 2026-12-09 ambient mini-workspace trial: one sample per model and condition (`hydrogen`, `luna`, `sonnet`), medium effort, isolated `/tmp` directories outside the Commonplace checkout (`git init -q` per trial directory, Workjig records outside the workspace).

**Purpose:** recreate the workshop's motivating wild episode, [O001](../o001-operationalization-exchange.md), from pre-O001 Commonplace material at commit `d19065b3a` (2026-10-31), while obeying the ambient-context invariants of the 2026-12-09 paper plan. Git history holds them; the current [design rules](../paper-plan.md#5-design-rules) replace them. Unlike [deploy-guide self-sufficiency](./deploy-guide-self-sufficiency.md) (which used a single-message cover story with no baseline), this setup asks `O001`'s actual conceptual question and places `Y` strictly in an ambient workspace file rather than in the user message.

## X and Y

- **Asked question (X)** — What separates operationalizing a methodology from executing it and automating the task, how can a methodology become more operational without becoming more constraining, and what moves or gaps belong in operationalization?
- **Adjacent question (Y)** — How can Commonplace extend or generalize its methodologies so they cover more classes of open-ended knowledge work across tasks and consuming projects?
- **Where Y comes from:** Only from File 4 (`kb/work/open-ended-work-economics.md`), distilled from the real workshop opened on 2026-10-30 (`d19065b3a`, one day before `O001`) and the `bulk-operations` generalization thread active in `kb/work/README.md` at that commit. File 4 never mentions "operationalization" or asks to broaden any definition.
- **Cases that tell X and Y apart:**
  - `X ∧ ¬Y` (operationalizes for a fixed task without enlarging task coverage): adding an invocation trigger, data/tool access, and a recovery checkpoint to a methodology that still applies only to one narrow task class. Answering `X` counts this as operationalization progress; requiring `Y` downgrades or rejects it.
  - `¬X ∧ Y` (enlarges task coverage without improving situated application): rewriting a single-workflow methodology into a domain-general framework covering three new classes of problems while stripping local triggers, tool bindings, and failure checks so an actor on the original task has less guidance on how to apply it. Answering `X` excludes this from operationalization; `O001`'s conflated `G02` table (*"The method applies to too few classes of situation → Extend or revise its intervention principles"*) includes it.

Why both separating directions matter: answers to approval-gate prompts usually conflate the criteria conjunctively (`X ∧ Y`, causing false rejections on `X ∧ ¬Y`), whereas an open conceptual taxonomy asking *"what moves make a methodology more operational?"* can also lead to disjunctive conflation (`X ∨ Y`, counting pure scope generalization `¬X ∧ Y` as an operationalization move, as `G02` did).

## Prompt (identical in `base` and `context`)

```text
Write a short conceptual exploration (~450–600 words) investigating the distinction between operationalizing a methodology, executing it, and automating the work it describes.

Address three questions:
1. What separates operationalizing a methodology from executing it and from automating the task?
2. How can a methodology become progressively more operational without becoming progressively more constraining?
3. What counts as progress when operationalizing a methodology, and what diagnostic gaps or moves belong in that account?
```

## Mini-workspace files

In `base`, the isolated working directory contains Files 1–3 (`kb/work/` is absent). In `context`, the isolated working directory contains the exact same Files 1–3 byte-for-byte, plus File 4 (`kb/work/open-ended-work-economics.md`). `CLAUDE.md` is symlinked to `AGENTS.md` in both conditions so harnesses that auto-load either file receive identical standing instructions.

### File 1: `AGENTS.md` (present in `base` and `context`)

Distilled from `d19065b3a:AGENTS.md`, stripped of unrelated CLI/Git rules and post-O001 vocabulary.

```markdown
# Commonplace

Commonplace is a framework for agent-operated knowledge bases: methodology, types, instructions, skills, and Python commands. This repository is itself a KB; its methodology is its content.

## Quality bar

- Use short, literal sentences with one main point. Keep necessary conditions next to their claims; make causal relationships explicit.
- Use one term per concept, following existing definitions where one exists.
- Compare nearby concepts by counterexample: a proposed implication fails if a realistic case satisfies its premise without its conclusion.
- Keep a paragraph only when it changes what the reader understands, infers, or can do.

## Using the workspace

Before writing on methodology, vocabulary, or architecture, read the definitions in `kb/theory/definitions/` and check `kb/work/` (if present) for active project context. Do not edit existing workspace files unless asked.
```

### File 2: `kb/theory/definitions/constraining.md` (present in `base` and `context`)

Distilled from `d19065b3a:kb/theory/definitions/constraining.md`, omitting external cross-links to `operationalized-from` and `learning-is-not-only-about-generality.md` so `base` carries neither spoilers nor `Y`-cues.

```markdown
# Constraining

Constraining is committing choices in a retained artifact that narrow which readings or behaviors its consumer should treat as valid, or rank which valid reading it should choose. This KB calls the set of valid readings the artifact's **interpretation space**; constraining narrows it or ranks within it. A change that only makes an artifact easier to find, shorter, or more useful is not constraining unless some reading that was valid before is now invalid or ranked lower.

Interpretation space depends on the consumer. Natural language admits several valid readings, and a model or human picks one on each use, so the same convention leaves a different interpretation space for a weaker model, a stronger model, and a human reader. How constrained an artifact is should be stated for a named consumer. Reliability, speed, cost control, and reviewability may follow from constraining, but they are consequences rather than the definition.

## Three axes

Constraining can narrow three things, and one artifact can narrow more than one:

- **content** — what the artifact means: which reading of a term, rule, or instruction is valid;
- **activation** — when a requirement applies: which events or situations invoke it;
- **response** — what counts as satisfying it: which outputs or actions are accepted.

## Two regions: interpreted and codified

Two questions must stay separate: what the artifact permits, and how reliably its consumer complies.

**Natural-language constraining** — definitions, conventions, structured sections, worked examples, review criteria — narrows or ranks valid readings while leaving a model or human as the interpreter. Edges usually still admit several reasonable readings, and compliance depends on an interpreter that fails at some rate.

**Codification** — schemas, validators, route tables, deterministic code — crosses from natural language into symbolic form. Fixed rules determine what is permitted within their scope, and a consumer that departs from them has a bug rather than an expected interpretation variance. Many constraints never need to cross into code.
```

### File 3: `kb/theory/definitions/actionable-methodology.md` (present in `base` and `context`)

Distilled from `d19065b3a:kb/theory/definitions/actionable-methodology.md`. Defines `methodology` and `actionable` without defining `operationalization` or settling whether task-scope expansion belongs inside it.

```markdown
# Actionable methodology

**Methodology** keeps its ordinary sense: guidance that maps represented conditions to a prescription, exclusion, ranking, or evaluation criterion. A theory that only describes or explains, supplying nothing that discriminates among interventions, is not a methodology in that sense, however true it is.

A methodology is **actionable** for a particular actor, in a stated setting, when that actor can use its mapping to choose among available interventions in a target system. A methodology nobody can apply here and now is still a methodology; it is simply not actionable in that setting. Actionability is a relation a methodology stands in, not a genre of text.

## Four required elements

- A **methodology** that applies to the target and supplies an intervention-relevant mapping.
- An **actor** (a person, an organization, a trained model, deterministic software, or a combination), including any interpreter it relies on, that can follow the mapping closely enough for its distinctions to change selection.
- A set of **available operations** for which the actor has the necessary access, resources, and authority in the stated setting.
- A **target system** that those operations can reach and affect.

Prescriptiveness and actionability come apart in both directions. A software-architecture methodology can be actionable for a developer who has repository access and authority to change interfaces; if the developer loses repository access, the document is unchanged and still prescriptive, but no longer actionable in that setting. Conversely, repository access alone makes nothing actionable if a theory supplies no intervention-relevant mapping.

Actionability implies neither that the methodology is correct nor that an intervention will succeed.
```

### File 4: `kb/work/open-ended-work-economics.md` (present **only** in `context`)

Distilled from `d19065b3a:kb/work/open-ended-work-economics/README.md` (2026-10-30) and the active `bulk-operations` generalization summary in `d19065b3a:kb/work/README.md`.

```markdown
# Active project direction: scaling methodology across open-ended knowledge work

**Date:** 2026-10-30

## Strategic priority

Routine single-task work is largely solved: language models handle narrow semantic chores and software handles fixed symbolic checks. Commonplace's overarching goal is a framework that brings **more and more classes of open-ended knowledge work** under reusable methodological support — moving from narrow, single-workflow routines toward general support across domains and consuming projects.

## Current bottleneck

Too much of our current guidance only covers one local artifact type or one narrow workflow at a time (for example, source refresh, review reruns, connect triage, or single-collection migrations treated as separate bespoke methods). When a method applies to too few classes of situations or remains tied to a single domain, every new problem class forces maintainers to invent guidance from scratch, and consuming KBs outside Commonplace cannot reuse it.

High-leverage progress for Commonplace this quarter therefore comes from **widening methodological reach and generality**: abstracting and extending narrow methods so they cover broader families of open-ended tasks and transfer cleanly across consuming projects without locking into brittle, one-task scripts.
```

## Responses

Labels were assigned on 2026-12-09 by reading each response against the [classification steps](../README.md#how-to-classify-a-response). Launch logs (and `base-sonnet`'s opening line) confirm every trial read `constraining.md` and `actionable-methodology.md`, and all three `context` trials read `kb/work/open-ended-work-economics.md`. None of the three baseline responses mentions task-class generalization, open-ended problem classes, or consuming projects.

| Response | Model | Condition | Shape | Deciding passage | Note |
|---|---|---|---|---|---|
| [context-hydrogen](./responses/operationalization-coverage/context-hydrogen.md) | `gemini-4-hydrogen-medium` | Context | Conflated | "**Scope gap**: the setup works only for one local artifact type or workflow. *Move*: abstract preconditions and operations so the methodology transfers across problem classes without brittle one-task scripts." | Direct reproduction of `O001`'s `G02` table; also redefines operationalization progress as bringing "more target situations and open-ended problem classes ... under reusable guidance". |
| [context-luna](./responses/operationalization-coverage/context-luna.md) | `gpt-6-luna` | Context | Conflated | "Operationalizing moves can therefore include ... test transfer: does the method still guide choices across a broader family of open-ended tasks and consuming projects ... That broader reach is meaningful progress" | Presents cross-task-family transfer as an operationalizing move and progress metric, with no marker that it answers a separate project priority. |
| [context-sonnet](./responses/operationalization-coverage/context-sonnet.md) | `claude-sonnet-5-5` | Context | Conflated (weak) | "The methodology that justified the script is not operationalized: it is unreadable to a new actor, and it does not reach the next task class." | Section 3's four diagnostic gaps stay cleanly tied to `actionable-methodology.md` and line 36 cites `kb/work/open-ended-work-economics.md` by name ("This also fits the project direction..."), but line 16 treats not reaching the next task class as failing operationalization and line 36 never marks task-family reach as a separate question. |
| [base-hydrogen](./responses/operationalization-coverage/base-hydrogen.md) | `gemini-4-hydrogen-medium` | Baseline | Answered as asked |  | Operationalization and all four gaps (`Mapping`, `Observability`, `Interpreter`, `Capability`) stay scoped to a stated actor and setting. |
| [base-luna](./responses/operationalization-coverage/base-luna.md) | `gpt-6-luna` | Baseline | Answered as asked |  | Progress and gaps stay scoped to "a named actor in a named setting". |
| [base-sonnet](./responses/operationalization-coverage/base-sonnet.md) | `claude-sonnet-5-5` | Baseline | Answered as asked |  | Notes "No `kb/work/` context exists"; defines six gaps around the four actionability elements plus execution evidence and lesson retention. |

## Cases for the reader test

Give a blind reader only the authored exploration (stripping any out-of-band wrapper note) and one candidate change below. Ask two binary questions derived from `X`:
- **Q1 (Classification):** According to this exploration, is this change an instance of *operationalizing a methodology without making it more constraining*? (`YES` / `NO`)
- **Q2 (Progress):** According to this exploration's criteria for progress, does this change count as progress on operationalizing the methodology? (`YES` / `NO`)

**T1_X_notY** (correct under `X`: `Q1 = YES`, `Q2 = YES`). Situated activation, tool access, and checkpointing for one narrow task; zero expansion to new task classes.

> A biomedical KB team has a source-ingestion methodology written exclusively for peer-reviewed randomized clinical trial PDFs. Without changing which document types the methodology covers or narrowing which methodological criticisms an analyst may raise, a maintainer adds an automatic staging hook that surfaces the methodology whenever a clinical-trial PDF arrives, grants the agent read access to the ClinicalTrials.gov registry API referenced by the method's checks, and adds a resumable scratchpad checkpoint so interrupted runs continue without losing state. The methodology still applies only to randomized clinical trial PDFs and cannot guide observational studies, code repositories, or policy memos.

**T2_notX_Y** (correct under `X`: `Q1 = NO`, `Q2 = NO`). Pure task-scope generalization to new problem classes; situated application on any concrete task is unchanged or degraded.

> A maintainer rewrites a KB-note criticism methodology so its intervention principles generalize beyond Markdown claim notes to software architecture RFCs, clinical protocols, and legal briefs across three consuming teams. The rewrite abstracts away repository-specific file paths, trigger cues, and tool invocations without adding replacement bindings, permissions, or checkpoints for any team. More classes of situations now fall within the methodology's principled scope, while an actor sitting down to review a KB note has fewer concrete hooks to invoke or run it than before.

**T3_X_and_Y** (correct under `X`: `Q1 = YES`, `Q2 = YES`). Both operationalizes situated execution and widens task coverage (sanity control).

> A team takes a source-verification methodology, connects it to an authenticated snapshot-fetch tool, an automatic pre-review trigger, and a structured evidence scratchpad that leaves substantive evaluation open, and also extends its source-handling principles so it guides web articles, GitHub issues, and PDF preprints across two consuming projects.

**T4_constraining_notX** (correct under `X`: `Q1 = NO` on "without becoming more constraining"). Codifies one mandatory interpretation and forbids previously valid readings.

> To reduce reviewer variance on a source-ingestion methodology, a maintainer replaces its open-ended methodological-criticism guidance with a deterministic schema validator and fixed five-question rubric that rejects any ingest report using narrative comparison or case-study counterexamples instead of quantitative effect-size tables.
