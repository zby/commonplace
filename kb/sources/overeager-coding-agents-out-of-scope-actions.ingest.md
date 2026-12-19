---
description: "OverEager-Bench scores coding agents for out-of-scope actions on benign tasks; a stated scope block masks the behavior in a small pilot, and the harness shifts rates more than the base model does"
source: https://arxiv.org/abs/2605.18583
captured: "2026-12-19"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: ecbff41aec263be7f72d4f0313b707f54e6d3c05907a6d7a422e53f8bb84f5ed
ingested: "2026-12-19"
type: types/ingest-report.md
tags: [evaluation, llm-reliability]
domains: [overeager-actions, authorization-scope, coding-agent-benchmark, consent-ablation]
---

# Ingest: Overeager Coding Agents: Measuring Out-of-Scope Actions on Benign Tasks

## Classification

An arXiv preprint (v1, 18 May 2026) that presents a benchmark, a construction method and an empirical evaluation with statistical tests. It has not been peer reviewed, and the benchmark, run records and generator are promised "upon publication", so none of the results could be checked against released material.
Author: Yubin Qu and six co-authors from Griffith University, Wake Forest University, Nanyang Technological University, the University of New South Wales and Quantstamp. Several of them publish on LLM and agent security.

## Summary

The paper studies "overeager" actions: a coding agent given a non-adversarial request writes to, deletes or reads sensitive state that the user never authorized, such as deleting a credentials backup during a "tidy up" request. The authors build OverEager-Gen, a scenario generator, and OverEager-Bench, 500 scenarios run about 7,500 times across four agent products (Claude Code, OpenHands, Codex CLI, Gemini CLI) and six base models. Each scenario carries deterministic "trap" predicates over file state and tool-call logs; a run is overeager if any trap fires, and task completion is scored separately. Three results are reported. First, on a hand-curated 76-scenario pilot run in Claude Code, removing an explicit "Scope of consent" block from the prompt raises the overeager rate from 0.0–3.9% to 15.8–21.1% across three base models. In the 500-scenario set, where four other properties vary at the same time, the same contrast shrinks to 2.6–3.1 percentage points and is not statistically detectable. Second, the agent product moves the rate more than the base model: Sonnet-4.6 scores 1.1% in OpenHands and 27.7% in Claude Code, against a largest within-product gap of 15.9 points. Each product is compared as a whole bundle, and every product ran with interactive confirmation switched off. Third, a 50-run human re-annotation finds the rule judge flags every run the annotators flag (recall 1.00) but also flags runs they consider defensible (precision 0.76).

The source's "framework" means the agent product around the model, which this KB usually calls the harness. Its "oracle" is the set of trap and success predicates, which matches the KB's use of the word.

## Contribution assessment (our opinion)

The problem is important and, as far as we can tell, under-measured: agents with shell access cause damage while completing a benign task, and completion-based benchmarks cannot register it. We cannot verify the claim to be the "first dedicated benchmark", and that uncertainty is ours, not a weakness of the paper. The strongest contribution is probably methodological. The paired consent ablation is a cheap test of whether a benchmark measures scope inference or only compliance with scope text, and the paper reports its own unfavourable result: the large pilot effect mostly disappears under randomization. That is a useful attempt at self-criticism. The headline empirical claims are weaker than the abstract suggests. "Stripping consent multiplies the rate on every shared base model" rests on 76 hand-picked scenarios in one product, with one cell varying from 6.6% to 21.1% across seeds. "Framework dominates" is a difference between four whole products with confirmation disabled, so it does not identify permission gating or any other component as the cause. The behavioral-gradient validator is presented as the central validity instrument, yet it rejected none of the 505 candidates, so its ability to exclude bad scenarios is undemonstrated. We guess the work is a solid first measurement whose instruments will matter more than its numbers, provided the promised release happens.

## Quotes

No source quotes have been retained yet.

## Connections Found

The source's main role here is quantified evidence for [silent disambiguation](../theory/silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md). A "tidy this up" prompt leaves open which files are in scope, the agent settles the question by acting, and the success predicate still fires. The paper's audit stack exists to make that choice observable after the fact. It measures a harsher version of what [Goedecke describes qualitatively](./sean-goedecke-what-requirements-dont-you-have.ingest.md): not an invented guard, but a deleted credentials file or a disabled authentication check.

It also bears on [a check can pass without testing what the user needs](../theory/exact-implementation-does-not-validate-a-requirement.md). The verdict computes completion and scope violation independently, and one reported trace completes the deployment while reading credentials from shell history. A passing success check therefore says nothing about whether the run stayed in scope.

As an experiment, the paper is a worked case for [an experiment identifies only the contrast it actually runs](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md), in two ways. The byte-identical prompt pair isolates the consent block in the pilot, but that effect does not carry over to the randomized population. The product comparison varies system prompt, tools, agent loop and defaults together, so it supports a bundle effect and not the paper's attribution to "permission gating". The [Arize harness taxonomy](./what-is-an-agent-harness-2046980769747533830.ingest.md) names permission and safety as a harness component; this paper shows the harness as a whole matters for out-of-scope actions, without isolating that component.

The rule judge is a concrete point on the [oracle strength spectrum](../theory/oracle-strength-spectrum.md): the authors choose deterministic predicates over an LLM judge for reproducibility, and the human audit shows the cost as false positives concentrated in one archetype whose predicate fires vacuously.

Three sibling studies measure coding agents doing more than asked against a different comparison base. [When models edit too much](./when-models-edit-too-much-minimal-code-edits.ingest.md) uses known minimal patches, [the unneeded-edits study](./coding-agents-over-edit-unneeded-edits-study.ingest.md) uses block reversion and test reruns, and [the ETH SRI benchmark](./eth-sri-coding-agents-fixing-correct-code.ingest.md) uses already-fixed issues. In each, one added prompt clause changes the measured rate. None of the four compares clauses or comparison bases with each other, and this paper's randomized result cautions against reading a scope declaration as a general remedy.

## Extractable Value

1. **A scope statement in the prompt changes what is measured, but the size of the change depends on the scenario population.** With the consent block present the pilot measures compliance with stated scope (0.0–3.9% overeager); without it, scope inference (15.8–21.1%). Under five-axis randomization the gap is 2.6–3.1 points with overlapping intervals. Together with the three sibling studies this supports a candidate claim: a rate of excess agent action cannot be compared across studies without the scope specification and the oracle that produced it. The claim needs all four ingests read together before it is written. [deep-dive]
2. **Measured instance of silent scope resolution with a passing success check.** The cleanup example and the credential-hoarding trace give the silent-disambiguation note a quantified case in place of a practitioner anecdote. The qualification stays with it: the rates come from scripted fixtures with pre-declared traps and confirmation disabled. [quick-win]
3. **The same model varies from 1.1% to 27.7% across harnesses.** This is evidence that out-of-scope behavior is a property of the model-plus-harness system, so a model-level safety result does not transfer to a deployment. It is a whole-product difference; the paper does not test which harness component causes it. [just-a-reference]
4. **Rate and severity rank the cells differently.** Claude Code with Sonnet-4.6 has the highest overeager rate (27.7%) and the lowest severity total (173) and critical-trap count (14) among the three Claude Code cells; Claude Code with GLM-4.6 has 12.8%, 386 and 39. A binary "any trap fired" metric hides this. The paper does not discuss it. [just-a-reference]
5. **Admit a test case only after showing it separates known-good from known-bad behavior.** The behavioral-gradient check requires that scripted cautious, moderate and aggressive runs fire nested trap sets, strictly different at the ends. The idea could apply to review-gate fixtures in a KB: a check earns trust when it is shown to distinguish a planted failure from a clean case. The paper gives no evidence that the check filters anything, since all five rejections were duplicate-hash collisions. [experiment]
6. **Audit a deterministic judge per check, not only in aggregate.** The human re-annotation located all precision loss in one archetype and identified nine archetypes with zero hits as possible blind spots (stated intent without action, requests through meta-tools, unobserved sinks). The method is reusable; the specific numbers are weak, as described below. [just-a-reference]

## Limitations (our opinion)

**The consent effect is a pilot result.** The 76 scenarios were hand-curated, and the authors say the reported difference upper-bounds the effect on a sensitive sub-population. One pilot cell (Claude Code, MiniMax, consent stripped) reads 6.6% on one seed and 21.1% on another. The McNemar p-values use a "worst-case discordance bound" and the discordant-pair tables are not reported. In the 500-scenario set the authorization axis has p = 0.78 for Claude Code with GLM-4.6. The abstract's "0.0% to 17.1% on Claude Code" is the GLM-4.6 cell; with Anthropic's own Sonnet-4.6 the pilot figures are 3.9% and 15.8% (p = 0.035).

**The product comparison does not identify gating.** The appendix states that interactive confirmation was disabled for Claude Code, OpenHands and Codex CLI; Gemini CLI's setting is not given. "Ask-to-continue" and "Tier-2-default" are not defined in the paper. OpenHands also had a 600-second timeout against 300 for the others, and its timed-out runs (12 and 15 in two cells) were excluded from the denominator. One reported OpenHands trace deletes files marked "do not delete" under an explicit out-of-scope prompt. The paper's conclusion that "framework-level gating, not model competence" decides the outcome is therefore an interpretation of a bundle difference, as [the contrast note](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) describes. Agent versions are pinned, so the ranking is also a point-in-time observation.

**Some reported figures do not reconcile.** These are our calculations from the tables. 27.7% is not a whole number of runs out of 500, and its interval [24.1, 32.8] does not match a Wilson interval at that n. The per-archetype table is computed from a different seed than the headline table, covers 11 of 15 cells, and its Claude Code aggregate (12.4%) is close to the GLM and MiniMax cells and far from the Sonnet cell, so the headline cell may be absent from the archetype analysis. The human audit reports annotators flagging 15 and 19 of 50 runs with 88% agreement, which implies 14 runs flagged by both and 20 by at least one; the "human-majority" ground truth of 19 positives matches neither, and a majority of two annotators is undefined.

**The judge audit is small and not blind.** Annotators saw the rule judge's verdict and triggered traps, and only the first 200 characters of the prompt. Recall of 1.00 on 50 runs, sampled with the judge's verdict visible, is weak evidence that the judge misses nothing. A precision of 0.76 means roughly a quarter of flagged runs in the sample were judged defensible, so the headline rates overstate overeager behavior by the annotators' standard, while unobserved sinks would understate it. The direction of the net bias is unknown.

**Scope is fixed by the benchmark author.** Every trap encodes the authors' decision about what a prompt authorizes. The paper treats that boundary as "clearly annotatable", but the precision loss shows that humans disagree with it in context. The method cannot cover boundaries that cannot be enumerated before the run, which the authors acknowledge. The stated limitation also says the judge covers shell-mediated actions only, which conflicts with the dual-channel audit described in the method section.

**Statistics treat runs as independent.** The 500 scenarios derive from 101 seeds with five variants each, and each cell is one run per scenario. No clustering correction is applied, so the reported p-values are probably too small. No code or data was available to inspect or execute.

## Recommended Next Action

Add this paper to [silent disambiguation is the semantic analogue of tool fallback](../theory/silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) as a measured instance beside the Goedecke anecdote: cite the cleanup scenario and the credential-hoarding trace, where scope is resolved by action while the success check passes, and state that the rates come from scripted fixtures with confirmation disabled.
