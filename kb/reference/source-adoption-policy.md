---
description: "How Commonplace decides which borrowed ideas and terms to adopt — a programming fast pass on the symbolic shell, first-principles warrant elsewhere, explicit local conditions for measureless source terms, and direct observation"
type: types/note.md
traits: []
tags: [method-guided-action]
---

# Source-adoption policy

Commonplace draws design ideas from programming-language theory, cognitive science, HCI, legal drafting, and direct observation of its own use. Any source is admissible — the [Agentic Systems](../agentic-systems/README.md) reviews widen the input surface — but each source faces a different adoption gate. This policy is a working stance, not an established theory of cross-domain transfer.

| Source | Gate | Boundary |
|---|---|---|
| Programming patterns | Fast pass | Symbolic shell only (schemas, validators, typed artifacts, version control); stops at the LLM's interpretive core |
| Cognitive science, HCI, other fields | First principles | Adopted only when derived from LLM/KB constraints |
| Legal drafting | Eligible, untested | Shares natural-language ambiguity, but no borrowed technique has been tested yet |
| Direct observation | Separate local path | Bypasses the borrowing gate; gains weight through recurrence |
| Borrowed hedged terms | Explicit local conditions | Kept at attribution sites when the source's measure and theorem stay behind |

## The programming fast pass

Commonplace adopts programming patterns — types, validation, testing, progressive compilation, version control, structural typing, and structural refinement as gradual typing — without first deriving why each transfers. The working hypothesis is that agents interpreting prompts and interpreters executing code are both bounded processors composing text under constraints, so these patterns transfer through shared mechanism rather than analogy.

Both programming systems and this KB are formal (frontmatter schemas), compositional (linked notes), and text-based (Markdown files). The fast pass covers this *symbolic shell* — schemas, validators, typed artifacts, and version control — where the substrates coincide. Patterns that depend on deterministic execution stop at the LLM's interpretive core, which reads underspecified natural language probabilistically.

[Thalo](../agent-memory-systems/reviews/thalo.md) — an independent knowledge-management project that built a Tree-Sitter grammar, typed entities, and validation rules — provides convergence evidence that another team reached for the same tooling. That convergence corroborates this tooling direction, though it is also consistent with shared engineering priors.

## First principles: the gate for everything else

Non-programming patterns need first-principles support: Commonplace adopts them when it can derive *why* they work from its own constraints — finite context windows, no import mechanism, text-only reasoning, and loaded items competing for attention. [Context loading economy](../theory/instruction-specificity-should-match-loading-frequency.md) and [directory-scoped types](../theory/directory-scoped-types-are-cheaper-than-global-types.md) both follow directly from those constraints without an analogy.

Cognitive-science and HCI patterns pass only under this gate. [Three-space memory](../theory/three-space-agent-memory-echoes-tulvings-taxonomy-but-the-analogy.md) earns adoption because it separates concerns with different churn rates, not because Tulving's taxonomy governs LLM agents. Likewise, the cognitive-psychology claims in [Ars Contexta](../agent-memory-systems/reviews/arscontexta.md) are noted without wholesale adoption, since spreading activation need not predict how a context window behaves.

The stricter gate reflects target fit: human cognition is associative, embodied, and affective, whereas LLM agents process text in a fixed window with no persistent cross-session state. Cognitive-science analogies therefore need independent justification.

## Legal drafting: eligible but untested

Law has a long tradition of solving the same problem — writing natural-language rules interpreted by a judgment-exercising reader — and shares the prompt's medium: [natural language with irreducible ambiguity](../theory/legal-drafting-solves-the-same-problem-as-context-engineering.md). Precedent constrains future readings and canons of interpretation narrow ambiguity, so the parallel is close. Because Commonplace has not yet applied a concrete legal technique successfully, legal drafting remains eligible rather than a fast pass.

## Direct observation: a separate path

Direct observation of this system — the improvement log, friction notes, and prose reviews — bypasses the borrowing gate because it comes from local use. The [verifiability gradient](../theory/verifiability-gradient.md), for instance, emerged from watching patterns in operation.

Commonplace weights observations and constraint-derived arguments differently. Observations are plentiful but individually weak (a single case may reflect a local quirk or current scale) and gain confidence by recurring. Constraint-derived arguments are scarce, carry strength for as long as the underlying commitment holds, and lose that strength if the commitment changes. Following the [wikiwiki principle](../theory/wikiwiki-principle-lowest-friction-capture-then-progressive-refinement.md), observations are captured freely and refined until recurring ones graduate into codified patterns.

## Vocabulary from borrowed sources

Adopting a structural idea from an external source does not adopt its terminology as local KB vocabulary. When a borrowed term folds an approximation qualifier into its name (*nearly* decomposable, *weakly* coupled, *approximately* independent) and relies on an independently measured quantity and a theorem in the source, Commonplace drops it for local claims once that measure and result stay behind ([a borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](../theory/a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md)).

The source term stays at attribution sites where the source's own model is discussed. Local claims state their approximation conditions explicitly: an independently checkable structural condition and tolerance for open-quantified claims, or a first-order model with an ideal-type adequacy record for fixed-regime claims. Unmeasured companion qualifiers (such as *"weak"* interactions or dynamical *"horizon"*) are swept alongside the headline noun. If a local condition recurs enough to earn a name, Commonplace coins a local term defined by its own conditions rather than reusing the source's theorem-bound word.

---

Relevant Notes:

- [A borrowed pattern transfers only as far as source and target share a mechanism](../theory/borrowed-patterns-transfer-only-over-shared-mechanism.md) — rests-on: the general discriminator this policy applies — a fast pass only where the shared mechanism reaches, target-side evidence otherwise
- [A borrowed term's built-in hedge belongs in explicit claim conditions when its measure stays behind](../theory/a-borrowed-terms-built-in-hedge-belongs-in-claim-conditions.md) — rests-on: why borrowed hedged terms stay at attribution sites and move into explicit local conditions when their source measure does not transfer
- [Underspecification and indeterminism complicate programming-pattern transfer](../theory/programming-practices-for-prompts-need-question-specific-evidence.md) — rests-on: why the programming fast pass stops at the symbolic shell and not the interpretive core
- [Legal drafting solves the same problem as context engineering](../theory/legal-drafting-solves-the-same-problem-as-context-engineering.md) — rests-on: the medium-sharing argument behind treating law as an eligible source
- [Instruction specificity should match loading frequency](../theory/instruction-specificity-should-match-loading-frequency.md) — see-also: an example of a first-principles adoption the gate references
- [Directory-scoped types are cheaper than global types](../theory/directory-scoped-types-are-cheaper-than-global-types.md) — see-also: an example of a first-principles adoption derived from the absent import mechanism
- [Thalo](../agent-memory-systems/reviews/thalo.md) — evidenced-by: independent convergence on compiler-like tooling for knowledge management
- [Ars Contexta](../agent-memory-systems/reviews/arscontexta.md) — evidenced-by: the cognitive-science alternative the policy acknowledges but does not adopt wholesale
- [constraining](../theory/definitions/constraining.md) — defined-in: the term for narrowing an artifact's interpretation space
