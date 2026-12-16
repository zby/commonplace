---
description: "Dessalles and Ghadakpour model how apparent contradictions guide causal conjectures and criticism in dialogue and science, suggesting a diagnostic strategy for KB review."
source: https://www.dessalles.fr/papers/Dessalles_99100103.html
captured: "2026-12-14"
capture: trafilatura with legacy Symbol arrow normalization
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 693028baca5f787161b7015b71473c32610d5db23062a644eb8a531bbf7fe3f9
ingested: "2026-12-14"
type: types/ingest-report.md
domains: [cognitive conflict, dialogue modeling, abductive reasoning, scientific method]
tags: [discovery, learning-theory, evaluation]
learning_claims: true
---

# Ingest: L’activité scientifique en tant que comportement naturel ancré sur le conflit cognitif

## Classification

This theoretical paper from the 1999 Journées de Rochebrune specifies six rules for modeling argumentation and illustrates them with dialogue and a historical case. Authors: Jean-Louis Dessalles and Laleh Ghadakpour, listed with ENST and CREA affiliations. The paper extends Dessalles’s earlier work on spontaneous dialogue.

## Summary

Dessalles and Ghadakpour propose that everyday argument and scientific inquiry share a process for identifying and resolving conflicts between beliefs. When a claim and its negation both seem warranted, the model starts with the less compelling side: reassess its grounds, conjecture what produced it, and look for something that could have changed that causal process. If the proposed explanation is itself doubtful, the conflict can move upstream rather than disappear. The authors read the interferometer null result associated with Michelson and Morley in these terms, from questions about the apparatus to questions about the theory behind the prediction. They treat experiments as questions whose answers might refute a conjecture. The historical example illustrates the proposed mechanism; it does not test whether science and dialogue in fact follow the same rules.

## Contribution assessment (our opinion)

Explaining why a particular objection or hypothesis comes next is a more demanding problem than showing that inquiry begins with disagreement. The paper’s likely contribution is to turn that broad idea into a criticizable proposal: the relative strength of the two sides should guide where investigators look next, and a proposed repair can move the disagreement to an upstream premise. The paper shows how to reconstruct a sequence with those rules, but not that they predict moves that simpler accounts miss. That gap limits the central claim of a shared mechanism, not the value of making the proposed sequence explicit. The comparisons in the paper do not establish priority.

## Quotes

> Nous proposons l’idée selon laquelle on peut décrire la génération des arguments dans les conversations quotidiennes et la formulation d’hypothèses dans l’activité scientifique selon les mêmes processus formels.
> --- `kb/sources/.snapshots/dessalles-cognitive-conflict-in-scientific-activity.md` @ `sha256:693028baca5f787161b7015b71473c32610d5db23062a644eb8a531bbf7fe3f9` — Résumé

> Lorsque le processus (P5) n’aboutit pas, le conflit se déplace vers la cause du terme faible, selon un principe (P6). Dans notre exemple, ayant accepté que le chat n’est pas vert, on aura un conflit portant sur le fait que l’ami a vu réellement vu le chat vert. Il importe de noter que cette possibilité de déplacement de conflit fait que la mise en œuvre des principes évoqués ci-dessus est récursive. Rien ne garantit que le processus global va se terminer. Le conflit peut se déplacer tant qu’il est possible de remonter les liens causaux. De plus, il peut y avoir bouclage si
> --- `kb/sources/.snapshots/dessalles-cognitive-conflict-in-scientific-activity.md` @ `sha256:693028baca5f787161b7015b71473c32610d5db23062a644eb8a531bbf7fe3f9` — Section 3.2, principle (P6) recursive conflict displacement

> l’hypothèse de Fitzgerald et Lorentz restait difficile à accepter, le conflit épistémique ne pouvait être considéré comme résolu. Il s’était simplement déplacé (P6) sur cette question de la contraction des longueurs dans le sens du mouvement. Ce n’est qu’avec la théorie de la relativité que l’on a pu résoudre ce conflit, en acceptant la nécessité du principe d’Eintein selon lequel la vitesse de la lumière ne dépend pas de celle de sa source.
> --- `kb/sources/.snapshots/dessalles-cognitive-conflict-in-scientific-activity.md` @ `sha256:693028baca5f787161b7015b71473c32610d5db23062a644eb8a531bbf7fe3f9` — Section 4, Fitzgerald-Lorentz contraction and conflict displacement

> En 1881, deux scientifiques américains, Albert A. Michelson et Edward W. Morley, conçoivent une expérience qui est ensuite devenue l’une des plus célèbres de l’histoire des sciences. Leur interféromètre était censé mesurer les variations de la vitesse de la lumière en fonction de la vitesse de sa source. Un décalage des franges d’interférence devait se produire lorsque le dispositif était tourné, car la vitesse des rayons lumineux étaient supposée dépendre de leur alignement avec la direction de rotation de la terre. Le conflit épistémique venait du résultat négatif de cette expérience: la théorie conduit à un décalage, l’expérience produit une absence de décalage.
> --- `kb/sources/.snapshots/dessalles-cognitive-conflict-in-scientific-activity.md` @ `sha256:693028baca5f787161b7015b71473c32610d5db23062a644eb8a531bbf7fe3f9` — Section 4, Michelson-Morley null-result epistemic conflict

> La raison du décalage (P4) résidait dans la loi de composition des vitesses, appliquée à la lumière et à la rotation de la terre. En 1892, George F. Fitzgerald fait une suggestion qui pouvait interférer avec l’application de cette loi (P5). Son idée, reprise avec insistance en 1895 par Hendrik A. Lorentz, est que la partie de l’interféromètre alignée avec le sens de rotation de la terre subit une contraction. Il faut apprécier à quel point cette suggestion pouvait sembler invraisemblable à l’époque. La formulation d’une hypothèse pareille n’était possible, selon notre modèle, qu’en raison de la très grande nécessité qu’avaient acquise tous les autres termes du conflit. Toutefois, tant que l’hypothèse de Fitzgerald et Lorentz restait difficile à accepter, le conflit
> --- `kb/sources/.snapshots/dessalles-cognitive-conflict-in-scientific-activity.md` @ `sha256:693028baca5f787161b7015b71473c32610d5db23062a644eb8a531bbf7fe3f9` — Section 4, Fitzgerald-Lorentz contraction as (P5) interference suggestion

## Connections Found

The paper complements [Mechanistic constraints make Popperian KB recommendations actionable](../theory/mechanistic-constraints-make-popperian-kb-recommendations-actionable.md) by proposing what to do *after* a conflict is found. The note proposes searching for contradictions across notes under bounded agent context; the paper models incompatibility between beliefs held by one individual, not a clash between documents or people. Tracing the less well-supported side is a candidate diagnostic step for KB review, not evidence that agents will locate the fault more reliably.

[Popper’s *Conjectures and Refutations*](./popper-conjectures-and-refutations.ingest.md) supplies a criterion beyond resolving the conflict: a successor explanation should expose itself to severe tests beyond the facts it was designed to explain. The paper’s comparison of experiments with questions explains why a probe should be able to unsettle a claim. It does not show that answering the question that prompted a repair also tests the repair’s new consequences.

## Learning Claims (our opinion)

In the model, a claim and its negation can each carry qualitative *necessity*: how compelling the claim is to the reasoner at that moment, not a measured probability or evidence that it is true. Necessity can come from remembered beliefs or propagate along causal links. The model starts with the weaker side, reassesses evidence such as testimony, and uses abduction to propose a cause or a factor that could interrupt the causal link. New reasons can strengthen that side and redirect scrutiny to the other. If the conflict moves upstream, the same rules apply again; they need not converge.

Compared with Commonplace’s [theory builder](../theory/definitions/theory-builder.md), the modeled inquiry supports four distinct judgments:

- **Localized content:** The formal model names propositions and causal links separately. This models some of the grain of an [addressable theory](../theory/definitions/addressable-theory.md), but representing a belief as a predicate does not show that interlocutors keep it as a stated theory others can inspect.
- **Consumption:** Relative necessity determines which side gets examined next in the rules. The historical reconstruction illustrates that dependency without independently showing that it guided the investigators’ decisions.
- **Criticism:** The rules target what a particular report, causal link, or assumption says. The historical example illustrates scrutiny of both the observation and the theory behind the prediction. The ability to pick a target does not establish that it is the source of the error.
- **Iteration:** Reassessed necessity and newly implicated premises shape the next round within an episode by design. The paper invokes cumulative scientific progress but does not specify how criticism is retained and taken up across problems.

The rules allow local changes to necessity judgments and causal explanations. They do not specify how the model would revise its own representation of conflict or its rule for where to look first. Changing a belief within an episode is not evidence that later inquiry becomes more capable. The model gives Commonplace a candidate way to direct criticism at separately stated commitments; it does not show that this way outperforms other ways of assigning blame.

## Extractable Value

1. **Test weaker-side search as a starting point for diagnosis.** Once review finds a mismatch, trace the support on the less well-grounded side and ask whether the observation, a background assumption, or the causal inference could fail. This adds a search order to the contradiction-first proposal, not a rule for deciding which claim to discard. [experiment]
2. **Distinguish a resolved conflict from a relocated one.** A proposed explanation may reconcile the original claims only by introducing a disputed premise. Recording that premise as the next question preserves the work still owed rather than treating restored consistency as corroboration. [quick-win]

## Limitations (our opinion)

The paper illustrates the rules with selected dialogue examples and one retrospective scientific reconstruction. It refers to earlier software that reconstructed conversations, but reports no prospective comparison of predicted moves with held-out episodes. In particular, if the weaker side and its plausible causes are inferred after the next move is known, the same episode could fit a simpler account in which investigators check the apparatus first because it is easier to vary. The paper does not distinguish those accounts. Nor does it establish that disputes outside the modeled claim–negation form admit the same treatment or that the proposed search helps agents doing KB review.

## Recommended Next Action

Pilot the weaker-side rule from this paper against an unordered check of both sides on past contradiction cases from KB review, using correct identification of the disputed premise as the comparison outcome for [Mechanistic constraints make Popperian KB recommendations actionable](../theory/mechanistic-constraints-make-popperian-kb-recommendations-actionable.md).
