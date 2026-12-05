---
description: "Uses Grünwald's crude two-part MDL as a qualitative proxy for the material an inspection must explain, showing why honest inspection-cost comparisons must fix the unit vocabulary in advance."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, artifact-analysis]
---

# Comparing inspection costs requires fixing the unit vocabulary before the comparison

When estimating how much material an inspector must explain to answer a question about an artifact, [Grünwald's](../sources/grunwald-mdl-tutorial.ingest.md) crude two-part form of the minimum description length (MDL) principle supplies a structural analogy: "The best point hypothesis H ∈ H(1) ∪ H(2) ∪ . . . to explain the data D is the one which minimizes the sum L(H) + L(D|H), where • L(H) is the length, in bits, of the description of the hypothesis; and • L(D|H) is the length, in bits, of the description of the data when encoded with the help of the hypothesis." ([Grünwald, 2004](../sources/grunwald-mdl-tutorial.ingest.md), verbatim).

Mapped onto local inspection, the hypothesis corresponds to the examined block and its rules, and the residual corresponds to what cross-block interface summaries and exceptions add. In [the English prompt-approximation case](./english-can-approximate-a-model-defined-prompt-language.md), the hypothesis is the coarse English account of the prompt's clauses and the residual records observed model behavior left unexplained by that account.

## Why the unit vocabulary must be fixed first

Practical MDL is defined relative to a chosen description method C. Grünwald requires C to be "restrictive enough so that for any data sequence D, we can always compute the length of the shortest description of D that is attainable using method C" ([Grünwald, 2004](../sources/grunwald-mdl-tutorial.ingest.md), verbatim), chosen using prior knowledge of the domain. In artifact inspection, the description method corresponds to the vocabulary of units exposed by the consumption path. Because different paths expose different units (source statements, prompt clauses, runtime kernels), the same artifact carries different description costs under different paths — which matches [representational form](./definitions/representational-form.md)'s rule that opacity is path-relative.

The hypothesis term L(H) is easy to game if the encoding is allowed to shift between compared cases. Grünwald warns that because the length of a fixed hypothesis "can be very large under one code, but quite short under another, our procedure is in danger of becoming arbitrary." ([Grünwald, 2004](../sources/grunwald-mdl-tutorial.ingest.md), verbatim). Any honest comparison of inspection costs across artifacts, representations, or candidate explanations must therefore fix the vocabulary of units before the comparison runs. Changing the unit vocabulary mid-comparison can make either candidate look shorter without changing the underlying difficulty of inspecting it.

## Limits of the proxy

- **Upper bound, not minimum.** A found explanation and its residual give at most an upper bound on the shortest description available in the chosen vocabulary. Practical MDL achieves a computable minimum by restricting the code class C; an ad hoc search that merely retains the shortest explanation found so far need not reach that minimum.
- **No calibrated cost model.** Description length is only a qualitative proxy for the amount of material to explain. It does not measure the work of *finding* a useful partition or *checking* that its interface summaries hold, and no calibrated relation between description length and total inspection effort is established here.
- **Not computed by the KB.** Commonplace computes neither description length nor search-and-verification cost. The proxy's operational use is negative and comparative: it states what a cost comparison must hold constant — the unit vocabulary — and separates explanation length from search and verification work.

## Open Questions

- **Compression versus inspection cost.** Herbert Simon ties near-decomposability to the redundancy that permits compact system descriptions ([Simon, 1962](../sources/herbert-simon-architecture-of-complexity.ingest.md)), and the [epiplexity](../sources/from-entropy-to-epiplexity-rethinking-information-computational.ingest.md) ingest's time-bounded description length is the closest formal neighbor. Whether inspection cost and time-bounded compressibility measure one quantity or two remains open.

---

Relevant Notes:

- [Pre-inspection dependency structure is conjectured to predict where local reading is accurate](./near-decomposability-may-make-local-inspection-affordable.md) — extends: supplies the qualitative explanation-length proxy for the block-plus-interface material examined during local inspection
- [Opacity depends on the inspection question and budget](./opacity-depends-on-the-inspection-question-and-budget.md) — grounds: defines inspection cost relative to question, consumption path, and budget
- [Representational form](./definitions/representational-form.md) — defined-in: defines the consumption path that fixes which vocabulary of units an inspector addresses
- [English can approximate a model-defined prompt language](./english-can-approximate-a-model-defined-prompt-language.md) — exemplifies: illustrates the hypothesis-plus-residual split on coarse English prompt descriptions versus unexplained model behavior
- [Grünwald, A tutorial introduction to the minimum description length principle](../sources/grunwald-mdl-tutorial.ingest.md) — abstracted-from: crude two-part MDL, restricted computable description methods, and the arbitrary-L(H) warning
