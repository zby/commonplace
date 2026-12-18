# Naming consultation with two models (2026-12-15)

At the operator's request an agent (Claude Fable 5.2) sent one brief to two other models through `commonplace-sub-worker`: `gemini-4-neon-high` ("Neon") and `gpt-6.3-astra` ("Astra"). The brief asked for names for the whole system, names for two properties the first draft called unnamed, an account of how the parts work together, whether the system needs a registered term, and errors in the draft. This file summarizes the answers. The full answers are retained under `kb/workflow-state/data/current/sub-worker/`.

**Status, 2026-12-16.** The phrase both models ranked highest is withdrawn: selection-based learning now names a view, so nothing is a "selection-based learner". One of Neon's other candidates, "reflective self-improvement by selection", is the phrase the main article uses, and the draft description, deleted on 2026-12-18, proposed it before the operator withdrew it. The rest of the answers do not depend on the withdrawn phrase.

## Where both agree

- The whole system needs no registered term. Describe it from its parts. Neon's reason: the properties vary independently across other systems, so a bundle must be unpacked again for every comparison.
- For comparison, "reflective selection-based learner" is the best description. Both rank it first or second. *Withdrawn; see the status note above.*
- What is retained needs no new name. Astra: "theories and procedures with stated reasons". Neon: existing terms already cover it.
- The kind of evaluation deserves a name.
- A plain phrase for readers is a separate job from a registered term.

## Where they differ

| Question | Astra | Neon |
|---|---|---|
| Name for the evaluation | "criticism of stated claims", or "content criticism" | "content-directed criticism", already the schema's label |
| Phrase for readers | "a knowledge base that revises its own rules"; third choice "reflective LLM wiki" | "reflective knowledge base"; also "selection-based knowledge base" |
| Other candidates | none | "criticism-based learner", "reflective self-improvement by selection" |

## Claims the agent checked in the repository

- "Content-directed criticism" is the label of condition 3 in `kb/agentic-system-analyses/instructions/agentic-analysis-records.md`. The phrase appears in 639 files, 189 of them outside the retained analyses.
- "Reflective self-improvement by selection" appears in 7 files, including the root README.
- "Reflective knowledge base" appears in 1 file.

## Errors both or either found in the first draft

- "None implies another" is false: criticizing a stated claim needs a stated claim (Astra).
- The contrast between criticism and outcome is too crude. A failed test can disqualify a patch, or it can be used to challenge a stated claim. Judge by what the evaluator did, not by file type (both).
- The "reflective" row bundles a self-representation, revision of criteria, and criticism of content (Neon).
- "A reflective theory builder that learns" risks reading "learns" as "improves" (Neon).
- Missing: double-loop revision, the grain of addressability, evaluation without a single score, fixed weights (Neon). What survives criticism, and automation as a hypothesis (Astra).

## Objections to the operator's position

- "Everything flows from the needs of an LLM-wiki user" overstates it (Neon). Those needs explain capture, linking, quote checking and maintenance. They do not lead to selection without human judgment.
- "Use theory builder in the ordinary way" assumes one ordinary sense (Neon). Mathematics means inventing definitions, Naur means the programmer's understanding, and AI science means automated model discovery. Neon suggests a collision ledger entry, and says Commonplace can stop using the term for itself while leaving the analysis schema alone.

## Limits

One brief, one answer from each model, no follow-up questions. The agent checked only the three repository claims listed above.
