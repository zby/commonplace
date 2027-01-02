---
description: "DarwinX separates screening harness edits from confirming prior solves. Its browser audit shows why repeating an outcome check cannot establish that the agent used an allowed method."
source: https://arxiv.org/abs/2608.07545
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 43707ac2fb10c3d487c40ffb7ad93ee5cbfff5d5623c2cbcd81ebe3945186ffe
ingested: "2026-12-24"
type: types/ingest-report.md
domains: [DarwinX, Monet, preserve-and-extend, WebArena-Infinity]
tags: [improvement-loop, self-improving-systems, learning-theory, continual-learning, evaluation, trace-learning]
learning_claims: true
---

# Ingest: DarwinX: Evolving Agent Harnesses Through Natural Selection

## Classification

Yifan Zhang, Yutong Dai and colleagues at Salesforce AI Research and Salesforce Agentforce describe a search algorithm and report four benchmark evaluations. The [arXiv preprint](https://arxiv.org/abs/2608.07545) is the developers’ account of experiments on Salesforce’s proprietary Monet agent.

## Summary

DarwinX searches over prompts, skills, tools and control flow while keeping model weights fixed. It archives competing versions, screens edits for net gains subject to a limit on losses, then retests promising versions on previously solved tasks. The clearest gain came on WebArena-Infinity: after selection on 300 synthetic requests scored by a model, Monet with GPT-5.5 went from 43.5% to 93.0% single-attempt success on 1,260 real tasks after an audit excluded invalid methods. Both versions could run JavaScript in the browser. The new instructions allowed limited use of application functions where the old ones required UI actions, and added checks that changes persisted. Every attempted merge was rejected in this run, so the result shows what the revised harness achieved without an accepted merge, not a benefit of recombination.

## Contribution assessment (our opinion)

A consequential problem for automated agent revision is that a noisy local win can displace a procedure that worked elsewhere. Relative to the archive methods the paper compares, the promising contribution is an explicit test of what a successor may lose, paired with a separate test for combining specialists. Changing both tasks and judges in the browser study makes fitting one judge a less convincing explanation of the gain. The case for this particular search strategy is weaker: no equal-budget single-lineage search tests whether it finds better successors.

## Quotes

No source quotes have been retained yet.

## Connections Found

DarwinX illustrates why [a search controller should be judged by what reaches stronger evaluation](../theory/a-search-controller-is-tested-by-what-it-brings-to-stronger-evaluation.md). On Terminal-Bench, three attempts per task on rotating subsets screened edits; five attempts per task across the suite helped decide which versions could steer search. That measures repeatability on familiar tasks, not transfer. The browser audit illustrates a separate [limit on what an oracle can warrant](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md): even a repeatable success can come from directly rewriting the state the verifier reads. The audit disallowed 120 successful base runs and 17 successful evolved runs on grounds the outcome check alone missed.

## Learning Claims (our opinion)

DarwinX diagnoses failed trajectories, draws on a teacher’s successful run when Monet never succeeds, and contrasts Monet’s own successes and failures when both exist. The proposer turns these diagnoses into harness edits. The selector requires positive net change in per-task success rates and separately caps the sum of decreases. A proposed merge faces a different test: cover the union of the parents’ solved tasks. The archive keeps even rejected variants; their lessons can inform later proposals without making their instructions operative. This distinction between reusing evidence and inheriting behavior sharpens the [generate-and-test learning loop](../theory/generate-and-test-learning-requires-search-evaluation-and-retention.md) account.

For DarwinX and Monet together, the [theory builder](../theory/definitions/theory-builder.md) conditions have uneven support:

- **Localized content:** Tables 13–14 identify separate commitments about allowed actions and when to stop. A screenshot once sufficed; the revised rule requires checking state after reload or navigation.
- **Consumption:** Monet ran with the selected instructions, and the audit records a shift away from invalid methods. That supports use of the bundle more strongly than reliance on any particular clause.
- **Content-directed criticism:** Failure summaries and the changed stopping rule suggest a diagnosis worth testing: visible success need not persist. The paper does not trace a stated criticism of the screenshot rule through to that edit. Scores alone cannot supply that link.
- **Iteration:** The authors describe feeding successes, regressions and recurring failure themes to both proposer and verifier after each evaluation. The lineage records show repeated selection and reversion. They establish reuse of selection results more clearly than reuse of a particular argument against a rule.

The retained edits changed later behavior across tasks, supporting learning at the system level. Improvement on unseen requests is strongest for the browser bundle. The authors also ran the frozen Terminal-Bench harness on SWE-bench Verified, where it solved 421 of 500 issues. This is reuse across problems, not continued revision during deployment. The search could change how Monet used application functions, but not the external standard for which operations counted as legitimate. Success [within that boundary](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) does not validate the standard for another deployment.

## Extractable Value

1. **Separate repeated checks from checks of method.** For a KB editing agent, rerunning validation tests whether a file passes consistently. An independent comparison of the edit with its authorized scope tests whether the agent changed the evidence or check it was supposed to satisfy. The browser audit shows why these questions can yield different answers. [quick-win]
2. **Track losses separately from net gain.** When revising a shared instruction, keep per-case results so improvements cannot cancel regressions before review. Compare a cheap screen followed by repeated checks of prior successes with spending the same trial budget uniformly. DarwinX supplies the design, not the comparative result. [experiment]

## Limitations (our opinion)

The paper’s categorical preservation language exceeds its rule. A positive loss allowance permits declines, and resampling covers only known cases. Of 88 paired Terminal-Bench tasks, 36 improved and nine declined. Search and reporting used the same suite, and Table 2 lists default effort for base GPT-5.5 versus high for evolved GPT-5.5. The reported 75.5% to 83.2% change therefore does not isolate the seven co-selected verification skills or rule out an effort effect.

On held-out TerminalWorld tasks with Opus 4.8, the merged harness solved 28/41 versus 25 for base and 24–27 for individual specialists. The paired base comparison was inconclusive (p = 0.45), and a separately assembled skill bundle already reached 28 before this search (Appendix C). The result leaves open whether merging beats starting with better skills. Conversely, the browser gain without a successful merge does not exclude a contribution from lessons shared across branches. Its audit allowed application-defined operations beyond UI actions and was not a formal guarantee against invalid behavior.

## Recommended Next Action

Add the WebArena-Infinity invalid successes to [Warranted autonomy is bounded by oracle domain](../theory/warranted-autonomy-is-bounded-by-oracle-domain.md) as a worked example of why checking how an agent produced a result can catch errors that repeating the outcome check cannot.
