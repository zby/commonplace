# Articles

Writing from the Commonplace knowledge base for readers outside the project — researchers and builders of agent and knowledge systems. Each article stands on its own, carries a byline and lifecycle status, and links into the KB it was distilled from.

Articles circulate in three states. A draft may change without notice and carries a visible banner inviting comments. A working paper is revisable on the record: its claims are still open, it carries a version and a revision date, and it invites counterexamples. A published article is frozen — corrections appear as dated annotations or superseding articles, never as silent rewrites.

## Working papers

Nothing circulating yet.

## Published

Nothing published yet.

## Presentations

- [Where It Lives Is Not What It Is — ASISAS 2026 slides](./asisas-2026-talk.html) — HTML deck prepared for a 10-minute talk and 2 minutes of questions, based on the [June 23 position paper](../sources/where-it-lives-retained-adaptation-2026-06-23.ingest.md). Use arrow keys, space, or click to navigate.

The paper is published as Zbigniew Łukasiak, ["Where It Lives Is Not What It Is: An Architectural Vocabulary for Retained Adaptation in Agentic Systems"](https://link.springer.com/chapter/10.1007/978-3-032-39143-8_24), in *Software Architecture. ECSA 2026 Tracks and Workshops*, Lecture Notes in Computer Science, Springer, 2026, pp. 286–295, doi:[10.1007/978-3-032-39143-8_24](https://doi.org/10.1007/978-3-032-39143-8_24).

The deck uses *memory* for the audience-facing term and *natural-language*
in place of the paper's *prose*. It derives the three representational forms
from assigned consequences and localization; the terminology and derivation
are explained in [representational form](../theory/definitions/representational-form.md).
The slides show the terminology changes with strikeouts.

## In draft

- [What should one generation of AI agents leave for the next?](./what-should-one-generation-of-ai-agents-leave-for-the-next.md) — Commonplace’s research program. Can agents use inherited knowledge to make decisions more cheaply, discover new problems and improve their own methods of inquiry?
- [Testing Whether an Agent Can Improve Its Own Methods](./testing-autonomous-selection-based-learning.md) — how to test separately whether a change helped and whether the agent made the decision on its own. The first proposed experiment asks when to revise a routing standard, fix its enforcement or leave both alone.
- [Bootstrapping an Autonomous Improvement Loop in Commonplace](./bootstrapping-autonomous-selection-based-learning.md) — how we use Commonplace to develop its own methods with a human operator. The proposed test withholds the operator’s decisions one kind at a time. We have not yet demonstrated that transfer.
- [What an Automated Reviewer Should Measure](./what-an-automated-reviewer-should-measure.md) — a proposal for automated review of explanatory articles, especially theory revisions. The reviewer assesses *explanatory reach* and *explanatory economy*, relative to a declared reader's prior account, as evidence of compression progress: capturing more of a domain's structure, or the same structure more simply. It gives the reviewer's procedure: recover five parts of a revision, derive consequences beyond the motivating cases, check them, and record the extra assumptions each extension needed. That leaves two claims to test separately: whether the assessment tracks compression progress, measured by predictive coding where that is feasible, and whether that progress improves the reader's performance on relevant tasks. A favourable assessment does not certify an article's evidence or reasoning. Nothing in it has been run.

- [What Does a Learning System Gain by Retaining a Theory Rather Than Just the Fix?](./what-does-a-learning-system-gain-by-retaining-a-theory.md) — uses a build failure to distinguish three possible benefits: a diagnosis can guide search, a faulty premise can be revised separately, and a tested explanation can save work on the next job.

### Earlier drafts awaiting rewriting

These earlier companions use the [four conditions for criticism of stated theories](../theory/definitions/theory-builder.md). The testing and software house articles propose experiments. The survey is a historical comparison of results reported by other groups.

- [Testing Whether a Theory Builder Learns](./testing-whether-a-theory-builder-learns.md) — sets a modest first testing goal: show under controlled conditions that retained revisions causally improve later capacity and stay revisable. Gives seven tests that expose the causal role of retained state (retention, use, withholding, perturbation, reconstruction, transfer, revision), separates task success from learning, sketches controlled task families in which the revised builder is run against its declared seed on fresh instances whose answers are fixed outside it, with a declared evidence interface and controls, records what people contribute operation by operation, defers long-horizon accumulation and compounding, and quotes the three adopted whole-program hypotheses with their refuters. No run has been performed.
- [An Automated Software House as a Second Test of a Theory Builder](./an-automated-software-house-as-a-second-test-of-a-theory-builder.md) — to be rewritten. A comparison with the knowledge base in the research program. It states the conjecture that an automated software house capable of open-ended coherent change can operate practically with models available by 2026-09-02 and held fixed; argues that a house which states, criticizes, and revises its program theory (Naur's term) is a theory builder, and how that squares with Naur's view that the theory cannot be fully written down; explains why software supplies a stronger falsifier than a knowledge base at the price of a harder claim; and defines four conditions a witness run must meet, each with what would fail it.
- [Which Existing Self-Improving Systems Are Theory Builders](./which-existing-self-improving-systems-are-theory-builders.md) — historical draft comparison of eighteen systems, starting with reported tests of retained knowledge and skill improvement. Places each against the four theory-builder conditions and judges reported learning separately: five builders (two with reported gains, three human-staffed without a measured gain), one outside, and twelve unsettled, mostly because the evidence shows an outcome gate rather than criticism of what a retained unit says; no placement turns on how far results persist. Then proposes comparisons that would settle the placements and isolate what criticism contributes.

## Superseded

The research program replaces both the former lead, *Continual Learning with Fixed Model Weights*, and the earlier research note. For the argument about scaling, see [when a bootstrap fits the Bitter Lesson](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md). The [bootstrap article](./bootstrapping-autonomous-selection-based-learning.md) explains which decisions still depend on people.

---

Authoring and publication conventions live in [COLLECTION.md](./COLLECTION.md); [ADR 057](../reference/adr/057-articles-use-an-editorial-profile-and-excluded-drafts.md) records the design.
