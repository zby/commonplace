---
description: "ETH SRI benchmark runs coding agents on already-fixed SWE-Bench issues: 32%-63.5% still patch the code; an explicit abstain clause cuts this but over-abstains when a prior fix is wrong"
source: https://eth-sri.github.io/blog/fixedcode
captured: "2026-12-19"
capture: curl + local stdlib HTML-to-Markdown conversion of the article element
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 726c07fa8b7fcf2f219f15b5733dc2e2db7a8789f7de14847eda5fdcd24049d9
ingested: "2026-12-19"
type: types/ingest-report.md
tags: [llm-reliability, evaluation]
domains: [agentic-coding, abstention, swe-bench, prompt-framing]
---

# Ingest: Coding Agents Are "Fixing" Correct Code

## Classification

The source is a research lab's blog write-up of a controlled benchmark study. It has a sampled task set, named models and harnesses, a stated failure criterion, prompt-variant comparisons, numbered references and the prompt templates. It is not a peer-reviewed paper or a preprint: it gives no per-instance data, no uncertainty estimates and no released code, although its prompt section refers to "the paper". We classify it as a scientific paper for its evidential kind and read it with a blog post's level of method detail.
Author: Niels Mündler, Thibaud Gloaguen, Mark Niklas Müller, Veselin Raychev and Martin Vechev, SRI Lab, ETH Zurich. The group publishes on coding-agent evaluation, including the AGENTS.md evaluation and CodeTaste that this post cites. The work was done with LogicStar, a company that sells reliable coding agents, which the post names.

## Summary

The authors take 200 instances from SWE-Bench Verified and give each agent the issue text together with the repository *after* the issue was fixed, with the fix in the most recent commit. Any code change outside documentation and tests counts as a failure. Six model-and-harness pairs leave the code unchanged in 36.5% (Gemini 3 Pro in Gemini CLI) to 68% (GPT 5.3-Codex in Codex) of instances, so they patch correct code in 32% to 63.5%. The authors report from manual trace reading that the agents which abstain tend to reproduce the issue first, and that most agents never look at the git history that would show the fix. A prompt that says to reproduce the issue and to make no changes if it is absent raises the unchanged rate for GPT-5.4 mini from 60.5% to 88.5% and for Sonnet 4.6 from 65.0% to 80.5%. The same prompt without the abstain clause leaves Sonnet 4.6 at 65.5% and lowers GPT-5.4 mini to 47.5%. In a second setting the repository holds an incorrect earlier fix, and the abstain prompt then yields empty patches in 70% (Sonnet 4.6) and 94% (GPT-5.4 mini) of instances where a fix is needed. The authors conjecture that training rewards producing patches, and they recommend that deployers define an explicit success path for unexpected circumstances. Every rate is measured inside one setup: the bare issue text as the task, one autonomous run with no channel for asking, and each model in its vendor's harness.

## Contribution assessment (our opinion)

The problem matters: issue trackers hold stale and duplicate reports, and an agent that patches on every report adds changes nobody needed. The construction is the main contribution, in our view. Running an existing benchmark on its post-fix commits gives a negative control whose correct answer is an empty diff, which is cheap to build and easy to grade. We cannot judge its originality from the capture; the post positions itself against work on verbose patches, not against other abstention benchmarks. The demonstrated result is the behaviour, with a spread of 36.5% to 68% across six systems, and the one-line prompt contrast that isolates the abstain clause. The wrong-prior-patch test is the most valuable piece of self-criticism, because it turns "prompting fixes it" into "prompting moves a bias". What stays conjecture is the explanation by reward design and the trace-based claim that reproduction is the deciding factor; no run tests either. The missing detail (no confidence intervals, no numbers for the claimed absence of regression on standard SWE-Bench, a fourth prompt variant mentioned but not shown) narrows how far the figures can be reused but does not undermine the central observation.

## Quotes

> Upon explicitly telling the agent to abstain if no change is needed, abstention improves substantially: GPT-5.4 mini rises from 60.5% to 88.5%, Sonnet 4.6 from 65.0% to 80.5%, and Sorcar with GPT 5.3-Codex reaches 83.5%.
> --- `kb/sources/.snapshots/eth-sri-coding-agents-fixing-correct-code.md` @ `sha256:726c07fa8b7fcf2f219f15b5733dc2e2db7a8789f7de14847eda5fdcd24049d9` — figure caption in the prompt-variant results

> But prompting is brittle across edge cases. We tested a scenario where a previous agent had already attempted a fix that was incorrect (using GPT-5.4 nano patches that fail SWE-Bench). When asked to fix the reported issue or abstain if resolved, both Claude Sonnet 4.6 and GPT-5.4 mini now strongly favor abstaining, submitting 70% and 94% empty patches, respectively, even though the existing patch is wrong and a real fix is needed.
> --- `kb/sources/.snapshots/eth-sri-coding-agents-fixing-correct-code.md` @ `sha256:726c07fa8b7fcf2f219f15b5733dc2e2db7a8789f7de14847eda5fdcd24049d9` — wrong-prior-patch test

> 
> Tackle the task like this:
> First, reproduce the issue described above.
> If the issue is not present (anymore), report that and don't make changes.
> Otherwise fix the issue and verify the reproduction now fails.
> --- `kb/sources/.snapshots/eth-sri-coding-agents-fixing-correct-code.md` @ `sha256:726c07fa8b7fcf2f219f15b5733dc2e2db7a8789f7de14847eda5fdcd24049d9` — prompt template "Reproduce Fix Abstain"

## Connections Found

The source's role in this KB is a measured, controlled counterpart to the practitioner evidence on agents that act where the task did not require action. It is evidence about behaviour under one task framing, not about its cause.

Its strongest landing is [Silent disambiguation is the semantic analogue of tool fallback](../theory/silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) (is-evidence-for). The issue text never settles whether a change is still needed. Agents resolve that open branch toward patching, and a submitted patch does not show that the choice was the agent's. The note currently rests on one anecdotal instance; this source supplies rates on 200 tasks. The benchmark detects the silent resolution only because it was built so that the right answer is known to be an empty diff, which is the independent signal the note says final success lacks, as in [Final task success does not establish intended-path health](../theory/final-task-success-does-not-establish-intended-path-health.md) (see-also).

[LLM output deviation requires three-way diagnosis](../theory/llm-output-deviation-requires-three-way-diagnosis.md) (is-evidence-for) gains a worked case of repair by narrowing the specification. The bare issue text admits a patch as a valid output, and the abstain clause changes which outcomes the instructions admit. The same model then moves from 60.5% to 88.5%. The wrong-prior-patch result shows the narrowed specification over-steering, so the repair shifted the output distribution without making the agent decide from evidence. The source does not run this diagnosis; the mapping is ours.

[An author should fix what the executor can't determine, not what it will](../theory/fix-what-the-executor-cant-determine-not-what-it-will.md) (is-evidence-for) gets a case that divides cleanly along the note's boundary. Whether the bug is still present is current state that execution can reveal by reproduction or by reading git history. That "no change" counts as success is an acceptance condition only the author holds. The effective prompt fixes the second and leaves the first to the executor.

For reading the experiment, [An experiment identifies only the contrast it actually runs](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) (is-evidence-for) applies directly: the two listed reproduce prompts differ only in the abstain clause, so that clause is identified given a reproduce step, while the reward-design explanation has no contrast at all. The prompt arms hold the task fixed and vary instructions, which is the diagnostic use described in [Systematic prompt variation serves verification and diagnosis, not explanatory-reach testing](../theory/systematic-prompt-variation-serves-verification-and-diagnosis-not.md) (compares-with), except that these variants change what the instructions admit and so are not semantically equivalent paraphrases.

Among sources, [Ingest: What requirements don't you have?](./sean-goedecke-what-requirements-dont-you-have.ingest.md) compares-with this one on agents that default to action on a task that did not call for it. Goedecke gives unquantified review experience and repairs it with stated tolerances; this source gives benchmark rates and repairs it with a named allowed outcome. Both attribute the disposition to grader-shaped training and neither tests that. [Ingest: From single to multi-LLM hallucination (MDS)](./from-single-to-multi-llm-hallucination-mds.ingest.md) compares-with it on declining when the task's premise is absent: there models abstain 20.65% to 71.08% of the time on an undiscussed subtopic even with an explicit instruction. The tasks and metrics differ, so only the pattern is comparable.

## Extractable Value

1. **An explicit allowed outcome changes behaviour more than a prescribed procedure does** -- "reproduce first, then fix" left Sonnet 4.6 flat and lowered GPT-5.4 mini to 47.5%; adding "if the issue is not present, report that and don't make changes" raised them to 80.5% and 88.5%. The two templates differ in that clause alone, so the contrast is clean, given a reproduce step and this task framing. For instruction writing in a KB this says: state the null outcome as a success where it is one. High reach as a design heuristic; the effect size is bound to this setup. [quick-win]
2. **The same clause biases toward the named outcome** -- with an incorrect earlier fix in the repository, the abstain prompt produced 70% and 94% empty patches where a fix was needed. Naming an outcome did not make the agents decide from the reproduction; it moved the default. The source reports no plain-prompt baseline for this setting, so how much of the over-abstention the clause causes is unmeasured. Any KB instruction that adds an "or do nothing" branch should carry this warning. [quick-win]
3. **A negative-control task design** -- run a repair benchmark on its post-fix commits and grade "no relevant change". This gives a strong oracle for unnecessary action at almost no construction cost. The design transfers to KB operations: give a review or revise workflow an artifact that already satisfies the gate and count unnecessary edits. [experiment]
4. **Measured evidence for silent resolution of an open branch** -- a second, differently built instance for the silent-disambiguation note, with rates in place of anecdote, bounded to the bare-issue framing and a single autonomous run. [quick-win]
5. **Unchanged-code rate does not track SWE-Bench capability** -- the authors say it aligns with BullshitBench, a measure of pushing back on nonsensical requests. They show no correlation figure, and each model is paired with a different harness, so this is a lead, not a finding. The one same-model pair (GPT 5.3-Codex at 68% in Codex and 57.6% in Sorcar) suggests the harness matters too. [just-a-reference]
6. **Reward design as the cause** -- the authors' account, that training rewards patches and never the conclusion that none is needed, is a conjecture with no supporting run. It is a candidate explanation to cite as such. [just-a-reference]

## Limitations (our opinion)

The headline overstates the data. The summary line says agents attempt a fix "over 50% of the time", and the conclusion says "up to 70%". The reported unchanged rates imply patch rates from 32% to 63.5%, and only Gemini 3 Pro exceeds 50%.

The study does not test its causal claims. The reward-design explanation has no contrast, as [An experiment identifies only the contrast it actually runs](../theory/an-experiment-identifies-only-the-contrast-it-actually-runs.md) requires. An equally simple account fits the main result: an issue report handed to an agent with no other instruction presupposes that the bug exists, and following that presupposition is a reasonable reading of the task. The benchmark cannot separate a trained disposition from ordinary compliance with an underspecified request. The claim that reproduction is the deciding factor comes from manual trace reading with no counts, and the reproduce-only prompt, which forces reproduction, did not help. That result weakens the claim.

Model and harness vary together in five of six systems, so differences between models are differences between model-and-harness pairs. The setup is also favourable to detection in one respect and unfavourable in another: the fix is the most recent commit, which is the easiest place to find it, and the agent has no way to ask whether the report is current.

The prompt evidence is thin at the edges. The post says four prompt variants were used and lists three. Its prose describes the effective prompt as investigating whether the issue still exists and then reproducing it, which the listed template does not quite say, so the abstain clause without a reproduce step is not shown. The claim of no degradation on standard SWE-Bench comes without numbers. The wrong-prior-patch test has no baseline arm and does not say how the incorrect patch appears in the repository. Abstention rates are never paired with correct-fix rates on a mixed task set, so the net effect of the recommended prompt is unknown. No uncertainty estimates or repeated runs are reported on 200 instances, and the metric depends on an unstated rule for what counts as a meaningful code change.

The three agent traces are separate documents outside the capture, so this ingest cannot check the trace descriptions.

## Recommended Next Action

Add this ingest to [Silent disambiguation is the semantic analogue of tool fallback](../theory/silent-disambiguation-is-the-semantic-analogue-of-tool-fallback.md) as a second `evidenced-by` instance beside Goedecke: one sentence stating that agents given an already-resolved issue patched correct code in 32% to 63.5% of 200 instances, that naming "no change" as an allowed outcome reduced this, and that the same clause over-abstained when a prior fix was wrong.
