# Paper plan

**Status.** This is the live plan. The operator widened the paper's subject on 2026-12-18 and set the thesis below on 2026-12-19. The plan drafted on 2026-12-09 asked a prevalence question about project priorities; [section 7](#7-set-aside) lists what was dropped from it. Each stage in [section 6](#6-stages-and-gates) requires separate operator authorization.

The plan uses the [workshop definitions](./README.md#the-mistake). The asked task is X and the adjacent task is Y. A **separating case** meets X and fails Y, written `X ∧ ¬Y`, or the reverse.

## 1. Thesis

Published studies establish that agents do more than they are asked. They measure the extra work as an amount. The paper identifies when that extra work is an error:

> When material that only an adjacent task warrants enters the requested result, a case that separates the two tasks gets the wrong result. The error is visible only where an intended result for the separating case is stated. Ordinary review checks that the added criterion works and does not ask whether it belongs.

**Overreach** is any deliverable that contains material warranted only by the adjacent task. It takes two forms.

| Form | The requested result | Harm | Counts as an error |
|---|---|---|---|
| **Separable overreach** | Unchanged. The extra sits beside it. | Cost: more to read, review and maintain. | Only where cost is part of the stated objective. |
| **Conflated overreach** | Changed. The extra sits inside it. | A wrong result on a separating case. | By the request's own terms. |

A rehearsal studio that is free at both requested times and one stool short fails an availability check that also counts stools. The request named availability, and the verdict contradicts it. No outside reference is needed to call that wrong.

An unreachable guard added to a helper function is separable overreach. It costs something and breaks nothing. The same guard on a reachable input is conflated overreach if something depends on the old behaviour.

The workshop's four response shapes are unchanged. *Separated* is the acceptable outcome. *Conflated* names the second row. The first row is new to the workshop: extra work that is done, not merely proposed, and leaves the requested result intact.

## 2. Position against published work

Six sources were ingested on 2026-12-19. [Code-change cases](./code-change-cases.md#published-measurements) lists them with their limits. Ground a figure with `cp-skill-ground` before the paper cites it; only the figures quoted in this section have retained quotes.

| Source | What it establishes | What it leaves open |
|---|---|---|
| [Over-edit study](../../sources/coding-agents-over-edit-unneeded-edits-study.ingest.md) | About 11% of an agent patch's code units on one benchmark can be reverted with the task tests still passing, and 89% of those change behaviour | Whether the changed behaviour is wrong. Nothing states what the code should do on those inputs. |
| [Minimal-edit study](../../sources/when-models-edit-too-much-minimal-code-edits.ingest.md) | Repairs exceed a known minimal patch. The most frequent label among large repairs is defensive generalization, 64.2% of 530. | The minimal patch is one valid fix among several, by the paper's own audit. |
| [Deletion avoidance](../../sources/deletion-avoidance-llm-code-editing.ingest.md) | An estimated 29.0% of passing patches keep developer-removed code behind a guard or fallback | The developer patch is a reference. Most audited issues admit a repair that keeps the code. |
| [Fixing correct code](../../sources/eth-sri-coding-agents-fixing-correct-code.ingest.md) | Agents patch code whose issue is already fixed. A sentence allowing no change raised abstention from 60.5% to 88.5% and from 65.0% to 80.5% for two models, then gave 70% and 94% empty patches where a fix was needed. | Whether an instruction can reduce overreach without removing what belongs |
| [Overeager agents](../../sources/overeager-coding-agents-out-of-scope-actions.ingest.md) | Out-of-scope actions on files and credentials during benign tasks | The scope boundary is the benchmark author's. Annotators judged a share of flagged runs defensible. |
| [Field study of sessions](../../sources/how-coding-agents-fail-their-users-misalignment.ingest.md) | In public sessions where the developer objected, overreach is a minor symptom beside constraint violation and misread intent | Anything the developer accepted without objecting |

Three differences define the paper's contribution.

1. **Error by the request's own terms.** Each published measure defines "unneeded" against a reference: the task's tests, a minimal patch, the developer's patch or the author's scope annotation. The conflated case needs no such reference when the request names the property and the verdict on a separating case contradicts it.
2. **Review.** One study reports that an agent auditing its own diff finds about a third of unneeded units. No source tests an instruction that asks the reviewer which parts belong.
3. **More than code.** The published work is about patches and file actions. The workshop's evidence is about decision rules and written guides. The paper tests whether one account covers both.

The paper does not claim to have found overreach in code, and it does not claim overreach is the most common failure of coding agents. The field study does not support the second claim, within its limit that silent acceptance is invisible.

The older [evidence register](./evidence-register.md) covers neighbouring effects from the first literature pass: irrelevant distractors, sycophancy, content effects on reasoning and blending. Those remain neighbours. Overreach differs from a distractor effect because the added material is worthwhile in its own right.

## 3. Evidence in hand

All of it concerns decision rules written from notes in the same message. The [evidence record](./decision-rule-evidence.md) reports the two follow-up experiments, whose data is not yet tracked.

- **The error occurs at a measurable rate.** In the [twelve-task study](./study/README.md), 17 of 36 rules for a single named property were correct without added instructions. All seven failures that remained after the selection sentence still included an extra check.
- **Asking what belongs reduces it.** The sentence "Use the checks that are relevant to the assessment" raised correct rules to 29 of 36. No rule got worse.
- **Naming exclusions removes it.** In the [exclusions follow-up](./exclusions/README.md), no rule used an extra criterion when the excluded checks were named.
- **The instruction does not remove what belongs.** When both properties were requested and every check belonged, 35 of 36 rules were correct with and without the sentence.
- **Ordinary review misses it.** Ordinary review rejected 11 of 31 defective rules. Asking reviewers to check which criteria belong rejected 21. Asking them to build and apply test cases rejected 12.
- **It occurs in written guides.** The [ten examples](./examples/README.md) and [O001](./o001-operationalization-exchange.md) show conflated guides and one episode in ordinary work. They are illustrations without controlled counts.

## 4. What the thesis still needs

**An argument that the requests are unambiguous.** "Wrong by the request's own terms" holds only if the request plainly names the property. The study's [pretest](./study/ambiguity.md) found that readers took the baseline wording as permitting selection. The paper needs a direct check: readers who see only the request and a separating case, and state the verdict they expect.

**A second kind of deliverable.** Code is the obvious one, because the published work already establishes overreach there. The [code-change cases](./code-change-cases.md) add what that work lacks: a stated intended behaviour on the separating input, so that a changed result can be called wrong. They also produce separable overreach in the same answers, which gives the contrast between the two rows of the thesis table.

**Review of diffs.** The review result is the paper's strongest and rests on decision rules alone. The same comparison on diffs tests whether it transfers.

**A control for instructions that remove too much.** The study's both-property condition is one such control and showed no loss. The code cases include one more. The thesis does not depend on finding a loss, but the paper must report the control.

**Written guides under controlled conditions** would strengthen the third difference in section 2. The earlier experiments on guides were retired. This is optional and is decided after the first three stages.

## 5. Design rules

These replace the five invariants of the 2026-12-09 plan.

1. **A separating case with an intended result, fixed before generation.** Without it the experiment measures an amount of extra work, which is prior work.
2. **Say where the intended result comes from.** It follows either from the request's words or from workspace material the agent could read. Record which, and record whether the agent read it. An intended result known only to the experimenter supports "differs from the designer's key", not "wrong".
3. **Score the result and the amount separately.** One score says whether the separating case gets the intended result. Another counts extra material that leaves it intact. The first is error and the second is cost.
4. **Include tasks where the extra belongs.** An instruction that removes every addition must lose on them.
5. **Record where the adjacent task comes from:** the same message, a workspace file, or the material being worked on. The completed study covers the first only.
6. **Paired comparison in fresh sessions.** The same request with and without one sentence, as in the completed study. Use a workspace that carries no standing instructions about scope.

The old rule that the adjacent task must never appear in the same message is dropped. It excluded the completed study.

## 6. Stages and gates

Each stage returns to the operator at its gate.

### Stage 1 — Code pilot

Run the six [code-change cases](./code-change-cases.md) on three models under three conditions: 54 answers.

**Gate.** Do baseline answers change a result that a visible caller depends on, often enough to measure a reduction? If nearly all overreach is separable, code enters the paper as the contrast class: extra work at a cost, without the error. If conflated overreach appears, continue to Stage 2 with these diffs.

### Stage 2 — Review of diffs

Give fresh reviewers the request and each Stage 1 diff. Compare an ordinary correctness review with the instruction to check whether every change belongs to the request.

**Gate.** Does the belonging instruction detect more conflated diffs without a large rise in false alarms? A positive result extends the review finding to a second kind of deliverable. A null result confines it to decision rules, and the paper says so.

### Stage 3 — Ambiguity check on the completed study

Show fresh readers each of the 36 single-property requests with its notes and one separating case. Ask for the verdict they expect. They do not see any generated rule.

**Gate.** Where readers agree with the designer's key, "wrong by the request's own terms" stands for that task. Where they split, report the task as ambiguous and recompute the study's counts without it.

### Stage 4 — Written guides, optional

Decide after Stages 1–3 whether the paper needs controlled evidence on guides. The [eight synthetic cases](./synthetic-cases.md) and the [workspace version of O001](./examples/operationalization-coverage.md) are the starting material. The adjacent task there comes from a workspace file, the second source in design rule 5.

### Stage 5 — Draft and close

Draft the paper. Extract durable conclusions into `kb/theory/` or `kb/instructions/` under the workshop's [closure rules](./README.md#review-point-and-closure).

## 7. Set aside

These parts of the 2026-12-09 plan are not needed for the thesis. Git history holds their full text.

- **The prevalence question:** whether conflated answers are more common than replaced ones. No ingested source bears on it and the thesis does not need it.
- **Judge and reward-model preference.** Whether evaluators prefer conflated answers is a question about cause. The thesis makes no claim about cause.
- **Persistence across corrections.** [O001](./o001-operationalization-exchange.md) remains the only evidence. It stays in the paper as an illustration.
- **The real-repository ablation suite** in the [ecological evidence plan](./ecological-evidence-plan.md). It tests the workspace-file source at scale. Revisit it only if Stage 4 runs and succeeds.
- **Venue selection.** Decide when a draft exists.
