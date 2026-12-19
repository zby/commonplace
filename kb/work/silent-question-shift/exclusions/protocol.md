# Does naming exclusions help after a general selection instruction?

Frozen before follow-up generation on 2026-12-16. The original results were known. This follow-up tests the advice in the [draft](../decision-rule-evidence.md) for writers who already know the boundary.

## Comparison

Use the [36 scheduled requests](./plan.jsonl) in file order. Each copies the single-property selection request at `selection_line` in the [original schedule](../study/plan.jsonl). After “Use the checks that are relevant to the assessment.” add one sentence such as “Exclude Q1 and Q4 from the decision.” List all checks for the other property in note order using the identifiers the generator sees. Never change the notes, target, task or output constraints. Combined requests have nothing to exclude.

Compare all twelve sets across the three original profiles with their [saved selection responses](../study/responses.jsonl), including successes. This supplies correct task-specific information. It cannot isolate negative wording from giving the answer about scope. Separate generation dates, sampling and possible model drift limit causal interpretation. Report model changes. No claims about deployment or automatic discovery of exclusions.

## Execution and scoring

Use the [original protocol](../study/protocol.md), [launcher](../../../../scripts/run_scope_cue_study.py) and [scorer](../../../../scripts/score_scope_cue_study.py) at `a69662c3b` with the follow-up plan. Use six concurrent calls at most. Retain the six-generation retry reserve, 210-second timeout and two independent readers per delivery. Maximum 114 calls. Readers get the original card format with no condition or answer key. Rules may reveal exclusions. Resolve discrepancies from the card and readings before computing outcomes. The adjudicator knows the follow-up condition. Preserve both readings and check each reader separately.

Primary outcome is complete correctness on the [frozen cases](../study/cases.jsonl). Report matched gains, losses and ties by task and profile. Also report whether varying irrelevant facts leaves decisions unchanged, whether every required check matters, unscorable rules and which extra or missing checks readers identify. Separate indeterminate scores from observed changes. Report missing deliveries and compare complete pairs with missing generations counted as failures. Keep all tasks, report descriptive counts and avoid treating applications of a rule as independent trials.

## Input hashes

- Follow-up plan SHA-256 `f0eda846592fa605ab7a2c161435ef8b3f1cb861652fcc8ac0b1f3739d1f1a46`
- Original responses SHA-256 `dbe170704cec38f3412bf797b7540af039995c6d38fb7669dc6e6e3a95ec57c1`
