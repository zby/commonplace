# Consumption paths and channels

18 December 2026. The [cost note](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) prompted this review. The [behavioral authority definition](../../theory/definitions/behavioral-authority.md#scope) holds the wording decision. Commit `36336cfb1` applied it to the definition, the note and [its brief](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.brief.md).

Use **consumption path** for the route by which an operative part reaches and acts on a consumer. Use **channel** for the field alongside consumer and force at one step. If a harness puts a rule into every prompt instead of waiting for a lookup, the consumption path changes. The model can still receive the rule through prompt assembly and interpret it as natural language. The [representational form](../../theory/definitions/representational-form.md) then stays the same.

## What changed in the wider sweep

The search covered Markdown in `kb/theory/`, `kb/reference/` and `kb/instructions/`. Before `36336cfb1`, only the cost note and its brief used “delivery channel” in those directories.

The initial search matched 25 files at `36336cfb1`. The first pass edited 18. Fable’s review found three more occurrences where a Markdown link separated “authority” from “path”. Two were in files already counted. The expanded search below matched **26 files before the wider sweep and 10 afterwards**. The sweep edited **21 files** across theory and reference. Two additional edits in notes and tags are listed separately below. No file in `kb/instructions/` matched.

The sweep changed prose only. It preserved titles, filenames, controlled values, analysis records and code.

| Where | What changed |
|---|---|
| [Operative change](../../theory/definitions/operative-change.md), [self-improving system](../../theory/definitions/self-improving-system.md), [proposal-selection loop](../../theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md), [omitted functions](../../theory/an-omitted-loop-function-and-a-frozen-one-need-different-repairs.md), [selected outputs](../../theory/selecting-an-llm-output-fixes-a-result-not-its-interpretation.md) | Name the consumption path through which a retained change can affect later behavior. To establish an operative change, show that it persisted over the declared horizon and affected later behavior through that path. |
| [Artifact analysis](../../theory/axes-of-artifact-analysis.md), [the four fields](../../theory/the-four-field-record-exposes-an-efficiency-security-and-sovereignty.md), [authority and admission](../../theory/a-consumption-channel-delivers-force-without-the-history-that.md), [the decomposition proposal](../../theory/proposals/revise-behavioral-authority-decomposition.md) | Distinguish the whole path from a record of one step. The proposal still leaves open how to record stages and applicability. |
| [Citing retained theory](../../theory/citing-retained-theory-at-the-decision-point-is-a-mediation-trace.md), [crystallized reasoning](../../theory/system-definition-artifacts-are-crystallized-reasoning-under-context.md), [behavioral authority](../../theory/definitions/behavioral-authority.md#scope) | A citation documents one step. The record describes the consumer, channel and force at that step. A channel can confer force without checking authorization. |
| [Promotion](../../theory/promotion-selects-for-unreliable-activation-and-the-regress-ends-only.md), [instructions and content](../../theory/llm-context-interprets-instructions-and-content-through-one-medium.md), [documentation](../../theory/documentation-generates-the-system-rather-than-describing-it.md), [Commonplace doctrine](../../reference/definitions/commonplace-doctrine.md) | Name the path or describe how the consumer uses the content. Preserve the conditions under which the content takes effect. |
| [Commonplace reflection](../../theory/evidence/commonplace-as-a-reflective-system.md), [scope and triggers](../../theory/evidence/consumer-channel-and-force-can-stay-fixed-while-the-governed-use.md) | Align the descriptions of the audited paths. The original audit remains intact. |
| [Verification banner](../../reference/proposals/a-reader-facing-banner-for-user-verification.md), [installed package](../../reference/proposals/reusable-commitment-support-across-kinds-of-knowledge-work.md), [shared criteria](../../reference/proposals/shared-analysis-contract-conformance.md) | Describe what raw-file readers see, name the installed package and skills directly, and identify the reviewer's consumption path for a criterion. |

## How to interpret the remaining matches

Run these commands from the repository root. The first search lists the baseline files and the second lists current matches. Both include link targets and phrases where a Markdown link ends after “authority” and “path” follows the link.

```sh
pattern='\b(delivery[ -](channel|path)|authority(\]\([^)]*\))?[ -]path|consumption[ -]channel|binding path|delivery and selection path)s?\b'
git grep -ilE "$pattern" 36336cfb1 -- 'kb/theory/*.md' 'kb/reference/*.md' 'kb/instructions/*.md'
rg -il -g '*.md' "$pattern" kb/theory kb/reference kb/instructions
```

These line-based searches miss phrases split across lines. They also omit the hyphenated historical name “binding-path audit” in [the note on content taxonomies](../../theory/a-universal-knowledge-framework-demotes-content-taxonomies-to-defaults.md). Five of the ten files that still match also received edits.

- **Three governance uses.** “Authority path” concerns [which writes establish canonical state](../../theory/files-defer-centralized-schema-commitment-until-invariants-stabilize.md), [who is accountable for delegated authority](../../theory/intent-framed-delegation-is-a-control-regime-not-a-short-prompt.md) or [whether a candidate can influence its own admission](../../theory/machinery-persists-by-warrant-not-position-in-a-reflective-loop.md). Replacing it with “consumption path” would obscure those questions.
- **Seven title or link matches.** The [note on force and admission](../../theory/a-consumption-channel-delivers-force-without-the-history-that.md) keeps its title and six files cite it. The title names the channel through which a consumer gives content force at one step. The description and the definition’s link now make that reading explicit. No rename is pending.
- **One of those six citing files** is the behavioral authority definition. It also names “delivery channel” and “delivery path” as examples of wording to avoid for the whole route.

## Follow-up outside the three directories

Fable’s second review identified two related pages. The [failure modes tag](../../tags/failure-modes-README.md) now distinguishes alternative consumption paths from the channel that confers force at a particular step. The [agent memory checklist](../../notes/checklist-for-agentic-memory-systems.md#activate-behavior-changing-memory) asks which consumption path brings a lesson to the agent and what triggers it. These were targeted edits. The search counts above exclude both collections.

## Analysis framework and comparisons left for separate review

The [analysis record instructions](../../agentic-system-analyses/instructions/agentic-analysis-records.md) and the [workflow](../../agentic-system-analyses/types/agentic-system-workflow-report.md), [runtime](../../agentic-system-analyses/types/agentic-system-runtime-report.md), [epistemic](../../agentic-system-analyses/types/agentic-system-epistemic-report.md) and [memory](../../agentic-system-analyses/types/agentic-system-memory-report.md) report types use related terms. Keep the shared heading `Behavioral-authority paths` and `BAP-*` identifiers. Schemas check the heading and records refer to those identifiers. A later prose review can examine “delivery path” in [method maintenance](../../agentic-system-analyses/instructions/maintain-analysis-method.md) and “delivery channel” and “consumption channel” in the [memory report type](../../agentic-system-analyses/types/agentic-system-memory-report.md) without renaming those fields. Review the [memory comparison table](../../agentic-systems/comparisons/memory/memory-systems-table.md) alongside its source records before changing terminology there.
