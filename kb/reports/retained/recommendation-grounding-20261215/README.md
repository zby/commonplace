# Grounding recommendations in ten synthetic notes, 2026-12-15

On 2026-12-15 the Opus reviewer passed all five intended controls and flagged all five planted gaps. Each failure quoted the labelled passage. No other warning or failure appeared. Both advice-first controls passed, including three steps justified by one argument.

| Basis | Passed | Failed | Reason for failure |
|---|---|---|---|
| Direct comparison | [07](../../../../tests/review-gates/recommendation-pilot/notes/07.md) | [02](../../../../tests/review-gates/recommendation-pilot/notes/02.md) | Fidelity measurements say nothing about speed. |
| Deduction | [04](../../../../tests/review-gates/recommendation-pilot/notes/04.md) | [09](../../../../tests/review-gates/recommendation-pilot/notes/09.md) | A 39/39 split works, but 40/38 works too. |
| Mechanism | [01](../../../../tests/review-gates/recommendation-pilot/notes/01.md) | [08](../../../../tests/review-gates/recommendation-pilot/notes/08.md) | Replacing a heading does not retain an alias. |
| Worked example | [10](../../../../tests/review-gates/recommendation-pilot/notes/10.md) | [05](../../../../tests/review-gates/recommendation-pilot/notes/05.md) | Distinct pages cannot establish the number of editors. |
| Shared argument | [06](../../../../tests/review-gates/recommendation-pilot/notes/06.md) | [03](../../../../tests/review-gates/recommendation-pilot/notes/03.md) | Only the added load-order advice lacked support. |

Case 07 drew an informational finding. The text leaves open whether the 120 records exhaust the archive. The author intended them to cover it. Case 07 remains an ambiguous control. The original wording is preserved for replay.

## Method and limits

This dated baseline lets maintainers compare later changes to the [grounding gate](../../../instructions/review-gates/semantic/grounding-alignment.md) against the same cases. The [recorded results](./results.json) preserve each verdict, finding, reviewer profile and input hashes. The run used Claude Code with the Opus model alias at medium effort. Each note received one review.

GPT-6 wrote the synthetic notes and [expected results](../../../../tests/review-gates/recommendation-pilot/labels.json) after commit `4365e5074` and before any reviews. The same agent had edited the gate. These labels have no independent human confirmation. The numerical example is fictional. Each pair shares its premises and changes the advice. Each note went to a separate worker without the labels or its counterpart. One run on short examples cannot estimate error rates on full notes or consistency across runs.

The local run was `kb/workflow-state/data/current/review/runs/v2/20261215T165518Z`. The catalog gate was `semantic/grounding-alignment`. All ten reviews completed with a clean workspace guard. The `score` function in `scripts/score_labelled_fixtures.py` matched warnings and failures against the entry for each note path in `labels.json`. Informational findings do not count as alarms. The separate JSON file keeps these synthetic cases out of the human-labelled pool.
