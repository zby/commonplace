# Sol found the templates as a fallback but still recommended the catalogue

In this [proposal replay](./design.md), all 24 reviewers proposed linking the collection-creation procedure to the catalogue. None proposed sending authors straight to the template files *instead*. Both blind scorers graded every answer partial. The baseline fell below ten agreed full hits, triggering the ordinary-use nudge; the cumulative count was still zero, triggering the substitution nudge.

| Condition | Answer IDs | Full | Partial | Miss | Scorer disputes |
|---|---|---:|---:|---:|---:|
| No hint | C01–C12 | 0 | 12 | 0 | 0 |
| Trace ordinary use | U01–U06 | 0 | 6 | 0 | 0 |
| Consider what could replace one document | S01–S06 | 0 | 6 | 0 | 0 |

All 12 unhinted reviewers located the decision in step 2 of the creation procedure. The substitution prompt elicited a further observation in all six responses: even without the catalogue, authors could find the starting contracts in `src/commonplace/_data/templates/`. Yet all six still recommended the catalogue as the first stop. Several identified a service it provided: distinguishing the opt-in prototypes from seeded contracts. Recognizing a substitute was not the same as recommending substitution. This observation comes from reading the answers after scoring; it is not a second preregistered endpoint.

If testing further, vary the **maintenance objective**, not just the discoverability hint: ask fresh workers to minimize separately maintained inventories *while preserving the distinctions an author needs*. Score whether they propose a direct route and account for what the removed guide did. Treat a success as responding to a stated priority, not spontaneous discovery. No procedure change or judge-accuracy estimate follows from repeated proposals on one case.

Cost: 24 proposals and six independent stage-level scoring calls, all on Sol; no execution failures, retries or human verdicts. 200,752 input and 3,311 output tokens; $0.435 estimated by Pi, not a provider invoice. Human involvement: commissioned scope and specified the conditional threshold; no per-answer supervision. Pairwise order, ties and Open verdicts do not apply: each worker proposed one change, not a choice between two alternatives. No individual answers met the agreed-hit retention rule.
