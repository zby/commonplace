---
description: "On REGEX, frozen LILO libraries helped timed symbolic search, while online model-only runs with anonymous functions lagged uncompressed examples. The cost of preserving earlier performance remains unmeasured."
source: https://arxiv.org/abs/2310.19791
captured: "2027-01-01"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26
ingested: "2027-01-01"
occasion: "As a learner accumulates capabilities, when does the organization of earlier work make it affordable to add a capability while preserving earlier ones?"
type: types/ingest-report.md
domains: [program synthesis, library induction, Stitch compression, AutoDoc]
learning_claims: true
tags: [continual-learning, learning-theory, improvement-loop, self-improving-systems, context-engineering, evaluation]
---

# Ingest: LILO: Learning Interpretable Libraries by Compressing and Documenting Code

## Classification

Gabriel Grand and colleagues at MIT and Harvey Mudd College report their own system and experiments in an [ICLR 2024 paper](https://arxiv.org/abs/2310.19791). They give prompts, component comparisons, example libraries and results across three random seeds.

## Summary

LILO turns recurring pieces of solved programs into functions that later searches can call. It combines language-model proposals with enumeration, uses Stitch to shorten the solution corpus, then uses AutoDoc to generate function names and documentation from examples of use. On string editing (REGEX), a timed enumerator without language guidance solved more test tasks on average with LILO’s frozen libraries than with the base primitives alone. In separate online runs without enumeration, the language model solved fewer tasks on average with anonymous functions than with uncompressed examples. AutoDoc closed only part of that gap (Table 1).

## Contribution assessment (our opinion)

The strongest result is that programs found with language guidance can yield a useful library for a solver that cannot read language. Freezing the library and switching solvers rules out a better test-time prompt as the explanation for the offline gain. It does not tell us which useful computations came from the language model rather than enumeration. The case for better human comprehension is weaker: the authors inspect examples, including misleading descriptions, rather than testing readers.

## Quotes

> These efficiency improvements enable us to re-derive the entire library from L0 at every iteration
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §3, Stitch

> Next, in offline synthesis, we freeze the final library Lf from each online synthesis run and perform enumerative search with no language guidance for a fixed time budget.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §4, evaluation

> REGEX CLEVR LOGO M ODEL max mean std max mean std max mean std DreamCoder LLM Solver LLM Solver (+ Search) L ILO (✂ Search / AutoDoc) L ILO (✂ Search) L ILO 45.60 90.00 91.20 59.40 63.80 93.20 43.93 76.13 76.60 53.20 62.93 77.07 1.53 12.04 13.02 5.38 1.50 14.14
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — Table 1, online, column-major through REGEX

> Base DSL DreamCoder LLM Solver∗ LLM Solver (+ Search)∗ L ILO (✂ Search / AutoDoc) L ILO (✂ Search) L ILO 22.00 42.00 48.60 63.40 60.80 57.60 71.40 22.00 41.60 43.00 55.67 50.73 56.20 64.27 0.00 0.40 5.17 7.51 8.85 2.25 6.31
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — Table 1, offline, column-major through REGEX

> Table 1: Task solution rates for online (upper) and offline (lower) synthesis experiments. We report the best (max), average (mean), and standard deviation (std) test solve rates across model runs.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — Table 1, caption

> Early experiments interfacing the LLM Solver with Stitch [Tab. 1, L ILO (✂ Search / AutoDoc)] revealed a puzzling finding: providing the LLM with abstractions did not help—and in some cases, significantly hurt—downstream synthesis performance.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §4.1, anonymous abstractions

> string editing (REGEX)
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §4, domains

> Error bars show standard deviation across 3 randomly-seeded runs.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — Figure 3, online

> Relative to the LLM Solver baseline, we observed solution rate changes of −30.60 (REGEX), −2.91 (CLEVR), and −11.11 (LOGO) after introducing Stitch compression.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §4.1, contrast with Table 1

> After introducing AutoDoc [Tab. 1, L ILO (✂ Search)], we see mean improvements of +9.73 (REGEX) and +2.27 (CLEVR) over the naive condition. On LOGO, AutoDoc does not improve performance (+0.00).
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §4.1

> ∗ Asterisk indicates Lf computed post-hoc.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — Table 1

> For each completion, we run parsing, type inference, and execution checks to identify valid programs that solve the target task.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §3

> iterations, which governs the number of abstractions produced, and max-arity, which governs the maximum number of arguments that each abstraction can take. For all experiments, we set these to a constant iterations=10 and max-arity=3. We note that Stitch will only produce an abstraction if it is compressive; i.e., it appears in multiple programs, and rewriting the corpus in terms of the abstraction reduces the overall description length.
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — Stitch settings, appendix

> For example, AutoDoc correctly notes that fn 27 works by “incrementing the angle of each side on each iteration,” but this idea is ambiguous in fn 31 (which angle?) and incorrect in fn 34 (the length is constant, not doubling).
> --- `kb/sources/.snapshots/lilo-learning-interpretable-libraries.md` @ `sha256:cd899c04d69608dc6ddd356acfb8223f41a7961d6faf1960b6634cc8050a5b26` — §4.2, critique by authors

## Connections Found

**Offline: what can a fixed search find?** The REGEX results support one premise of [gated code reuse](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md): making checked code callable later can help search. In the same time budget, the enumerator solved 22% of test tasks with the base language alone. It averaged 55.67% with a library extracted after the combined language-model and enumeration baseline, and 64.27% with LILO’s final library (Table 1; standard deviations 7.51 and 6.31 percentage points). The advantage over the base language is clearer than the margin between libraries. The latter compares different solution histories, not just when to refactor an identical corpus.

**Online: do compressed examples help the language model?** Without enumeration, mean REGEX solve rates were 76.13% with uncompressed examples, 53.20% with anonymous functions and 62.93% with AutoDoc (standard deviations 12.04, 5.38 and 1.50 points). These Table 1 means imply a 22.93-point drop for anonymous functions, not the 30.60 points reported in §4.1. Full LILO, which also enumerates programs, averaged 77.07% (standard deviation 14.14 points), close to the uncompressed model-only baseline across three runs.

The online scores measure whole runs, not [whether the model put available knowledge to use](../theory/knowledge-storage-does-not-imply-contextual-activation.md). It could have used the functions unsuccessfully. Nor did the two experiments simply switch consumers of one frozen library: the online solver worked through successive rebuilds.

## Learning Claims (our opinion)

LILO retains programs that pass parsing, type and execution checks. Each round, Stitch starts again from the base language and selects up to ten abstractions that shorten the accumulated corpus after counting their definitions. Rewriting earlier solutions lets them retain a computation even if the rebuilt library drops the helper that performed it.

Against the [theory builder conditions](../theory/definitions/theory-builder.md), the evidence differs by unit:

- **Localized content:** Function bodies specify computations. Their docstrings make separately checkable claims about those computations.
- **Consumption:** Later programs call learned functions, and the language model sees the library and rewritten examples. The offline test demonstrates use of executable definitions independently of the prose.
- **Content-directed criticism:** An input with a mismatched output refutes a proposed program as a solution on that case. Compression tests a different property: whether a fragment saves space. Neither check establishes that a docstring describes the function. The authors spot a claim that movement doubles each step when it stays constant; the automated loop shows no corresponding diagnosis (§4.2).
- **Iteration:** Programs surviving the checks supply the next round’s examples and compression candidates. The paper does not show the system carrying a criticism of a description into its revision.

This is learning across tasks within a run. Frozen-library deployment shows persistence beyond that search, not continued revision across independent runs. We interpret the offline gain as a change in what search can find under a time limit, not in what the [fixed base language can express](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): the functions abbreviate computations already written in that language.

## Extractable Value

1. **Separate preserving a solution from finding it again.** Rebuilding a bounded library from accumulated solutions offers an alternative to keeping every helper callable forever. A regression test should distinguish whether rewritten programs still work from whether a fresh solver can still solve earlier tasks under its old budget. LILO’s aggregate scores do not settle the second question. [experiment]
2. **Test the library with its intended consumer.** A fixed enumerator can expose reusable computation independently of language guidance. For a model reading examples, compare against uncompressed examples as well as anonymous functions: beating the latter alone can mistake partial recovery for a net gain. [quick-win]

## Limitations (our opinion)

The paper simulates lifelong learning with repeated rounds and same-distribution tests in three supplied languages. It does not report per-task losses after each rebuild or the marginal cost of preserving old performance as capabilities accumulate. Appendix C.1 estimates search costs per iteration using proxy API prices. That leaves open whether search savings cover rebuilding and retesting under the [total-cost comparison for gated reuse](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md#scope).

Shorter examples can change which demonstrations fit in a prompt even at similar token counts. The online comparison therefore does not isolate the effect of rewriting the same examples. AutoDoc varies names and descriptions together without enumeration; it does not isolate either effect in full LILO. All main library learners, including the DreamCoder variant, use Stitch. Appendix C.2 compares Stitch with prompted GPT-4 on frozen corpora for compression, not later synthesis.

## Recommended Next Action

In the [matched-stream test](../theory/rediscovery-costs-on-recurring-tasks-can-justify-gated-code-reuse.md#scope), give only one of two otherwise matched systems a bounded library rebuilt from checked solutions. As recurring tasks arrive, track the work between successive first-time solves, including each rebuild. Retest earlier tasks from scratch at their original search budgets.
