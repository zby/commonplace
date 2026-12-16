# Commonplace

**Research on knowledge systems, running as one.**

LLM-written text can be useful even when no person reads it directly, because it can improve how an LLM answers your questions. Commonplace is a **living doctrine for agent-operated knowledge systems, developed and tested by running one**.

Commonplace combines two things:

- **A research direction — [continual learning with fixed model weights](./articles/continual-learning-with-fixed-model-weights-llm-selected-updates.md) (draft).** A deployed system can learn while its model weights stay fixed by changing what it retains between tasks—procedures, rules, notes, and scripts—through updates that are proposed, evaluated on whether they make later work better, and can be rejected. Our empirical bet is that fixed-weight LLMs can help search for candidate updates and perform that selection for open-ended knowledge work where no single score settles a change, allowing the loop to run without per-update human judgment. No automated end-to-end test of that bet has been run yet.
- **A practical system — an agent-operated LLM wiki.** In the sense [Andrej Karpathy sketched](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f), a persistent, linked Markdown-and-Git layer where agents, directed by people, turn a project's work and sources into retained, connected notes, backed by installable types, skills, validators, and review workflows.

They reinforce each other because memory is about learning: a note earns its keep when it changes what the system does next. A wiki that agents read and edit is the addressable store Commonplace uses, and [real use supplies the problems and criticism](./theory/system-use-selects-theory-fit-without-a-fixed-oracle.md) its judgments draw on. Commonplace also keeps its own operating rules—how it writes, links, validates, and revises notes—inside the store it edits ([reflection](./theory/definitions/reflective-system.md)). When a method improves, [later work reuses it](./theory/an-optimal-long-run-learning-strategy-invests-in-its-own-machinery.md). People still perform many of its operations; the work is moving them to computation.

## Research: how knowledge systems learn from their work

Standard machine learning updates opaque weights against a scalar loss or reward. At the opposite extreme, Schmidhuber's [Gödel machine](./theory/goedel-machines-are-a-proof-governed-case-of-self-modification.md) rewrites its own code only when it can formally prove higher expected utility, which leaves most real-world improvements out of reach. Commonplace explores the middle ground: replacing formal proof with fixed-weight LLMs making local comparisons over a readable, addressable store, relying on reversibility and later evidence to catch mistakes.

- **Core theory:** [selection-based learning](./theory/definitions/selection-based-learning.md) describes learning in terms of alternatives and retention; the [proposal-selection loop](./theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md) is the mechanism under test; [local comparison suffices](./theory/selection-based-learning-needs-only-a-local-comparison.md) explains why costly search removes the need for a global score; [defining improvement for open-ended work](./theory/defining-improvement-for-open-ended-work.md) sets out what a usable improvement standard has to handle; and [on-balance judgment with an LLM](./theory/on-balance-judgment-with-an-llm.md) shows how a model compares remedies (with [necessary preference](./theory/necessary-preference-can-guide-improvement-without-a-global-measure.md) as one formalization).
- **The judgment bet:** [Can an LLM Judge Which Changes Are Worth Making?](./articles/can-an-llm-judge-which-changes-are-worth-making.md) (draft) traces one real decision across evidence-packet and tool-using setups, sketches a three-arm diagnostic test, and separates working definition, judge competence, and framework prompting.
- **Test program:** [Testing Whether an Agent Can Improve Its Own Methods](./articles/testing-autonomous-selection-based-learning.md) (draft) separates human-assisted operation from autonomous model judgment, defines comparisons for admission, targeted correction, criterion revision, and whole-loop net gain, and proposes a first experiment.
- **Continual learning:** Software and KB maintenance can carry lessons from use into later work: durable edits to prompts, rules, schemas, tests, and code change later sessions without touching model weights, provided later work loads or enforces them ([deployed systems can learn with fixed model weights](./theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md), the [continual learning index](./tags/continual-learning-README.md), the [learning theory index](./tags/learning-theory-README.md), and the published ECSA 2026 paper and ASISAS 2026 slides in [Articles](./articles/README.md)).
- **Self-improving and reflective systems:** In the system we aim to build, proposed changes to retained knowledge and working procedures are [evaluated and can be rejected](./theory/a-proposal-selection-loop-requires-search-evaluation-and-retention.md). A [reflective](./theory/definitions/reflective-system.md) installation can apply that same process to its own methods. Today we use Commonplace to develop Commonplace, with the operator participating in proposing, criticizing and selecting changes. Whether an installation working on other problems can sustain improvement without an operator making those judgments is an open question. The [self-improving systems index](./tags/self-improving-systems-README.md), the [improvement loop index](./tags/improvement-loop-README.md), the [robust comparison index](./tags/robust-comparison-README.md), and [Commonplace as a reflective system](./theory/evidence/commonplace-as-a-reflective-system.md) develop the machinery; [What an Automated Reviewer Should Measure](./articles/what-an-automated-reviewer-should-measure.md) (draft) proposes evaluating explanatory revisions by reach and economy.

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
