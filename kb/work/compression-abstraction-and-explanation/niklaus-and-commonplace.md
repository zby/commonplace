# What can the next experiment inherit from a successful fix?

The operator proposes Joel Niklaus’s experiment as a central comparison for Commonplace. Start by granting its success. **If a system can already learn by rewriting text and code around a frozen model, what does Commonplace hope to add?**

## The result we need to explain

In [Niklaus’s report](../../sources/niklaus-evolve-the-harness.ingest.md#quotes), a model reads the run history, forms a hypothesis and writes a new mechanism. A Python program tests candidates and decides what to keep. With the underlying model frozen, the reported held-out criterion pass rate on Harvey’s Legal Agent Benchmark rose from 63.4% to 80.1%. Whole-task success rose from 0% to 5%. This is evidence of learning in the surrounding system, not an experiment isolating the effect of prose alone.

Even transfer is not the distinguishing claim. In a separate test of one intermediate harness on Nemotron-3 Ultra, Niklaus reports that a tool-call repair removed crashes while prompt instructions tuned for DeepSeek hurt some tasks (recorded as bounded cross-family transfer evidence in [why a harness function is external predicts its fate across upgrades](../../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md#evidence-that-qualifies-the-claim)). A code fix can already embody a useful abstraction. And a proposer that can inspect history may recover an explanation without a separate theory note.

The suspicion worth investigating is narrower. A search can select a good fix without selecting for how well its rationale will guide the **next investigation**. A score on the original task may reward two fixes equally even when only one leaves successors able to recognize a different problem. This concern applies to Commonplace too: [reflective method revision does not compound by construction](../../theory/reflective-method-revision-does-not-compound-by-construction.md)—even an open loop over methods can saturate on signal-visible local repairs, miss aspect-relative blind spots, or lose its savings to upkeep without changing the next experiment.

## Follow one failure across the two approaches

[Niklaus describes a promotion error](../../sources/niklaus-evolve-the-harness.ingest.md#quotes). People changed the weight assigned to cost. The selection rule compared a new candidate scored under the new formula with an incumbent scored under the old one. A worse candidate won. The automated search did not itself change the objective.

What follows is our proposed reconstruction, not a discovery attributed to the automated run. Imagine three things a successor could inherit from this episode:

1. **A repair:** recompute both scores under the current formula from retained measurements.
2. **An explanation:** the score depends on the evaluation rule as well as the candidate. A rule change can reverse a comparison without either candidate changing. If we lack the measurements the new rule needs, recomputation alone cannot fix it.
3. **An abstraction:** make the basis of comparison explicit. Give a comparison procedure the observations and the rule to apply, or require it to flag incompatible inputs. A successor can then use the procedure without reconstructing the original failure.

Where might **compression** enter? Suppose Commonplace compares two review procedures by the fraction of defects they catch. Someone expands the definition of a defect to include unsupported attributions. Old reports record only broken links. Reapplying a formula to the old totals cannot reveal missed attributions. The shared explanation suggests a new question: can we reassess the old documents under the new definition, or must we declare the comparison unresolved?

One account may replace separate warnings about cost weights, review rubrics and other changing criteria. Charge for the common account, the work of recognizing each instance and the exceptions. If readers still reconstruct every episode, nothing has been saved. If the account prompts an investigation of missing observations that nobody proposed in the original task, it has done more than shorten a description.

## What would distinguish the approaches?

Compare successors on the **same later problems**, not a legal benchmark score against a wiki metric. Give every group the working repair and access to the same history, including prior hypotheses. Vary what is additionally available: a short reminder, the explicit explanation, or the reusable comparison procedure. Include a case where stored measurements suffice, one where they do not, and one where the rule change cannot affect the decision.

- Do successors notice the issue without being told which earlier failure matters? Trace what changed their proposed test. If we supply the new question, we test application rather than discovery.
- Does the explanation improve on the reminder or on what agents reconstruct from code and traces? Does the procedure alone account for the gain? Include authoring, retrieval, verification and human judgment in the comparison.
- Does a new distinction discovered in that investigation become a premise for yet another advance? One successful transfer demonstrates less than a growing chain of discoveries.

If the original history and code do as well at lower cost, the proposed advantage fails here. If only a human sees the connection, we have a finding about the [human–agent system](../../reference/commonplace-declared-frame.md), not autonomous discovery. Neither a score plateau nor a single successful transfer settles how far either approach can go.

Before making a stronger historical comparison, check what the proposer actually received and reused across iterations. Start with the [Meta-Harness analysis](../../agent-memory-systems/reviews/meta-harness.md) and distinguish the general method from Niklaus’s particular run. The question is whether the work we propose to add was already happening, not whether it was called theory building.
