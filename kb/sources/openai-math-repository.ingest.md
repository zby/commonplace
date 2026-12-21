---
description: "OpenAI math repository README and history document 756 model-generated manuscripts (~42% Lean-formalized), cascading withdrawals, and proof repairs, evidencing post-hoc verification limits."
source: https://github.com/openai/math
captured: "2026-12-21"
capture: github-raw
capture_scope: excerpt
genre: code-repository
snapshot_sha256: 2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3
ingested: "2026-12-21"
type: types/ingest-report.md
tags: [evaluation, llm-reliability, discovery, learning-theory]
domains: [automated-theorem-proving, lean-formalization, open-problem-evaluation, proof-verification]
---

# Ingest: OpenAI Math Repository (openai/math)

## Classification

Public repository documentation (`README.md`) and release changelog (`history.md`) recording the structure, generation procedure, formalization coverage, and revision history of an evolving mathematical manuscript corpus.
Author: OpenAI, publishing self-reported evaluation outputs from an unnamed internal model and explicitly framing the collection as "raw research data, rather than polished academic papers" while deferring to the mathematics community on credit and precedence.

## Summary

The [`openai/math`](https://github.com/openai/math) repository README and release history document a catalog of 756 mathematical manuscripts organized into 381 families, produced by posing approximately 4,000 open research problems to an unnamed internal OpenAI model after existing mathematical benchmarks saturated. Most results used a single procedure averaging three hours of ChatGPT Pro thinking compute per result, with later releases building on earlier model outputs—for example, November 2026 manuscripts on Euclidean tensor geometry feeding December 2026 manuscripts on arithmetic tensor geometry, transcendence, Beal's conjecture, the abc conjecture, the extended Riemann hypothesis, and the Birch and Swinnerton-Dyer rank conjecture, alongside October 2026 releases on local smoothing and a claimed refutation of the Exponential Time Hypothesis. Formal verification lags manuscript production: the repository reports roughly 42% of top-line results formalized in Lean 4 (300 of 719 as of October 7, 2026), with remaining results unformalized and subject to community review (including an independent working group led by Impagliazzo, Paturi, and Williams for the ETH manuscript). The changelog records concrete maintenance consequences of publishing unformalized proofs: on October 7, a single sign error in one manuscript invalidated two dependent papers (three withdrawals), alongside 14 proof and statement repairs that triggered citation updates in 13 companion manuscripts, and October 26–29 fixes to Lean Comparator configurations and diverging namespaces. Because this record is an excerpt of OpenAI's self-reported documentation without inspection of the underlying PDFs or Lean files, it evidences the operational verification gap and maintenance dynamics rather than the truth of any claimed theorem.

## Quotes

> The vast majority of results were obtained with the same procedure using an unreleased internal OpenAI model. On average, each result used three hours of ChatGPT Pro thinking compute with that model. Over the course of the evaluation, the model was posed approximately 4,000 problems. Aggregating the output into result families and manuscripts and requiring an appropriate level of significance led to the catalog outlined above.
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — README.md, "How the results were produced"

> Exceptions to this fixed procedure include work on a zero-free region for the Riemann zeta function and proof of the Hodge Conjecture for CM abelian varieties. Additionally, the writeup for the Re(s) > 11/12 zero-free region for the Riemann zeta function was human edited for readability.
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — README.md, "How the results were produced"

> *[The extended Riemann hypothesis for Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf)* ([family 384](https://github.com/openai/math/blob/main/CONTENTS.md#family-384)). For every number field, the nontrivial zeros of its Dedekind zeta function lie on the critical line. The case of the rational numbers gives the Riemann hypothesis.
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — history.md, December 12, 2026

> This collection includes results at different stages of verification. Not all have accompanying Lean formalizations. We will continue to update this repository with Lean formalizations as we obtain them.
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — README.md

> The repository has ~42% top-line results formalized.
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — README.md, "Navigating the collection"

> An independent working group of computer scientists led by Russell Impagliazzo, Ramamohan Paturi, and Ryan Williams will examine and explain the proof.
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — history.md, October 26, 2026 (ETH manuscript)

> In “Algebraicity of Weil classes on split abelian eightfolds” a sign error invalidates a stabilization-trace cancellation argument and the construction used by two dependent papers. As a result, we have withdrawn the following three manuscripts:
> --- `kb/sources/.snapshots/openai-math-repository.md` @ `sha256:2a47afe4c95fee940f48a05f4370247025b1b8e2812220b4f6b1ba45fb4e41f3` — history.md, October 7, 2026

## Connections Found

The repository serves as an empirical anchor and boundary case for [The boundary of automation is the boundary of verification](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md): it sharpens the note's discussion of mathematics as a "hard-oracle" domain by showing that scaling informal proof generation across ~4,000 open problems outpaces formal Lean 4 checking (~42% top-line coverage), leaving unformalized proofs dependent on post-release error discovery, withdrawals, and human working-group review. It supplies a non-codebase empirical case for [Maintenance capacity must match harmful-artifact inflow](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md), where one reused sign error invalidated two downstream manuscripts and 14 proof repairs forced citation updates across 13 companion papers. It also supplies a primary-source instance for [Cheap generation breaks text volume as an effort signal](../theory/cheap-generation-breaks-text-volume-as-an-effort-signal.md), as uniform ~3-hour compute generation decouples corpus size (756 manuscripts) from author-side verification—a decoupling OpenAI explicitly acknowledges by labeling the outputs "raw research data."

On mathematical discovery and formal checking, the corpus provides a contrasting case for [Generate and verify with a good oracle reaches any finite configuration](../theory/generate-and-verify-reaches-any-finite-configuration.md) and compares directly with [FunSearch](./mathematical-discoveries-program-search-large-language-models.ingest.md): whereas FunSearch runs a cheap executable evaluator at generation time so every retained construction is verified, `openai/math` admits unformalized manuscripts and applies Lean 4 formalization post hoc. The October 26 and 29 Lean Comparator configuration and namespace fixes illustrate the statement-to-proof formalization boundary in [Causal and proof obligations are two formal routes to assessing explanatory-reach](../theory/formal-systems-assess-explanatory-reach-through-causal-and-proof.md) and compare with [Eigenius](../agentic-systems/reviews/eigenius.md), where kernel proof checking is likewise distinct from checking correspondence to the target claim. Finally, moving from saturated benchmarks to open research problems compares with [Known-target discovery benchmarks show reachability, not discovery closure](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md), [A new Era Of Theory-Driven AI Research](./a-new-era-of-theory-driven-ai-research-2084779496549548323.ingest.md), and [ScientistTwo](./scientisttwo-autonomous-ai-research.ingest.md): removing the known-target proxy oracle immediately exposes prospective proof verification and defect detection as the active bottleneck even after problems are chosen.

## Extractable Value

1. **Generation-time verification versus post-hoc formalization inside hard-oracle domains** -- `openai/math` refines [The boundary of automation is the boundary of verification](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md) and [Generate and verify with a good oracle reaches any finite configuration](../theory/generate-and-verify-reaches-any-finite-configuration.md): even where a formal proof checker (Lean 4) exists, high-throughput informal generation (~756 manuscripts from ~4,000 problems) outruns formalization (~42% top-line coverage), re-exposing the corpus to human review and post-release error correction. [quick-win]
2. **Cascading dependency invalidation in a model-generated corpus** -- The October 7 changelog (one sign error causing three withdrawals across dependent papers, plus 14 repairs forcing 13 companion citation updates) gives [Maintenance capacity must match harmful-artifact inflow](../theory/maintenance-capacity-must-match-harmful-artifact-inflow.md) a concrete non-codebase record of how reused defects multiply remediation load beyond raw artifact count. [quick-win]
3. **Corpus-scale decoupling of text volume from verification effort** -- Producing 756 manuscripts under a uniform ~3-hour compute budget and labeling them "raw research data" gives [Cheap generation breaks text volume as an effort signal](../theory/cheap-generation-breaks-text-volume-as-an-effort-signal.md) a primary-source mathematical case alongside its anecdotal discussion evidence. [quick-win]
4. **Statement-to-proof correspondence failures in formal proof checking** -- The October 26 and 29 Comparator configuration and namespace fixes (for the rational Hodge conjecture formalization) provide a concrete operational example for [Causal and proof obligations are two formal routes to assessing explanatory-reach](../theory/formal-systems-assess-explanatory-reach-through-causal-and-proof.md) that Lean kernel acceptance does not by itself verify alignment between challenge statement and solution. [just-a-reference]
5. **Prospective open-problem evaluation after benchmark saturation** -- OpenAI's shift from saturated math benchmarks to ~4,000 open problems empirically complements [Known-target discovery benchmarks show reachability, not discovery closure](../theory/known-target-discovery-benchmarks-show-reachability-not-discovery.md) by showing that prospective evaluation without an answer key immediately surfaces verification backlog rather than closing discovery automation. [quick-win]

## Limitations (our opinion)

- **Excerpt capture boundary (`capture_scope: excerpt`):** Only `README.md` and `history.md` are captured; none of the 756 manuscript PDFs, LaTeX sources, reasoning summaries, Lean 4 proof files, or Comparator challenge definitions are included. This ingest therefore cannot verify any claimed mathematical result (such as ERH, BSD, Beal's conjecture, or the ETH refutation), confirm the soundness or statement fidelity of any Lean formalization, or audit whether the ~42% figure (300/719 on October 7) still holds after the November and December 2026 additions.
- **Point-in-time repository volatility:** As a live repository changelog, `history.md` records a moving snapshot that already includes withdrawals, proof repairs, and formalization fixes. Later commits may retract, revise, or formalize December 2026 releases whose independent community vetting is still pending.
- **Single-issuer self-reporting and opaque generation procedure:** All counts and process descriptions (~4,000 problems, ~3 hours thinking compute per result, significance filtering) are self-reported by OpenAI for an unnamed, unreleased model. The README notes unspecified exceptions to the fixed procedure—including human editing for readability on at least one writeup—and does not specify how problems were selected, what significance threshold filtered ~4,000 attempts down to 756 manuscripts, or whether cross-family reuse (such as Euclidean tensor geometry feeding arithmetic tensor geometry) was model-initiated or operator-curated.
- **Vocabulary boundary:** The repository uses "verification" for a mix of Lean 4 formalization, Comparator checks, numerical scripts, and post-release community inspection, rather than a uniform hard oracle; readers should not equate its ~42% formalized subset with end-to-end automated verification of the corpus.

## Recommended Next Action

Update [The boundary of automation is the boundary of verification](../theory/the-boundary-of-automation-is-the-boundary-of-verification.md) to incorporate `openai/math` as primary evidence qualifying the "hard-oracle" view of mathematics—distinguishing generation-time hard-oracle filtering from post-hoc formalization (~42% Lean coverage, cascading withdrawals, and human working-group review).
