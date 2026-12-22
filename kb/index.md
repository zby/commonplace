# Commonplace

**Research on knowledge systems, running as one.**

Commonplace is an open-source wiki where you and your AI agents keep what you discover alongside the instructions and tools you use to do the work.

**Can a community keep making discoveries even if its individual members never gain experience?**

Imagine a scientific community in which every scientist wakes up each morning with exactly the knowledge and abilities they had on graduation day. The books, instruments, programs and experimental results survive. Scientists can even leave instructions for their future selves.

How far could their science progress?

With AI agents we can begin to investigate this question experimentally. We can start each session afresh with the same model, hold human help steady and vary what one session leaves for the next.

**[Read the research program: Can fixed-weight AI agents sustain open-ended progress?](./articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md)** (working draft)

[Browse by topic](./tags/README.md) · [Consult the research with your agent](./consult.md) · [Use Commonplace in your project](./reference/getting-started.md)

## The problem of cumulative progress

An agent can leave a record of everything it does. Eventually, reading the record would take the whole session. Even a perfect search engine wouldn’t help much if understanding the answer required reconstructing years of earlier work.

Consider an astronomer measuring a tiny change in a star’s brightness. She needs to know how much error to allow for and under what conditions the camera was tested. She can use the result of months of calibration without repeating the work herself.

Our conjecture is that **a community of finite agents can keep advancing only if what any one of them must understand to contribute to the next advance stays within what that agent can take in, however much the work behind it grows.** So the community must keep finding ways to let its members rely on earlier work without reconstructing it.

Four questions guide our research. The hypotheses behind them remain untested.

### Can agents reduce what their successors need to understand?

A better index helps the astronomer find the calibration records. A reliable statement of the camera’s limits lets her skip most of them. Can agents [produce such abstractions](./theory/abstraction-can-remove-prerequisites-for-the-next-advance.md) repeatedly and keep them trustworthy? How can we tell whether they’ve reduced the work or just [divided it among more agents](./theory/dividing-prerequisites-across-specialists-is-not-reducing-them.md)?

### Can a growing body of knowledge remain affordable to use?

A short rule might spare a reviewer from reading a hundred past decisions. Someone has to work out the rule, keep it current and notice when it misleads. We study [when that effort pays for itself](./theory/raw-accumulation-does-not-create-usable-memory.md) and [how different agent memory systems approach the problem](./agentic-systems/topics/memory.md).

### What does an agent gain by retaining explanations?

A record of a successful solution tells an agent what worked. [An explanation can tell it which assumption to reconsider](./notes/what-does-a-learning-system-gain-by-retaining-a-theory.md) when the solution stops working. Does that help the agent [adapt with fewer new observations](./theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md)?

### Can agents improve their own methods of investigation?

A discovery can solve today’s problem. It can also change [how a community investigates tomorrow’s problems](./notes/what-would-count-as-a-better-improver.md). Can agents recognize shortcomings in their methods, propose alternatives and [judge which changes are worth making](./notes/can-an-llm-judge-which-changes-are-worth-making.md)?

## Commonplace is our experimental system

**We use Commonplace to develop Commonplace.** The agents that help maintain this site can revise the instructions they follow and the programs that check their work. The next session can [use those changes without a model update](./theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md).

For example, we once checked that readers could reach every note on a topic from its introductory page. That was supposed to save agents a search. The check worked, but the human operator noticed that agents often searched anyway. We [retired the completeness check](./reference/adr/140-tag-heads-are-selective.md). Authors now recommend where to start reading, and a program supplies the full list on request.

Who would have questioned the check without the operator? In [another case](./reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md), two agents asked to reconsider a pair of drafts missed a problem the operator had noticed. We want to [test separately](./notes/how-can-we-test-whether-an-agent-improves-its-own-methods.md) whether agents can take over more of these decisions and whether the resulting work improves.

Today [the operator is part of the system we study](./reference/commonplace-declared-frame.md#the-boundary). Our aim is more useful, better supported knowledge for the human judgment spent.

## Research: how knowledge systems learn from their work

Our [Popperian starting point](./reference/epistemic-stance.md) is that even our best explanations may be mistaken. That applies to our methods of inquiry too. How can we organize work so that later discoveries can expose and correct earlier errors?

- **How does a system learn?** [Selection-based learning](./theory/definitions/selection-based-learning.md) looks at the alternatives a system produces, how it chooses among them and what it retains. In a [proposal-selection loop](./theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md), a proposed change can be rejected, and an accepted change must reach the work it is meant to affect.
- **What counts as improvement?** For [open-ended work](./theory/defining-improvement-for-open-ended-work.md), we may have no single score for all possible outcomes. We can still [compare the alternatives at hand](./theory/selection-based-learning-needs-only-a-local-comparison.md) and study [how an LLM weighs competing considerations](./theory/on-balance-judgment-with-an-llm.md).
- **What should we write down?** We study [claims and instructions people or agents interpret, and rules software applies](./theory/definitions/representational-form.md#applying-the-labels). How should we express them so they can help answer [questions we haven’t thought to ask](./theory/rules-can-support-questions-we-have-not-yet-thought-to-ask.md)?
- **Can the same methods improve the system itself?** [Commonplace as a reflective system](./theory/evidence/commonplace-as-a-reflective-system.md) examines one case in which the system changed its own procedures and identifies where human judgment mattered.

Explore [learning theory](./tags/learning-theory-README.md), [continual learning](./tags/continual-learning-README.md), [self-improving systems](./tags/self-improving-systems-README.md) or [articles and talks](./articles/README.md).

## Practice: an agent-operated LLM wiki

Commonplace packages the methodology running this site as an open-source tool for building a project knowledge base with coding agents. You direct an agent toward outcomes in ordinary language; the agent discovers the conventions, skills, and commands it needs.

- **Discoverable, loadable, composable, trusted knowledge.** Agents work under bounded context ([agent memory requirements](./theory/agent-memory-needs-discoverable-composable-trusted-knowledge-under.md)). [Claims as titles](./theory/title-as-claim-enables-traversal-as-reasoning.md) and [explicit link semantics](./tags/links-README.md) make traversal a chain of reasoning rather than keyword search, while source provenance and review mark how strongly to rely on a note.
- **Typed documents with two-part types.** Each document type pairs a syntactic part checked deterministically by software (YAML schema, required fields, links, and structural rules via `commonplace-validate`) with a semantic part checked by agents (prose authoring contracts, traits, and LLM review gates via `commonplace-review`; see [document types as checkable value invariants](./theory/document-types-state-value-invariants-for-procedure-parameters.md)).
- **Start with a sentence.** Write plain text in a `.md` file. No Markdown formatting, title, or frontmatter is required. Commonplace treats it as `text`. Add structure to the same file when it enables a useful check or workflow ([the wikiwiki principle](./theory/wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md)).
- **Explicit doctrine paired with deterministic code.** Skills and prose instructions guide model judgment; Python commands enforce repeatable operations and bookkeeping ([scheduler–LLM separation](./theory/scheduler-llm-separation-exploits-an-error-correction-asymmetry.md)).
- **Separated review and editing.** `commonplace-review` runs headless criteria against notes and never edits them; `commonplace-revise` is the only review/editing workflow that writes a note ([Review and editing system](./reference/README-REVIEW-SYSTEM.md)).

### Maintaining a growing wiki (experimental)

We use these procedures in Commonplace itself. A good first request is: **“What needs attention in this collection? Give me a shortlist before changing anything.”**

- **Find notes that need work.** [Collection triage](./instructions/triage-collection-for-maintenance.md) produces a report of candidates to merge, split, move, rewrite, or retire. It leaves the notes untouched.
- **Review a batch without starting over.** Pick the notes and the question, such as whether each note makes its assumptions explicit. [Batch review](./instructions/run-review-batches.md) reuses results while the relevant parts of the note and the review criterion are unchanged.
- **Work through findings over several sessions.** [Revision triage](./reference/README-REVIEW-SYSTEM.md) lets you accept, reject, or defer findings before editing. Later runs remember what you rejected or deferred.
- **Keep navigation useful.** When a topic page gets hard to scan, [audit its index](./instructions/maintain-curated-indexes.md) for missing notes, confusing groups, and topics worth splitting.

New model reviews are opt-in and incur model costs. You can inspect existing results without launching a review.

### Browse the KB

- **[Consulting Commonplace for another system](./consult.md)** — start here if you (or an agent) are looking for transferable design advice, diagnostic lenses, or real-system comparisons for a separate project.
- **[Topics (tags index)](./tags/README.md)** — the main access path for browsing the KB by topic; each tag head introduces the area, recommends where to start, and links to the complete membership list grouped by collection.
- **[Theory questions](./theory/questions/README.md)** — recurring research questions treated as problem-first starting points beside individual claims.
- **[Articles](./articles/README.md)** — standalone technical articles, drafts, and talks.
- **[Reference](./reference/README.md)** — shipped architecture, contracts, CLI commands, and ADRs.

Pages under [`work/`](./work/README.md) record investigations. If you find a proposal there, check the [reference documentation](./reference/README.md) before describing it as an adopted Commonplace decision.

### Use it yourself

Commonplace is open source. Two ways to put it to work:

- **Point your agent at [Consulting Commonplace](./consult.md)** (`https://zby.github.io/commonplace/consult.html`) or the [GitHub repository](https://github.com/zby/commonplace) when designing agentic systems, context engineering, or memory architecture, so it can draw on the accumulated methodology directly without installing anything.
- **Install `llm-commonplace` in a project** to get the types, conventions, skills, validators, and commands for your own agent-operated knowledge base: see the [GitHub README](https://github.com/zby/commonplace) and [INSTALL.md](https://github.com/zby/commonplace/blob/main/INSTALL.md) for setup, [Getting started](./reference/getting-started.md) for a first worked session, and [Reference](./reference/README.md) or [installation architecture](./reference/architecture.md) for how the system fits together.
