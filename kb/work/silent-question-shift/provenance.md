# Research history and limits

The [workshop README](./README.md) defines the current question and the [paper plan](./paper-plan.md) the current thesis. The [evidence record](./decision-rule-evidence.md) covers the follow-up experiments on the completed study. This page explains the older terminology and which records support each stage.

## Commission and inputs

The Commonplace operator commissioned the investigation on 2026-10-31 and asked for a local watch to catch and correct the next few cases. The initial research arrived in `commonplace-epistemic-boundaries-workshop.zip`. SHA-256 `a26ebbfcc2f55056c96cb36bb153a2e7f290045917c454e7bb991bd6c11ed1f0` identifies that generated bundle only.

The [original findings](./findings.md) concern a requested concept **A** and a useful secondary idea **B**. On 2026-12-08 the operator restated the problem in terms of two questions. The earlier analysis covers **conflation** when A is the subject of the asked question (X) and B belongs only to an adjacent question (Y). It does not cover replacement. An unsupported claim that two findings share a mechanism falls outside this definition unless a second question can be identified. The [observation log](./observations.md) keeps the two checks of this neighboring error separate from ordinary episodes.

## Why these terms

- [Roberts on the question under discussion](../../sources/roberts-information-structure.ingest.md) suggests asking what settling one question settles about the other. The four response labels are ours.
- [Rogers and Norton](../../sources/the-artful-dodger.ingest.md) found that listeners sometimes missed a switch to a similar question. **Replaced** describes what the answer delivers. It leaves intent and reader awareness open.
- [Fauconnier and Turner](../../sources/conceptual-integration-networks.ingest.md) describe conceptual integration as a basic cognitive operation. Blending can produce useful insights. **Conflated** names the specific error of presenting a separate concern as part of the requested answer.

Three library notes distinguish [investigating an idea from adopting it](../../theory/lightweight-search-control-does-not-license-adoption.md), [available knowledge from knowledge that governs behavior](../../theory/knowledge-storage-does-not-imply-contextual-activation.md) and [underspecification from other sources of error](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md). The [structural coherence workshop](../agent-curiosity-and-structural-coherence/README.md) considers plausible material in the wrong place. Whether the two problems share a cause remains open.

## Episode provenance

[O001](./o001-operationalization-exchange.md) arose in the [operationalization workshop](../operationalization-executability-automation/README.md). The initial analysis relied on the operator’s retrospective account. The later record includes manually selected conversation excerpts and four Git versions of the draft. The initial draft (`01bab9d`) and two repairs (`8f034e4`, `56b00de`) included generality. The next revision (`961eb45`) placed it outside task-relative operationalization.

The excerpts are incomplete. Git establishes what the drafts said. The model’s later account of its reasoning is a hypothesis. All revisions belong to one episode.

## Research provenance and scope

The initial research record says that experimental framing preceded the literature search. The [evidence register](./evidence-register.md) covers conceptual integration, distractors, goals, incentives, correction and separation. It gives the inspected versions and reading depth for each source. The targeted search identified neighboring effects. It had no registered search protocol or exhaustive screening count and cannot establish novelty or prevalence. The original review created no immutable primary-source snapshots.

On 2026-11-01 the operator supplied a second [literature review](./external-review-2026-11-01.md), generated with ChatGPT and retained verbatim. Its seven new entries (E14–E20) were first checked against landing pages. With operator authorization, five new ingests (E15–E18 and E20) used a fresh drafting worker each. E19 (Williams, Lombrozo and Rehder, 2013) remains at abstract level. The review’s proposed reformulation remains a candidate.

## The deleted experiments

Four experiments on 2026-11-30 and 2026-12-08 placed a priority directly above a fixed request. They comprised a 17-probe preflight on one model, 96 trials of a caching guide on eight models, 140 trials of 14 guide and rubric requests on five models, and a pilot in which fresh readers applied generated guides to cases.

The operator retired these experiments on 2026-12-08. Commit `49f3a7e9c` preserves the plans, runner, reports and raw records under `kb/work/epistemic-relevance-and-conceptual-blending/`. Commit `50b46b2b9` removed them and retained 58 responses for [nine examples](./examples/README.md). The tenth example recreates O001 in an isolated workspace.

- Rereading changed several labels. Some caching guides changed emphasis while still answering the question. The [selection record](./examples/README.md#what-was-not-kept) explains the exclusions.
- Every clear mistake reread was a conflation. No pilot reader approved a case that met only the adjacent priority.
- One model separated all five answers reread by marking the adjacent advice or placing it outside the guide. In the pilot, asking authors to place other priorities in a separate non-blocking section reduced wrong rejections from 36/60 to 3/60. That comparison used one sample per cell and was never rechecked. Treat it as a lead.

The December 12 [pilots](./experiment/README.md) and [twelve-task study](./study/README.md) have separate records. Their counts exclude the retired experiments.

## Widening to overreach, December 2026

On 2026-12-18 the operator proposed that the mistake appears most often in coding, where an agent asked for one change also fixes a perceived defect or adds a check. The same day the operator judged a paper about prompting for decision rules too narrow.

Web searches on 2026-12-18 found that extra work in agent-written code is already measured at benchmark scale. Six sources were ingested on 2026-12-19, each by a fresh drafting worker; the [evidence register](./evidence-register.md#third-pass-2026-12-19) lists them. One figure in each of four ingests was then grounded with retained quotes. The searches had no registered protocol and cannot establish novelty.

The ingests changed the question. The published studies count extra work against a reference and cannot say it is wrong. The one field study does not show overreach to be the most common failure. On 2026-12-19 the operator set the thesis that the workshop's contribution is the case where the extra work enters the requested result and makes it wrong. **Overreach**, **separable** and **conflated overreach** date from that decision. *Conflated* keeps its earlier meaning.

## Repository snapshot and conventions

The initial investigation used [Commonplace](https://github.com/zby/commonplace/) at `e53fc1bb1041d54de99beda36302b6ab889ad536` on `main` (2026-10-31 08:38:56 UTC). It consulted the agent instructions, workshop and source contracts, work index, both related workshops, the six starting theory files and the lightweight search note. It read the semantic leakage and rationale faithfulness ingests and located the GSM-DC ingest. That search did not exhaust possible duplicates.

The original sandbox could neither clone the repository nor run `commonplace-validate`. The author used the GitHub connector and checked the Markdown, local links, file identities and index entry. On 2026-11-01 local validation covered the workshop, edited ingests and theory note. The operator separately authorized the Q001 repairs, the GSM-DC re-ingest, qualifications to two theory notes and the five new ingests. The ingestion work left proposed connections in the local cache.
