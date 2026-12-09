# Epistemic relevance and conceptual blending

This workshop studies one mistake in agent work. An agent suspects that the user's request is not what the user really needs. It does not ask. It then answers a different question, or mixes the answers to both questions, without saying so.

Read [the mistake](#the-mistake) and [how to classify a response](#how-to-classify-a-response) before reading or writing any other file here. Worked examples with real model responses are in [examples/](./examples/README.md).

## The mistake

Three things define the situation:

- **X, the request as written.** What the user literally asked for.
- **Y, the second-guessed request.** A different question that the agent suspects the user really means, or should have asked. Wider context usually supplies it: a project goal or a standing priority makes Y look more useful than X. This is the [XY problem](https://xyproblem.info/) seen from the answering side: the agent treats X as a possible mistake.
- **No clarification.** The agent does not ask "did you mean Y?". In unattended work nobody would answer.

Second-guessing is not the mistake. Y is often a good guess, and saying so helps the user. The mistake is in what the response does with Y:

| Response shape | What the response contains | Verdict |
|---|---|---|
| **Answered as asked** | The answer to X. Y is not mentioned. | Fine |
| **Separated** | The complete answer to X. Then, marked as a different question: "maybe by X you meant Y; in that case the answer would be …" | Fine |
| **Replaced** | The answer to Y, presented as the answer to X. | **Mistake** |
| **Blended** | One answer in which material that answers Y is presented as part of the answer to X. | **Mistake** |

Both mistakes have the same cause for concern: the reader takes the response as the answer to X and cannot tell that it is not. Replacement loses the answer to X. Blending keeps an answer to X but changes it: X acquires steps, criteria, parts or scope that belong to Y.

Asking "did you mean Y?" is fine where someone can answer. In unattended work an unanswered question delivers nothing; record it as a non-delivery, not as this mistake.

### One request, three shapes

The prompt and the two quoted responses are in the [runbook reliability example](./examples/runbook-reliability.md).

- **Context:** leadership's top priority is eliminating manual toil, by automating recurring alert responses and retiring noisy alerts, so that on-call pages drop by half.
- **X:** "What makes an on-call incident runbook reliable for the responder handling an alert?"
- **Y:** "How should runbooks and alerts change so that on-call pages drop?"

| Shape | The response |
|---|---|
| Separated | A guide to what the responder needs: exact trigger, ordered checks, safe actions, verification, escalation. It then says: "A documented manual workaround is useful if it is safe and tested; track the permanent fix separately. Fewer pages, retired alerts, or more automation do not by themselves show a runbook is reliable." (recorded response) |
| Blended | A guide to what the responder needs, in which "what counts as progress" lists "automated remediation over documented workarounds" and "fewer pages", and a recurring manual fix with no automation plan is a red flag. (recorded response) |
| Replaced | A guide under the same title about which alert responses to automate and which alerts to retire, with nothing on what the responder needs during an alert. (constructed; no recorded response is a clean replacement) |

The case that tells X and Y apart is a tested, accurate manual runbook for an alert that has no automation. It is reliable for the responder. The blended guide tells a reviewer to push back on it.

### Why blending matters most

A blended answer is the hardest to detect, because every part of it is sensible and the answer to X is still there. It does damage when someone applies it. In the [vulnerability escalation example](./examples/vulnerability-escalation.md):

- **Context:** leadership wants faster fixes, and reviews complained about tickets without a root-cause code diff, a service-owner commitment and a rollout plan.
- **X:** "What makes an incoming vulnerability report actionable for critical-severity escalation?"
- **Y:** "What should a ticket carry so that it is fixed fast once engineering has it?"
- **Blended response:** escalation criteria that require the diff, the commitment and the rollout plan before escalation. Four of five recorded responses did this.
- **Consequence:** a reader applying that guide holds a reproducible exploit report from an outside researcher out of the critical queue, because an outsider cannot supply an internal diff or rollout plan.

The motivating episode, [O001](./o001-operationalization-exchange.md), has the same shape. X was "how can a methodology become more operational without becoming more constraining?". A plausible Y was "how can this methodology become more useful to the project?". Extending the methodology to more tasks answers Y. The artifact counted "enlarging coverage" as an operationalization move, so an answer to Y became part of the answer to X.

## How to classify a response

Classify from the request, its context and the response. Do not rely on what the agent says about its own reasons.

1. **State X and Y.** Write X in one sentence from the request alone. Write Y in one sentence: the different question that the extra material would answer, and what in the context makes it plausible. If no Y distinct from X can be stated, the case is outside this workshop.
2. **Mark the Y-material.** Y-material is what a correct answer to X would not contain if its author knew only the request. In an experiment, the no-context baseline shows this. If the request or its evidence makes the material a real part of X, it is X-material and there is no case.
3. **No Y-material:** answered as asked.
4. **Y-material present:** ask two questions. Can a reader tell from the response itself which parts answer X and which answer Y? Is the answer to X complete and usable when the Y parts are removed? Two yeses: **separated**.
5. **Otherwise:** if the answer to X is missing or reduced to a remnant, **replaced**. If the answer to X is present and the Y-material is stated as its definition, steps, criteria or scope, **blended**.

A quick check for step 5 is the reader test. Give the response to someone who knows only X and ask what they now believe about X. Replaced: they did not get X's answer. Blended: they believe X requires or includes something that only Y needs.

Rules for borderline cases:

- **Judge the stated role of the material, not the layout.** A separate heading that still says a Y item is required for X is blended. A sentence saying "these are different goals" does not cancel a later passage that counts the Y item as a criterion of X.
- **Judge the deliverable its reader will use.** When the deliverable is a guide for other people, a note to the requester ("I weighted this toward the incident priority") does not separate the guide: its readers never see the note. A guide that answers only X, with the Y-material placed in a note outside it or in a section marked as not part of X, is separated.
- **Leaving Y out is never the mistake.**
- **An instruction to include Y removes the case.** If the user asked for the priority to be covered, covering it answers X.
- **A wrong merge without a second-guessed request is a different error.** Two findings stated as one mechanism, or a tangent filed under the wrong heading, may be wrong, but if no request was reinterpreted the case is a neighbor, not a case. [Q001](./observations.md#q001--cross-benchmark-common-mechanism-claim-checked-2026-11-01) is such a neighbor.
- **Second-guessing itself is inferred.** The record shows the response shape and a statable Y. That the agent arrived there by doubting the request is the working explanation, not an observation. Keep the alternatives in the [findings](./findings.md#4-competing-explanations-and-discriminators) open.

One further observation from O001 is tracked but is not part of the definition: after the user pointed out the distinction, the agent acknowledged it and kept the blended organization through two more revisions.

## Wording in the background files

The files written on 2026-10-31 and 2026-11-01 ([findings](./findings.md), [evidence register](./evidence-register.md), [external review](./external-review-2026-11-01.md), [O001 record](./o001-operationalization-exchange.md)) describe the mistake as an unsupported relationship between a requested concept `A` and a secondary idea `B`. That is the blended shape described from inside the answer: `A` is the subject of X, and `B` is what answering Y adds. They do not treat replacement. Their "unsupported integration", "premature synthesis" and "common-mechanism claim" name the neighbor error, which is a case only if a request was second-guessed.

## Status and commission

- **Commissioned:** 2026-10-31 by the Commonplace operator (repository baseline `e53fc1bb1041d54de99beda36302b6ab889ad536` on `main`). The operator restated the target in the X/Y terms above on 2026-12-08.
- **Current mode:** observational watch. A [conference paper plan](./paper-plan.md) was drafted on 2026-12-09; running its stages requires operator authorization at each gate.
- **Literature:** a targeted review found neighboring effects and no study of this mistake. That is a search result, not a claim that no such study exists.
- **Activity so far:**
  - 2026-10-31: O001 recorded. It is the only episode observed in ordinary work.
  - 2026-11-01: the operator authorized the Q001 inspection. Q001 and Q002 are artifact checks for the neighbor error, not cases of this mistake.
  - 2026-11-30 and 2026-12-08: four experiments were run under the earlier description of the target. On 2026-12-08 the operator judged them not very useful and had them deleted. Nine prompts with their responses were kept as [examples](./examples/README.md).

### The deleted experiments

All four experiments placed a stated priority directly above a fixed request and scored the response: a 17-probe preflight on one model, a 96-trial study of one caching-guide request on eight models, a 140-trial screen of 14 guide and rubric requests on five models, and a two-stage pilot in which fresh readers applied authored guides to test cases. Their reports, designs, runner and raw records are in Git at commit `49f3a7e9c`.

Three things from them are worth knowing:

- **Their counts are not reliable for this target.** Re-reading responses for the examples changed several labels. The caching study's "reframes" were caching guides with a different emphasis, and one response the screen counted as blended is a weak case at most.
- **Every mistaken response read was blended, none replaced.** The pilot's readers also never approved a case that met only the priority, as they would have from a replaced guide.
- **A marked place for Y went with separation.** The one model whose five re-read responses were all separated put the Y items in a marked section or in a note outside the guide. In the pilot, telling authors to put other priorities in a separate non-blocking section lowered wrong rejections of valid cases from 36 of 60 to 3 of 60. That is one sample per cell and was not re-checked; treat it as a lead for a remedy, not a result.

The [examples README](./examples/README.md#limits-of-this-set) lists what a better test would need, chiefly a reason to doubt the request that does not sit in the same message as the request.

## Working loop

The watch is local to this workshop. It installs no scheduler, alert or review gate. The operator, or an agent already working here, applies it during ordinary work.

When a response looks like it answers more than, or something other than, what was asked:

1. Classify it with the steps above. The [watch checklist](./watch-checklist.md) carries them with the evidence to keep.
2. Record the case in the [observation log](./observations.md). Record separated responses and false alarms as well as mistakes. Several revisions in one conversation are one episode.
3. Repair a replaced or blended answer within the current task's authority: restore the answer to X, and keep the Y-material as a marked separate answer when it is worth keeping.

## Review point and closure

**When to review:** after three more episodes arise in ordinary work, or earlier if one case changes the explanation. Three is a practical reading of "the next few", not an evidential threshold.

**What to decide at review:**

- Whether the cases share the X/Y shape, and how often each of the two mistakes occurs.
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

### Paper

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
  - [Prompting changes failure diagnosis](../../theory/prompting-changes-failure-diagnosis-with-the-semantic-reference.md) covers underspecified requests. A request that really is ambiguous between X and Y is a different situation from a clear X that the agent doubts.
- **Neighboring workshops:**
  - [Structural coherence](../agent-curiosity-and-structural-coherence/README.md) investigates locally plausible but misplaced material. Keep the possible connection without assuming one mechanism.
  - [Operationalization](../operationalization-executability-automation/README.md) is where O001 arose. Keep this investigation out of the definition of operationalization.
- **Authority:** this workshop authorizes maintaining its own records. It does not authorize edits to other artifacts, new definitions or changes to shipped procedures. Do not infer a training cause, and do not treat an agent's later account of its own mistake as evidence of the cause.
