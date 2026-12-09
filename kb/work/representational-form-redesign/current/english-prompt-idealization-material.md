# Extracted material for `english-can-approximate-a-model-defined-prompt-language.md`

This file develops the idealized class of [decomposition class](./decomposition-class.md) for English prompts: the selection of consumers and the semantic-leakage argument. It was extracted from an earlier draft of the form definition. In stage 2 of the [migration staging](./migration-staging.md), fold it into [english-can-approximate-a-model-defined-prompt-language.md](../../../theory/english-can-approximate-a-model-defined-prompt-language.md) alongside that note's existing two-part description-length (`L(D|H)`) section.

---

## English prompt reading as an idealized decomposition

Under an adopted model package, a prompt stays `natural-language` in [representational form](./representational-form.md) while the package's weights and decoding procedure serve as the [governing reference](./governing-reference.md). Conventional clause meanings alone are not enough evidence for an exact prediction of behavior: the shared language assigns clause meanings, whereas the checkpoint's parameters govern execution. For a behavioral question across an input class at a modest budget, the prompt's decomposition class is therefore idealized at best. Two cases fall outside this claim. A structural constraint enforced directly by the decoder, such as a grammar or JSON schema, gives an exact answer to the questions it settles. An inspector who holds other evidence, such as a checked proxy, classifies by that evidence.

Analysing a multi-part prompt or multi-prompt workflow part by part therefore relies on an **idealized decomposition**: the first-order model that each clause does what its conventional English says (atom rule) and clauses do not interfere (composition rule). Under [idealization assessment](../../../theory/domain-pricing-routes-an-exception-to-idealization-assessment.md), that reading earns warrant for a behavioral or edit-prediction question Q only when it carries four commitments:

1. **Declared use and tolerance:** the input domain, behavioral property, and acceptable exception cost (ruling out zero-tolerance guarantees).
2. **Named omitted mechanisms:** consumer departure from a clause's conventional meaning, and cross-part interference in unscoped context ([LLM context is composed without scoping](../../../theory/llm-context-is-composed-without-scoping.md)).
3. **Empirically probed consequence bound:** measured across parts *and* their composed context on the target package and input stream.
4. **Explanatory dominance:** the conventional clause meanings account for the behavioral contrast rather than leaving most of the behavior to residual exceptions (connecting directly to a small residual `L(D|H)` in Grünwald's two-part code).

## Selected class of consumers

Part-by-part English reading does not hold for arbitrary functions over token strings. It holds only for a **selected class of consumers**: models trained and chosen to follow instructions by their conventional meanings and to keep cross-part interference small. Two conditions keep that premise from becoming circular:

- **Independent per-model testing:** instruction adherence and interference sensitivity are tested on a model independently of the particular prompt system under analysis.
- **Known degradation boundaries:** exception bounds loosen where selection pressure is weakest — adversarial inputs, long contexts, and rare clause combinations.

## Semantic leakage and unscoped interference

Even on selected models, departing from a single clause's meaning and interference across composed parts require separate bounds. [Semantic leakage](../../../sources/semantic-leakage-lms-gonen.ingest.md) is undue semantic influence from surrounding prompt words that should not govern the generation; Gonen et al. report Leak-Rate values "well above the 50% random mark and statistically significant" across 13 tested GPT and Llama models, and find that "For Llama models we consistently see that the instruction-tuned models (chat version in Llama 2 and instruct version in Llama 3) leak more than their pretrained-only counterparts." ([Gonen et al., 2024](../../../sources/semantic-leakage-lms-gonen.ingest.md), verbatim).

Unscoped prompt composition therefore exposes the non-interference assumption to three operational hazards:

- **Isolated part probes do not transfer automatically:** probing one clause in isolation does not measure how surrounding clauses or retrieved context steer it, so bounding interference requires testing the composed prompt context.
- **Counter-instructions need not repair below-compliance steering:** because semantic association steers generation without violating an explicit rule, adding *"ignore unrelated context"* need not close the channel ([context contamination operates below an agent's compliance reasoning](../../../theory/context-contamination-operates-below-an-agents-compliance-reasoning.md)).
- **Longer context widens exposure where decomposition is needed most:** as surrounding context grows to accommodate larger tasks or histories, more potentially interfering tokens share the same flat attention window.

Splitting work across separate model calls with narrow interfaces enforced by a `formal-symbolic` harness reduces unscoped cross-part exposure by excluding upstream context instead of instructing the model to ignore it. Each model call's behavioral rule remains idealized and still requires empirical bounding at the interface.
