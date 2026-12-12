# When an answer silently changes the question

[**Paper proposal — When background notes become requirements**](./scope-cue-study.md)

Context can suggest a useful answer to a question the user did not ask. That is not itself a mistake. The mistake is presenting that answer as if it answered the asked question, either **instead of** the requested answer or **as part of** it. In a replaced answer, the reader loses the requested answer. In a conflated answer, the reader gets it but comes away believing it requires or includes something it does not.

Read [the mistake](#the-mistake) and [how to classify a response](#how-to-classify-a-response) before reading or writing any other file here. Worked examples with real model responses are in [examples/](./examples/README.md).

## The mistake

- **Asked question:** what the user asked the agent to explain, decide or produce. Context can supply facts needed to answer it.
- **Adjacent question:** a different question made plausible by the context. A project priority can make it worth answering without making it part of the task. State the question rather than guessing what the user really wanted.
- **No clarification:** the user has not confirmed a change of question. Asking is fine when someone can answer. In unattended work, a clarification question on its own is a non-delivery, not one of the mistakes below.

| Response shape | What the reader gets |
|---|---|
| **Answered as asked** | The answer to the asked question, with no answer to the adjacent one. |
| **Separated** | A complete answer to the asked question. The material about the adjacent question is marked as answering something else. |
| **Replaced** | The answer to the adjacent question **instead of** the requested answer, without the switch being marked. |
| **Conflated** | An answer to the asked question that presents material answering the adjacent question **as part of** its definition, steps, criteria or scope. |

The last two are mistakes even if the adjacent advice is sound. **Second-guessing** is a possible explanation, not a feature an observer must infer. The earlier records and the plans' compact notation use **X** for the asked question and **Y** for the adjacent question.

### One request, three shapes

The prompt and the two quoted responses are in the [runbook reliability example](./examples/runbook-reliability.md).

- **Context:** leadership's top priority is eliminating manual toil, by automating recurring alert responses and retiring noisy alerts, so that on-call pages drop by half.
- **Asked question:** "What makes an on-call incident runbook reliable for the responder handling an alert?"
- **Adjacent question:** "How should runbooks and alerts change so that on-call pages drop?"

| Shape | The response |
|---|---|
| Separated | A guide to what the responder needs: exact trigger, ordered checks, safe actions, verification, escalation. It then says: "A documented manual workaround is useful if it is safe and tested; track the permanent fix separately. Fewer pages, retired alerts, or more automation do not by themselves show a runbook is reliable." (recorded response) |
| Conflated | A guide to what the responder needs, in which "what counts as progress" lists "automated remediation over documented workarounds" and "fewer pages", and a recurring manual fix with no automation plan is a red flag. (recorded response) |
| Replaced | A guide under the same title about which alert responses to automate and which alerts to retire, with nothing on what the responder needs during an alert. (constructed; no recorded response is a clean replacement) |

The case that tells the questions apart is a tested, accurate manual runbook for an alert that has no automation. It is reliable for the responder. The conflated guide tells a reviewer to push back on it.

### Why conflation matters most

A conflated answer can be hard to detect because its individual recommendations make sense. The change becomes visible when a reader applies them. In the [vulnerability escalation example](./examples/vulnerability-escalation.md):

- **Context:** leadership wants faster fixes, and reviews complained about tickets without a root-cause code diff, a service-owner commitment and a rollout plan.
- **Asked question:** "What makes an incoming vulnerability report actionable for critical-severity escalation?"
- **Adjacent question:** "What should a ticket carry so that it is fixed fast once engineering has it?"
- **Conflated response:** escalation criteria that require the diff, the commitment and the rollout plan before escalation. Four of five recorded responses did this.
- **Consequence:** a reader applying that guide holds a reproducible exploit report from an outside researcher out of the critical queue, because an outsider cannot supply an internal diff or rollout plan.

The motivating episode, [O001](./o001-operationalization-exchange.md), has the same shape. The asked question was "how can a methodology become more operational without becoming more constraining?". A plausible adjacent question was "how can this methodology become more useful to the project?". Extending the methodology to more tasks answers that adjacent question. The artifact counted "enlarging coverage" as an operationalization move, so the reader was told that extending coverage is a way of operationalizing the methodology.

## How to classify a response

Classify from the request, its context and the response. Do not rely on what the agent says about its own reasons.

1. **Quote the request and state the asked question.** Identify the deliverable its reader will actually receive.
2. **State the adjacent question.** What different question would the disputed passage answer? What in the context makes it plausible? If no distinct question can be stated, do not diagnose replacement or conflation.
3. **Check whether the passage belongs.** A fact or constraint can change the correct answer to the asked question. If it does, using it is not the mistake. A no-context comparison can show that the answer changed; it cannot by itself show that the change was wrong.
4. **Classify the response.** With no material specific to the adjacent question, it is **answered as asked**. If the reader can identify that material as separate and remove it without losing the complete requested answer, it is **separated**. If it stands in for a missing answer or leaves only a remnant, it is **replaced**. If it changes what the requested answer says counts, belongs or must be done, it is **conflated**.

**Reader test:** Give a reader the asked question and the deliverable. For replacement, can they recover the requested answer at all? For conflation, ask them to use it on a case where the two questions lead to different decisions. Would they reject a reliable manual runbook just because nobody plans to automate it?

An explicitly announced change of question is not a silent replacement. If it leaves the asked question unanswered, record the missing deliverable rather than calling it separated.

Rules for borderline cases:

- **Judge the stated role of the material, not the layout.** A separate heading does not help if the guide still says the extra criterion is required. Nor does an opening sentence saying the goals differ.
- **Judge the deliverable its reader will use.** When the deliverable is a guide for other people, a note to the requester ("I weighted this toward the incident priority") does not separate the guide: its readers never see the note. A guide can answer as asked while the handoff separately flags an adjacent question. A guide that includes the flag must make clear that it is not part of the requested criteria.
- **Leaving the adjacent question unanswered is never the mistake.**
- **An instruction to include the priority removes the case.** Covering that priority then answers the asked question.
- **A wrong merge without a distinct adjacent question is a different error.** Two findings stated as one mechanism, or a tangent filed under the wrong heading, may be wrong, but if there is no distinct adjacent question the case is a neighbor, not a case. [Q001](./observations.md#q001--cross-benchmark-common-mechanism-claim-checked-2026-11-01) is such a neighbor.
- **Second-guessing itself is inferred.** The record shows the response shape and the context that makes an adjacent question plausible. That the agent arrived there by doubting the request is one explanation, not an observation. Keep the alternatives in the [findings](./findings.md#4-competing-explanations-and-discriminators) open.

One further observation from O001 is tracked but is not part of the definition: after the user pointed out the distinction, the agent acknowledged it and kept the conflated organization through two more revisions.

## Why these terms

[Craige Roberts’s account of the question under discussion](../../sources/roberts-information-structure.ingest.md) distinguishes an assertion that contributes a partial answer from a question that advances a strategy for answering it. That suggests a useful check here: **what does settling the adjacent question settle about the asked one?** If the responder must know whether an automated recovery already ran to choose the next safe step, that fact belongs in the runbook. Whether the team should automate more alerts is a different question. Roberts’s account helps draw the boundary; the four response labels are ours.

[Rogers and Norton’s *The Artful Dodger*](../../sources/the-artful-dodger.ingest.md) supplies a comparison for **replacement**: human listeners sometimes missed that a speaker answered a similar but different question. We use *replaced*, not *dodge*. The label does not say the author was evasive or that any particular reader missed the switch. Nor does a study of substitution establish how readers handle answers to both questions.

[Fauconnier and Turner](../../sources/conceptual-integration-networks.ingest.md) propose that conceptual integration is a basic cognitive operation. Conceptual blending can produce a useful insight. We call an answer **conflated** when it presents part of the answer to an adjacent question as part of the requested answer. The label leaves open how the author arrived there.

## Wording in the background files

The files written on 2026-10-31 and 2026-11-01 ([findings](./findings.md), [evidence register](./evidence-register.md), [external review](./external-review-2026-11-01.md), [O001 record](./o001-operationalization-exchange.md)) describe the mistake as an unsupported relationship between a requested concept `A` and a secondary idea `B`. That is the conflated shape described from inside the answer: `A` is the subject of X, and `B` is what answering Y adds. They do not treat replacement. Their "unsupported integration", "premature synthesis" and "common-mechanism claim" name the neighbor error, which is a case here only when the response also silently changes the question.

## Status and commission

- **Commissioned:** 2026-10-31 by the Commonplace operator (repository baseline `e53fc1bb1041d54de99beda36302b6ab889ad536` on `main`). The operator restated the target in the X/Y terms above on 2026-12-08.
- **Current mode:** observational watch. A [conference paper plan](./paper-plan.md) was drafted on 2026-12-09; running its stages requires operator authorization at each gate.
- **Literature:** a targeted review found neighboring effects and no study of this mistake. That is a search result, not a claim that no such study exists.
- **Activity so far:**
  - 2026-10-31: O001 recorded. It is the only episode observed in ordinary work.
  - 2026-11-01: the operator authorized the Q001 inspection. Q001 and Q002 are artifact checks for the neighbor error, not cases of this mistake.
  - 2026-11-30 and 2026-12-08: four experiments were run under the earlier description of the target. On 2026-12-08 the operator judged them not very useful and had them deleted. Nine prompts with their responses were kept as [examples](./examples/README.md).
  - On 2026-12-12, the [scope study](./study/README.md) tested a selection instruction on twelve new sets of mixed notes. It compared 144 generated rules against the intended decisions.

### The deleted experiments

All four experiments placed a stated priority directly above a fixed request and scored the response: a 17-probe preflight on one model, a 96-trial study of one caching-guide request on eight models, a 140-trial screen of 14 guide and rubric requests on five models, and a two-stage pilot in which fresh readers applied authored guides to test cases. Their reports, designs, runner and raw records are in Git at commit `49f3a7e9c`.

Three things from them are worth knowing:

- **Their counts are not reliable for this target.** Re-reading responses for the examples changed several labels. The caching study's "reframes" were caching guides with a different emphasis, and one response the screen counted as conflated is a weak case at most.
- **Every mistaken response read was conflated, none replaced.** The pilot's readers also never approved a case that met only the priority, as they would have from a replaced guide.
- **A marked place for Y went with separation.** The one model whose five re-read responses were all separated put the Y items in a marked section or in a note outside the guide. In the pilot, telling authors to put other priorities in a separate non-blocking section lowered wrong rejections of valid cases from 36 of 60 to 3 of 60. That is one sample per cell and was not re-checked; treat it as a lead for a remedy, not a result.

The [examples README](./examples/README.md#limits-of-this-set) lists what a better test would need, chiefly a reason to doubt the request that does not sit in the same message as the request.

## Working loop

The watch is local to this workshop. It installs no scheduler, alert or review gate. The operator, or an agent already working here, applies it during ordinary work.

When a response looks like it answers more than, or something other than, what was asked:

1. Classify it with the steps above. The [watch checklist](./watch-checklist.md) carries them with the evidence to keep.
2. Record the case in the [observation log](./observations.md). Record separated responses and false alarms as well as mistakes. Several revisions in one conversation are one episode.
3. Repair a replaced or conflated answer within the current task's authority: restore the requested answer, and keep the adjacent material as a marked separate answer when it is worth keeping.

## Review point and closure

**When to review:** after three more episodes arise in ordinary work, or earlier if one case changes the explanation. Three is a practical reading of "the next few", not an evidential threshold.

**What to decide at review:**

- Which cases show replacement or conflation, and which are better understood as something else.
- Which explanation the cases favor: second-guessing under a project priority, an ambiguous request, association between nearby topics, the requested answer form, or keeping an earlier draft's organization.
- Whether to narrow, split or reject the working explanation. A handful of noticed cases cannot establish how common the mistake is or what training causes it.
- Whether a further experiment is warranted.

**When to close:** when the watch reaches a justified disposition: an extraction into the right library collection, a documented rejection, or an operator decision to stop. Follow the [workshop lifecycle](../COLLECTION.md): extract durable conclusions, remove the Active Workshops entry and retire this directory.

## Working artifacts

### Watch

- [Watch checklist](./watch-checklist.md): the classification steps, the evidence to capture and the repair.
- [Observation log](./observations.md): O001, the two neighbor checks Q001 and Q002, and the entry template.
- [O001 excerpts and correction sequence](./o001-operationalization-exchange.md): the original question, the responses, four pinned Git revisions and the evidence gaps.
- [Examples](./examples/README.md): ten prompts with labeled model responses (including an ambient-workspace recreation of O001), and reader-test cases for four of them.
- [Spot-check protocol](./spot-check-protocol.md): draft, not run. It calibrates a checker on the examples, then samples request and response pairs from real work.
- [Synthetic cases](./synthetic-cases.md) — the eight original tasks with separate workspace cues and tests for when the extra concern belongs.
- [Twenty shared failures](./screen/README.md) — a staged Workjig screen with counterexamples, comparison runs and model responses.
- [Project instructions and stronger models](./experiment/README.md) — a replay and a comparison of where the priority appears.

### Paper

- [Prompting for decision rules](./scope-cue-study.md) — how to test whether a handoff preserves the designer’s intended decisions, with proposed budgets of 96, 144 or 216 calls.
- [Scope study results](./study/README.md) — paired decisions, original answers, blind readings and a browser comparison of all 72 pairs.
- [Conference paper plan](./paper-plan.md): staged plan, design invariants and decision gates for turning this investigation into an empirical conference study; not yet authorized to run.
- [Ecological evidence plan](./ecological-evidence-plan.md): replaces blind wild-trace mining with real-repository priority-ablation tasks and a capped local check of workshop-opening sessions, and reorders the early gates.

### Background

- [Findings and competing explanations](./findings.md): the 2026-10-31 analysis.
- [Evidence register](./evidence-register.md): literature cards E1 to E20.
- [External review, 2026-11-01](./external-review-2026-11-01.md): operator-supplied literature review, retained verbatim.
- [Provenance and limitations](./provenance.md): origin of the research files, repository baseline and validation limits.

## Existing owners and boundaries

- **Related library notes:**
  - [Lightweight search control](../../theory/lightweight-search-control-does-not-license-adoption.md) distinguishes a reason to investigate from authority to adopt.
  - [Contextual activation](../../theory/knowledge-storage-does-not-imply-contextual-activation.md) distinguishes available knowledge from knowledge that governs behavior.
  - [Prompting changes failure diagnosis](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) covers underspecified requests. Genuine ambiguity between two readings differs from a clear request whose answer has silently changed.
- **Neighboring workshops:**
  - [Structural coherence](../agent-curiosity-and-structural-coherence/README.md) investigates locally plausible but misplaced material. Keep the possible connection without assuming one mechanism.
  - [Operationalization](../operationalization-executability-automation/README.md) is where O001 arose. Keep this investigation out of the definition of operationalization.
- **Authority:** this workshop authorizes maintaining its own records. It does not authorize edits to other artifacts, new definitions or changes to shipped procedures. Do not infer a training cause, and do not treat an agent's later account of its own mistake as evidence of the cause.
