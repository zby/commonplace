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

- [Can fixed-weight AI agents sustain open-ended progress?](./can-fixed-weight-ai-agents-sustain-open-ended-progress.md) — Commonplace’s research program. Can agents use inherited knowledge to make decisions more cheaply, discover new problems and improve their own methods of inquiry?
- [Testing Whether an Agent Can Improve Its Own Methods](./testing-autonomous-selection-based-learning.md) — how to test separately whether a change helped and whether the agent made the decision on its own. The first proposed experiment asks when to revise a routing standard, fix its enforcement or leave both alone.
- [Bootstrapping an Autonomous Improvement Loop in Commonplace](./bootstrapping-autonomous-selection-based-learning.md) — how we use Commonplace to develop its own methods with a human operator. The proposed test withholds the operator’s decisions one kind at a time. We have not yet demonstrated that transfer.
- [Can an LLM Judge Which Changes Are Worth Making?](./can-an-llm-judge-which-changes-are-worth-making.md) — how to test whether a language model can judge open-ended changes under necessary preference, separating pre-curated evidence packets from tool-using inquiry under a budget.
- [What an Automated Reviewer Should Measure](./what-an-automated-reviewer-should-measure.md) — a proposal for automated review of explanatory articles, especially theory revisions. The reviewer assesses *explanatory reach* and *explanatory economy*, relative to a declared reader's prior account, as evidence of compression progress: capturing more of a domain's structure, or the same structure more simply. It gives the reviewer's procedure: recover five parts of a revision, derive consequences beyond the motivating cases, check them, and record the extra assumptions each extension needed. That leaves two claims to test separately: whether the assessment tracks compression progress, measured by predictive coding where that is feasible, and whether that progress improves the reader's performance on relevant tasks. A favourable assessment does not certify an article's evidence or reasoning. Nothing in it has been run.

## Superseded

The research program replaces the former lead (*Continual Learning with Fixed Model Weights*), the earlier research note, and the earlier theory-builder companion drafts (*Testing Whether a Theory Builder Learns*, *An Automated Software House as a Second Test of a Theory Builder*, and *Which Existing Self-Improving Systems Are Theory Builders*). The worked comparison of retained theories against bare fixes now lives in [What does a learning system gain by retaining a theory?](../notes/what-does-a-learning-system-gain-by-retaining-a-theory.md). For the argument about scaling, see [when a bootstrap fits the Bitter Lesson](../theory/a-bootstrap-fits-the-bitter-lesson-only-if-learning-outgrows-it.md). The [bootstrap article](./bootstrapping-autonomous-selection-based-learning.md) explains which decisions still depend on people.

---

Authoring and publication conventions live in [COLLECTION.md](./COLLECTION.md); [ADR 057](../reference/adr/057-articles-use-an-editorial-profile-and-excluded-drafts.md) records the design.
