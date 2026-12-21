---
description: "Proves excess entropy equals mutual information between forward and reverse causal states, establishing causal irreversibility and crypticity as intrinsic asymmetries of stationary stochastic processes."
source: https://arxiv.org/abs/0905.3587
captured: "2026-12-21"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 241bdde693c331643e0b19a8b4ec7ac196f6d233dc40e907b43d6e88a2b522ec
ingested: "2026-12-21"
occasion: "Investigate whether forward and backward prediction require different internal state resources despite symmetric mutual information between past and future, for kb/work/compression-abstraction-and-explanation/."
type: types/ingest-report.md
tags: [observability]
domains: [computational-mechanics, information-theory, stochastic-processes, epsilon-machines]
---

# Ingest: Prediction, Retrodiction, and The Amount of Information Stored in the Present

## Classification

The source is a theoretical physics and information-theory working paper presenting formal definitions, theorems with step-by-step proofs, a constructive calculation procedure, and closed-form worked examples.
Author: Christopher J. Ellison, John R. Mahoney, and James P. Crutchfield at the Complexity Sciences Center and Physics Department, UC Davis, and the Santa Fe Institute; Crutchfield co-founded computational mechanics and $\epsilon$-machine theory, giving strong domain authority on minimal causal-state representations.

## Summary

Ellison, Mahoney, and Crutchfield extend computational mechanics from forward-time prediction ($M^+$) to reverse-time retrodiction ($M^-$) and unify both in a time-symmetric bidirectional machine ($M^\pm$) for stationary stochastic processes. They prove that excess entropy—the mutual information between past and future, $E = I[\overleftarrow{X}; \overrightarrow{X}]$—equals the mutual information between predictive and retrodictive causal states ($E = I[S^+; S^-]$). Although entropy rate ($h_\mu^+ = h_\mu^-$) and excess entropy ($E$) are time-symmetric, minimal stored internal state information can differ by scan direction ($C_\mu^+ \neq C_\mu^-$), defining causal irreversibility ($\Xi = C_\mu^+ - C_\mu^-$). Unifying the two machines yields $C_\mu^\pm = E + \chi$, introducing crypticity ($\chi = H[S^+|S^-] + H[S^-|S^+]$) as the internal state information hidden from observed sequences even for an optimal predictor. To compute these invariants directly, the paper composes time reversal and mixed-state presentation ($M^+ \xrightarrow{T} \widetilde{M}^+ \xrightarrow{U} M^-$) and works out closed-form results for the Random Noisy Copy, Even, Golden Mean, and Random Insertion processes.

## Contribution assessment (our opinion)

This paper addresses a genuine foundational problem in computational mechanics: relating an observed complexity measure (excess entropy $E$) to the minimal internal state memory required for optimal prediction ($C_\mu$), and calculating $E$ analytically where direct empirical estimation is notoriously slow. Its main contribution is conceptual and mathematical clarity—separating predictability ($h_\mu$), observed shared information ($E$), stored internal memory ($C_\mu$), directional state-cost asymmetry ($\Xi$), and hidden state overhead ($\chi$), backed by exact proofs and illuminating counterexamples (the reversible Golden Mean process is cryptic; the Random Insertion process is causally irreversible despite symmetric $E$ and $h_\mu$). Within the paper's scope, the proofs for the core identities are solid and the Appendix closes the practical gap left by the unproved minimality conjecture for $U(T(M^+))$, though the empirical slow-convergence critique of $E$ is only asserted and deferred to companion work. Originality should be qualified: this is the full-proof expansion of the authors' earlier announcement (arXiv:0902.1209) building on Crutchfield's established $\epsilon$-machine framework, so its likely lasting significance is as a clean reference formalism for stationary process structure rather than a standalone empirical breakthrough.

## Quotes

> This is the Shannon information contained in the causal states—the statistical complexity [2]:
> --- `kb/sources/.snapshots/ellison-mahoney-crutchfield-prediction-retrodiction-2009.md:209-209` @ `sha256:241bdde693c331643e0b19a8b4ec7ac196f6d233dc40e907b43d6e88a2b522ec` — Statistical complexity

> Definition. A process’s causal irreversibility [21] is: Ξ(P) = Cµ+ − Cµ− . (15)
> --- `kb/sources/.snapshots/ellison-mahoney-crutchfield-prediction-retrodiction-2009.md:751-754` @ `sha256:241bdde693c331643e0b19a8b4ec7ac196f6d233dc40e907b43d6e88a2b522ec` — Signed difference

> If p = q = 1/2, for example, these give us Cµ+ ≈ 1.5219 bits, Cµ− ≈ 1.8464 bits, and hµ = 3/5 bits per measurement. The causal irreversibility is Ξ ≈ 0.3245 bits.
> --- `kb/sources/.snapshots/ellison-mahoney-crutchfield-prediction-retrodiction-2009.md:2033-2034` @ `sha256:241bdde693c331643e0b19a8b4ec7ac196f6d233dc40e907b43d6e88a2b522ec` — Random Insertion Process

## Connections Found

For the current inquiry into directional prediction cost and hidden structure, this paper acts as a **formal counterpoint and technical basis**. Relative to [Ingest: From Entropy to Epiplexity: Rethinking Information for Computationally Bounded Intelligence](./from-entropy-to-epiplexity-rethinking-information-computational.ingest.md)—which attributes left-to-right versus reverse ordering differences (Paradox 2) and inaccessible structure to observer computational bounds—Ellison et al. prove that directional representation asymmetry ($\Xi = C_\mu^+ - C_\mu^-$) and hidden internal state ($\chi = C_\mu^\pm - E$) persist even for unbounded optimal predictors as intrinsic invariants of stationary stochastic processes. On the same axis, it compares with [Information value is observer-relative](../theory/information-value-is-observer-relative.md) by isolating process-intrinsic hiddenness (under self-decoding from $\Pr(\overleftarrow{X}, \overrightarrow{X})$) from the observer-relative compute, prior-knowledge, and goal constraints that note foregrounds. It also sharpens [Ingest: Simplicity, hidden in complexity](./08-simplicity-hidden-in-complexity.ingest.md) by separating observed shared information ($E$), minimal stored memory ($C_\mu$), and unavoidable modeling overhead ($\chi$) even for a fixed prediction task and unique minimal representation. Finally, on observational underdetermination, crypticity ($\chi^+ = H[S^+|S^-]$) provides a formal parallel to [Final task success does not establish intended-path health](../theory/final-task-success-does-not-establish-intended-path-health.md): even the entire future of a stationary process can leave its minimal predictive state uncertain, whereas the theory note examines when a terminal task outcome hides whether an intended tool path or a fallback ran.

Terminology note: the paper's "causal states" ($S^+, S^-$) are predictive or retrodictive equivalence classes of observed sequences, not interventional causal mechanisms; its "statistical complexity" ($C_\mu = H[S]$) is the Shannon entropy of those Markovian states, not model-selection code length or cross-session agent memory.

## Extractable Value

1. **Symmetric mutual information does not imply symmetric internal state resources ($\Xi = C_\mu^+ - C_\mu^- \neq 0$)** -- Directly answers the inquiry: for stationary stochastic processes, forward prediction and backward retrodiction always have equal entropy rate ($h_\mu^+ = h_\mu^-$) and share the same past–future mutual information ($E = I[S^+; S^-]$), yet can require strictly different minimal stored state information ($C_\mu^+ \neq C_\mu^-$). The Random Insertion Process proves this constructively ($C_\mu^+ \approx 1.5219$ bits vs. $C_\mu^- \approx 1.8464$ bits at $p = q = 1/2$, giving $|\Xi| \approx 0.3245$ bits), demonstrating that directional cost asymmetry can be process-intrinsic rather than solely an artifact of bounded-compute learners as in [Ingest: From Entropy to Epiplexity](./from-entropy-to-epiplexity-rethinking-information-computational.ingest.md). [quick-win]

2. **Two-factor split for inaccessible structure: process-intrinsic crypticity vs. observer-bounded extraction** -- Crypticity ($\chi = C_\mu^\pm - E = H[S^+|S^-] + H[S^-|S^+]$) quantifies internal state information that remains hidden from observed sequences even for an unbounded optimal predictor (e.g., the order-1 Markov, microscopically reversible Golden Mean Process has $E \approx 0.2516$ bits vs. $C_\mu^\pm \approx 1.5850$ bits and $\chi \approx 1.3334$ bits at $p = 1/2$). Read alongside [Information value is observer-relative](../theory/information-value-is-observer-relative.md) and [Ingest: From Entropy to Epiplexity](./from-entropy-to-epiplexity-rethinking-information-computational.ingest.md), this separates irreducible process opacity from observer-side compute, prior-knowledge, and framing limits. [deep-dive]

3. **Prediction ($E$) and internal modeling ($C_\mu$) diverge even for unique minimal representations** -- Theorem 1 and Proposition 3 ($C_\mu^+ = E + \chi^+$) show that minimal stored memory strictly exceeds observed past–future shared information whenever $\chi^+ > 0$, framing crypticity as unavoidable modeling overhead rather than redundant waste. This gives a rigorous anchor for separating prediction from structural modeling in [Ingest: Simplicity, hidden in complexity](./08-simplicity-hidden-in-complexity.ingest.md) without relying on heuristic compressors or arbitrary hypothesis vocabularies. [quick-win]

4. **Analytical calculation of $E$ cautions against naive finite-sample mutual-information estimates** -- The two-step operator $M^+ \xrightarrow{T} \widetilde{M}^+ \xrightarrow{U} M^-$ yields closed-form expressions for $E$ (with the Appendix proving sufficiency for $\Pr(S^+|S^-)$ even if $U(\widetilde{M}^+)$ is not minimal), and the authors note that empirical estimation of $E$ can converge too slowly to be tractable even for low-complexity processes such as the Even Process. Useful as a reference caution when evaluating empirical mutual-information diagnostics. [just-a-reference]

## Limitations (our opinion)

All proofs assume a stationary, discrete-alphabet stochastic process whose exact distribution $\Pr(\overleftarrow{X}, \overrightarrow{X})$ is known under self-decoding (no prior knowledge, interventions, or distribution shifts), and the worked examples restrict to discrete recurrent causal states. Those assumptions bound direct transfer to non-stationary environments, interventional causal models, or finite-sample inference.

The formalism also models an unbounded optimal predictor with exact equivalence classes. While that cleanly isolates process-intrinsic asymmetry and crypticity, it abstracts away the computational budgets, prior knowledge, tools, and task goals that govern [Information value is observer-relative](../theory/information-value-is-observer-relative.md) and agent-operated KB design.

Several secondary claims remain open or unsubstantiated within the paper itself: the minimality of $U(T(M^+))$ is left as a conjecture (though the Appendix shows the construction still suffices to compute $\Pr(S^+|S^-)$ assuming finite-state predictive equality can be checked); the claim that $\Xi = 0$ implies $P^+ \sim P^-$ up to simultaneous alphabet and causal-state isomorphism is also an unproved conjecture; and the warning that empirical estimation of $E$ converges intractably slowly is asserted qualitatively and deferred to unpublished companion work rather than backed by convergence bounds or experiments here.

The memory comparison measures the Shannon entropy of the causal states. It measures neither the time needed to compute a prediction nor the size of the model description.

The Random Insertion example has an apparent sign error. At $p = q = 1/2$, equation (15) gives $\Xi = C_\mu^+ - C_\mu^- \approx 1.5219 - 1.8464 = -0.3245$ bits. The example prints $+0.3245$ bits. The magnitude is unchanged, but the reported state entropies put the higher memory requirement in the reverse direction.

## Recommended Next Action

Use this ingest as the formal anchor for the compression-abstraction-and-explanation inquiry to separate process-intrinsic directional asymmetry ($\Xi = C_\mu^+ - C_\mu^-$) and crypticity ($\chi = C_\mu^\pm - E$) from observer-bounded extraction asymmetry, and if that two-factor split is promoted to durable theory, update [Information value is observer-relative](../theory/information-value-is-observer-relative.md) to distinguish irreducible process opacity from observer-relative extraction limits.
