---
description: "Noisy duels can hide the difference between incomparable alternatives and close rivals. Decoy comparisons expose what a pairwise KB evaluation would need to recover every undominated candidate."
source: https://arxiv.org/abs/1602.02706
captured: "2026-12-24"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 0fa0b7272c4af53c6a58f23c4839c78f9bdbcdf2dd92640b5bf54e6296df7ddd
ingested: "2026-12-24"
type: types/ingest-report.md
domains: [dueling bandits, partial orders, Pareto front identification, decoy arms]
tags: [evaluation]
learning_claims: true
---

# Ingest: Decoy Bandits Dueling on a Poset

## Classification

Liva Ralaivola and Julien Audiffren, researchers affiliated with Aix Marseille University and ENS Cachan respectively, present a [2016 arXiv preprint](https://arxiv.org/abs/1602.02706) with formal algorithms, proofs, simulations and a MovieLens illustration.

## Summary

The goal is to find every undominated alternative in a finite partial order, not to pick one winner. In the paper's partially observable model, independent duels between incomparable alternatives produce fair coin flips. A comparable pair can have an arbitrarily small advantage, so no fixed sample budget reliably separates the two cases uniformly. UnchainedBandits removes clear losers at successively finer tolerances. It then compares each survivor against degraded versions (decoys) of other survivors. Valid decoys preserve incomparability while giving an alternative that dominates the original a known minimum advantage over its decoy. The authors claim high-probability exact recovery; the direction of dominance needs care beyond the test for comparability. When duels explicitly report incomparability, SlicingBandits instead finds winners along totally ordered subsets. MovieLens supplies no decoys, so the authors report only an approximate set.

## Contribution assessment (our opinion)

The strongest advance over the single-winner methods discussed is to ask what extra observation could distinguish a weak preference from no ordering at all. Proposition 3.2 gives a useful answer for detecting comparability. I would put less weight on exact recovery under the general decoy definition: the distinction between detecting an order and identifying its direction matters for every elimination. The simulations use a more restrictive construction, leaving the practical availability of such probes open.

## Quotes

> In the bandit setting we assume, the draw of two arms that are comparable and that have close values —and hence a probability for either arm to win a duel close to 0.5— is essentially driven by the same random process, i.e. an unbiased coin flip, as the draw of two arms that are not comparable.
> --- `kb/sources/.snapshots/decoy-bandits-dueling-on-a-poset.md:82-85` @ `sha256:0fa0b7272c4af53c6a58f23c4839c78f9bdbcdf2dd92640b5bf54e6296df7ddd`

## Connections Found

The paper sharpens the distinction in [Generate-and-test learning needs only a local comparison](../theory/generate-and-test-learning-needs-only-a-local-comparison.md) between leaving a choice open and assigning equal scores. Keeping both candidates may suffice locally. Certifying both as undominated requires ruling out even a slight advantage of one over the other. That makes the paper a counterpoint to the tournament in [Can pairwise comparison harden soft oracles?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md): even without preference cycles, forcing a winner can discard a genuinely incomparable alternative. The paper does not test LLM judges.

## Learning Claims (our opinion)

UnchainedBandits retains pair-specific win estimates and confidence intervals across direct comparison rounds. It carries surviving candidates into the decoy round, but not the direct estimates: a duel against a decoy measures a different probability. This is within-run learning. Earlier results change which pairs receive further trials and how much new evidence they need. The paper shows no transfer across runs.

Under the [theory builder](../theory/definitions/theory-builder.md) criteria, the estimates have localized content about named pairs. The algorithm consumes them to continue sampling or eliminate a candidate. A finding that one candidate dominates another directly challenges the latter's claim to maximality, but survival so far is not an assertion of maximality. The procedure iterates on those eliminations without reconsidering the model that turns a win rate into dominance. This supports a narrow reading of content-directed criticism at the candidate level, not revision of the comparison rules.

The simulations suggest improved sampling efficiency over UniformSampling with the same synthetic decoys. They do not isolate the effect of retaining estimates. The case also qualifies the [fixed decomposition account](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md): a tiny bias and zero bias yield different distributions, not identical histories in principle. Decoys supply a lower bound on signal strength that repeated direct comparisons alone cannot guarantee.

## Extractable Value

1. **Separate uncertainty from incomparability.** An approximate front must contain all true maxima but may also contain close losers. In a KB selection test, measure lost maxima separately from extra survivors; a single top-choice score hides the difference. [experiment]
2. **Check both directions of a diagnostic comparison.** A weakened candidate can lose to a rival that the original beats. Before using such losses to eliminate originals, check whether the reverse comparison can also signal dominance. [quick-win]

## Limitations (our opinion)

Definition 3.1 does not forbid a weaker original from beating the stronger original's decoy. Consider a chain ordered from best to worst as A, B, A′, B′, with every strict advantage at least Δ. A′ and B′ qualify as decoys of A and B. Both A over B′ and B over A′ signal a win. Proposition 3.2 correctly detects comparability, but Algorithm 2 can return the wrong direction if it checks B over A′ first. Proposition 3.4 avoids this case by making A′ incomparable with B. Constructing that relation presupposes information about the very order being sought; simply degrading an item need not reproduce it.

On generated orders, both UnchainedBandits and UniformSampling use constructed decoys. Their comparison tests sampling strategies, not whether decoys work better than direct evidence alone. SlicingBandits changes both the strategy and the information available. On MovieLens, sampling users who rated both films and breaking ties randomly yielded five survivors among 159 films at ε = 0.05. Three also ranked in the top five by average rating. Without a known front, that overlap measures neither recovery accuracy nor the benefit of decoys.

## Recommended Next Action

Add a test case to [Can pairwise comparison harden soft oracles?](../theory/questions/can-pairwise-comparison-harden-soft-oracles.md) with separately adjudicated close wins and incomparable pairs, and score how often the tournament discards an undominated candidate.
