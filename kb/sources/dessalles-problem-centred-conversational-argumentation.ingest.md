---
description: "Dessalles models how a local clash in beliefs or desires generates a conversational argument by tracing causes or proposing a counterfactual repair."
source: https://www.dessalles.fr/papers/Dessalles_07111264.pdf
captured: "2026-12-14"
capture: pdftotext
capture_scope: full-source
genre: scientific-paper
snapshot_sha256: 2519403ed61e799cc3ee4aa3275f28c003eda1cf94f61790ee70e71cddc787b6
ingested: "2026-12-14"
type: types/ingest-report.md
domains: [conversational argumentation, cognitive conflict, causal abduction]
---

# Ingest: A Problem-Centred Model of Argumentation in Everyday Conversation

## Classification

Jean-Louis Dessalles of Télécom ParisTech presents a formal conjecture about human argument generation in the [COMMA 2008 proceedings](https://www.dessalles.fr/papers/Dessalles_07111264.pdf). The paper specifies a procedure, illustrates it with dialogues, and reports a Prolog implementation.

## Summary

Dessalles asks how people generate relevant arguments from what they know rather than select ready-made arguments. The procedure starts when the same proposition receives opposing strengths from beliefs or desires. It reasons backward through supplied causal rules, first looking for a cause already present that can explain or relocate the clash. If that fails, it looks for a possible cause of the counterfactual outcome and may propose an action. A proposed action can have consequences that trigger another clash. The paper walks through two dialogues and reports that the Prolog procedure reproduced moves in several real dialogues when given explicit causal knowledge. These reconstructions do not compare the procedure with rival models.

## Contribution assessment (our opinion)

Generating the content of a conversational move is a harder problem than ranking moves already supplied to a system. Dessalles makes progress by specifying how one local procedure could generate both objections and proposed remedies. This is a concrete alternative to the global conflict computations the paper discusses, not a basis for a broader priority claim. Reconstruction with supplied causal rules shows how the procedure can account for particular moves. Whether it predicts those moves better than a rival depends on how the rules and strengths are set before seeing the dialogue.

## Quotes

> The originality of the present approach is to analyse spontaneous argument generation as a process in which arguments either signal problems or aim at solving previously acknowledged problems.
> --- `kb/sources/.snapshots/dessalles-problem-centred-conversational-argumentation.md` @ `sha256:2519403ed61e799cc3ee4aa3275f28c003eda1cf94f61790ee70e71cddc787b6` — Abstract

## Connections Found

This is a comparison source for what follows detection of a conflict. Dessalles uses a fixed order: trace the conflict through an explicit causal rule before seeking a way to make the opposite outcome hold. [Doyle's model of deliberation](./doyle-model-for-deliberation-action-and-introspection.ingest.md) instead allows policies to weigh reasons to keep or give up competing commitments. A Dessalles repair resolves the immediate clash if it works; it need not revise a standing rule. The contrast is between designs, not between measured outcomes. Discovery found no Commonplace casebook note that uses this procedure.

## Extractable Value

1. **Separate tracing a clash from proposing a repair.** In the projector dialogue (§3), moving the projector off an unstable shelf generates a new problem with where the image lands. The reconstruction gives a worked case for distinguishing the move that locates a cause from the move that changes the situation, and for checking the consequences of that change. It relies on supplied causal links, not on the procedure discovering them. [just-a-reference]

## Limitations (our opinion)

The family-conversation sample estimates how much talk is argumentative; it does not test the mechanism that generates an argument. The reconstructions hold fixed the representation of beliefs and desires as signed strengths, the supplied causal clauses, and the rule that selects the weakest condition in a chosen clause. The paper does not report a comparison on unseen dialogues with independently specified inputs, or vary the representation or the repair procedure. The reported code size also excludes domain knowledge, action state transitions, and display, so it speaks to the size of the procedural core, not the cost of the whole system. The model remains a candidate explanation of the illustrated moves, not evidence that people use it or that a KB agent would choose better revisions with it.

## Recommended Next Action

File this ingest as a source-only reference for comparing ways to respond to a detected conflict.
