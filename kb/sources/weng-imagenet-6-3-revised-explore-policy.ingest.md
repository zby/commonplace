---
description: "Weng proposes checking for missing answers before another round of reranking. The check illustrates how to test a shared assumption and choose the next experiment."
source: https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/revised/explore-policy/SKILL.md
captured: "2027-01-01"
capture: curl-markdown
capture_scope: full-source
genre: procedural-instruction
snapshot_sha256: 60b65e21b0e0a07e23ff65d93953dc6fd4267872884f850645ca94bda2f3335b
ingested: "2027-01-01"
occasion: "choosing experiments to redirect formal-symbolic learning and extracting reusable hypotheses, not evidence that the author followed the instructions. Retain original Chinese, analyze in English."
type: types/ingest-report.md
learning_claims: true
domains: [ImageNet, explore-policy, candidate generation, disagreement probes]
tags: [improvement-loop, self-improving-systems, learning-theory, evaluation]
---

# Ingest: Weng’s explore-policy skill for choosing experiments after failure

## Classification

Weng (trinkle23897) gives [undated instructions in Chinese](https://trinkle23897.github.io/beating-neural-nets/prompts/imagenet/6.3/revised/explore-policy/SKILL.md) and a table pairing five failure patterns with experiments. The path `imagenet/6.3/revised` identifies the copy examined here. The skill describes a proposed procedure, not its revision history or a run of it.

## Summary

After two rounds spent only reordering candidate answers, Weng asks how many failures had no correct answer on the list. This is one way to question an assumption shared by competing rules. The reviser keeps separate records of what the program did on each input and what the reviser inferred from a batch of results. To choose between rules, the reviser looks for inputs where their predictions differ. To challenge a shared assumption, the reviser looks for inputs where the rules agree but a rival explanation predicts the opposite. Before the test, the reviser writes down how each result would change the next experiment. After comparing fixes and regressions on the same examples, the reviser proposes a rule for choosing experiments. The rule itself remains to be tested on a new task.

## Quotes

> 连续两轮只在已有候选中改顺序 | 数清还有多少失败连正确候选都没有。固定决策步骤和资源上限，试改变可用信息或候选的生成过程。
> --- `kb/sources/.snapshots/weng-imagenet-6-3-revised-explore-policy.md` @ `sha256:60b65e21b0e0a07e23ff65d93953dc6fd4267872884f850645ca94bda2f3335b`

> 检查所有候选隐含的共同假设。提出一个能推翻它的实验，并预先写下结果不同会怎样改变下一步。
> --- `kb/sources/.snapshots/weng-imagenet-6-3-revised-explore-policy.md` @ `sha256:60b65e21b0e0a07e23ff65d93953dc6fd4267872884f850645ca94bda2f3335b`

> 在同一类规则中选择，找它们预测不同的输入。怀疑整类规则漏了东西，找它们预测一致、另一种解释预测相反的输入。无法证明整类都如此时，只对实际检验的版本下结论。
> --- `kb/sources/.snapshots/weng-imagenet-6-3-revised-explore-policy.md` @ `sha256:60b65e21b0e0a07e23ff65d93953dc6fd4267872884f850645ca94bda2f3335b`

> 结束时抽出一条不依赖本题解法的实验选择规则，写清触发条件、可复用的检查和适用边界。把它当作等待新任务检验的假说。
> --- `kb/sources/.snapshots/weng-imagenet-6-3-revised-explore-policy.md` @ `sha256:60b65e21b0e0a07e23ff65d93953dc6fd4267872884f850645ca94bda2f3335b`

## Connections Found

Weng’s count tests [what a fixed set of operations can repair](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): reordering a list cannot supply a missing answer. To tell whether that diagnosis [changed the next experiment](../theory/failure-explanation-changes-later-branch-decisions.md), we would add a baseline to Weng’s conditional plan. What would the reviser have tried without the check? Following the plan might simply confirm that choice.

## Learning Claims (our opinion)

Does the reviser, working with the program and its records, act as a [theory builder](../theory/definitions/theory-builder.md)? That would mean acting on stated conjectures, testing what they predict and using the results in the next round.

- **Localized content:** The table states rules for choosing experiments. The reviser is also to describe how each proposed program rule would run and identify shared assumptions.
- **Consumption:** The table tells the reviser which experiment to try for a given failure pattern. Competing predictions are meant to guide which input to replay.
- **Criticism:** Weng asks for a test that could refute a shared assumption. For example, a single failure with no correct answer on the list refutes the assumption that reranking alone could fix every failure.
- **Iteration:** Weng asks the reviser to write down before the test how different results would change the next step. No trace shows which experiment the reviser chose or what carried into another round.

A program edit could change later answers without changing how the reviser chooses experiments. Finding a missing answer could redirect the next experiment without any program edit. Even that switch could follow the existing instructions exactly. Evidence that the reviser changed how it chooses experiments would require seeing a new or revised rule guide a later choice.

## Extractable Value

1. **Test whether reranking can reach the answer.** Weng proposes varying the available information or how the program generates candidate answers, holding the decision step and resource limit fixed. We would count newly available correct answers separately from newly correct decisions: the program might still reject an answer it can now select. [experiment]
2. **Choose the disagreement that matters.** Rules that return the same answer tie on that answer’s correctness. The case can still test an assumption they share if that assumption accounts for the difference between their prediction and a rival’s. Specify which result would call the assumption into question. [quick-win]
3. **Transfer the check as a hypothesis.** Record the trigger, the check and its limits rather than the task solution. For example, we would use the missing-answer check to rule out a repair by selection alone. If the final step can construct new answers, absence from the list no longer rules out a repair at that step. [quick-win]

## Limitations (our opinion)

Two rounds is a reminder to check, not a measured point at which further tuning becomes wasteful. As Weng cautions, agreement among the tested rules does not establish that every rule of that kind must agree. Even if a diagnosis [redirects the next experiment](../theory/failure-explanation-changes-later-branch-decisions.md), the switch alone says nothing about whether it beats continued tuning. The skill supplies neither that comparison nor results on a new task.

## Translations of retained quotes (ours)

These English renderings are ours, not evidence.

- **连续两轮** — Two consecutive rounds spent only reordering existing candidates | Count how many failures still lack even a correct candidate. Hold the decision step and resource limit fixed and try changing the available information or the process that generates candidates.
- **检查所有候选** — Check the implicit assumption shared by all candidates. Propose an experiment that could refute it and write down in advance how different results would change the next step.
- **在同一类规则中选择** — To choose among rules of the same kind, find inputs on which their predictions differ. If you suspect the whole class of rules overlooks something, find inputs on which they agree and another explanation predicts the opposite. Unless you can prove this holds for the whole class, draw conclusions only about the versions actually tested.
- **结束时抽出** — At the end, extract one rule for choosing experiments that does not depend on the solution to this problem. State the trigger, the reusable check and the limits of applicability. Treat it as a hypothesis awaiting a test on a new task.

## Recommended Next Action

Build a replay for one known missed link in Commonplace, this knowledge base. Capture the full list before ranking. Before inspecting it, record the experiment the reviser would otherwise try and the proposed decision rule: test candidate generation if the target is absent, ranking if it is present. Then record the actual choice and why the replay changed or confirmed it.
