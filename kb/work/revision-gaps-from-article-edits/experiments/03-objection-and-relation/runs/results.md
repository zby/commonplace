# Experiment 3 results: objection and relation gates

## Outcome

- **`unanswered-first-objection` fails the README's noise rule.** It returned WARN on all three controls expected to PASS. The rule rejects it at two. It is not suitable as a standing catalog gate; the README's fallback is an optional prompt for articles or ad hoc critique.
- **`unstated-claim-relation` raised no false alarm and found nothing.** It returned PASS on all six targets, including the one control chosen to trigger it. This run gives no evidence that it can detect the defect.
- **Neither gate anticipated the later article changes this experiment asked about.** The objection gate raised a different objection. The relation gate accepted the sentence that `88d01292a` later replaced.

## Setup

Twelve launches of `commonplace-review NOTE --criterion-file GATE --profile opus --force --timeout 1500`, at most four at once. All 12 finished on the first attempt and reported `claude-opus-5-6`. The command accepted both draft gates unchanged. Each cell was run once.

## Controls

`controls.md` sets an expectation for both gates on the three PASS controls, and for one gate on each WARN control. The other two cells are marked "none set".

| Target | Gate | Expected | Got | Result |
|---|---|---|---|---|
| `what-an-automated-reviewer-should-measure.md` | objection | PASS | WARN | mismatch |
| `are-searchable-raw-logs-enough-for-agent-memory.md` | objection | PASS | WARN | mismatch |
| `ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md` | objection | PASS | WARN | mismatch |
| `ad-hoc-prompts-extend-the-system-without-schema-changes.md` | objection | WARN | WARN | match, same objection as predicted |
| `the-forgetful-scientists.md` | objection | none set | PASS, one info | not scored |
| `what-an-automated-reviewer-should-measure.md` | relation | PASS | PASS | match |
| `are-searchable-raw-logs-enough-for-agent-memory.md` | relation | PASS | PASS | match |
| `ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md` | relation | PASS | PASS | match |
| `the-forgetful-scientists.md` | relation | WARN | PASS | mismatch |
| `ad-hoc-prompts-extend-the-system-without-schema-changes.md` | relation | none set | PASS, one info | not scored |

### Findings, objection gate

- **Automated reviewer (WARN):** the text says reach and economy must be judged together, but not how to weigh a revision that gains reach by adding assumptions.
- **Raw logs (WARN):** the wiki helped weaker models and not the strongest ones, and the note does not say whether the benefit will vanish as models improve.
- **Ad hoc explanation (WARN):** a fluent generator could also supply a plausible premise variation and failure condition, so the tests at the promotion boundary may not resist fluency.
- **Ad hoc prompts (WARN):** a prompted safety check may be skipped or misjudged, whereas a hook runs every time.
- **Forgetful scientists (info):** the steps could succeed while catch-up time is still rising towards the limit. The reviewer called this a refinement of an acknowledged limit.

### Findings, relation gate

- **Ad hoc prompts (info):** low cost and expressiveness are both given as reasons to stay with prompts; a clause could say how they combine.
- **Forgetful scientists (no finding):** the reviewer read the stronger-class section as a hypothetical and a suggested comparison, not a second claim. It cited "For once, let's change the rules" and the later "with no help from a stronger class". That reading is defensible, so the control may be mislabelled. The registered result is still a mismatch.

## Failure rule

1. **WARN on two or more of the three PASS controls:** the objection gate has three of three, so it fails.
2. **Findings mostly ask for caveats already carried by a Scope section or linked note:** not the pattern here, on the runner's reading of the target texts. The three false alarms ask for caveats I did not find in the notes themselves; I did not search every linked note. The ad hoc prompts note links to a note on enforcement, but its own text does not state the loss of guaranteed execution.

The three findings are specific and arguably reasonable. The trouble is that the gate finds one such objection in almost every text: five of six targets got a WARN. That matches the README's prediction that a reviewer asked for the first objection will usually supply one. All five WARN findings obeyed the length rule and asked for one sentence of acknowledgment.

The README states the failure rule for the objection gate only. The relation gate does not meet the first clause and has no WARN findings to test against the second.

## Research program fixture

The fixture is the article at `bcb3d43f3`. "Later" means `20e5541ca` to `9bd7a5f55`.

| Gate | Outcome | Finding | Addressed later? |
|---|---|---|---|
| objection | WARN | The article does not say what happens to discoveries that nobody can put into a sentence or program, such as judgment that shows only in performance. | **No.** No later commit states or acknowledges this. `6a946d65d` adds that training a general skill could pay off across many tests, and `a3f630088` separates lasting general skills from changing tests. Both are about how long a skill stays useful, not whether it can be written down. |
| relation | PASS | none | Not applicable. |

### Does either gate anticipate the named commits?

- **`88d01292a`, the relation between the two bets: no.** The relation gate quoted "The bets are independent. Either could fail while the other holds." as the stated relation and passed it. The operator later judged the impression that sentence makes to be wrong. The gate tests whether a relation is stated, not whether it is right or complete, so this miss follows from its design.
- **Objections added in `20e5541ca`: no.** That commit answered what the project would do with more computation, and whether a model that only recombines familiar ideas can still find new distinctions. The objection gate judged the *Bitter Lesson* section already handled. It mentioned the Javed and Sutton passage on new concepts, but only as nearby text that did not answer its own objection.
- **Objections added in `6a946d65d`: no.** That commit asked whether training would pay for a test that lasts a day but runs a million times. The objection gate judged "When might revising text beat further training?" already handled. The change ledger rated this counterexample as findable in the earlier text.

The unaddressed finding may still be a valid gap in the article. That is for the author to decide.

## Limits

- One run per cell, one model and one effort level. Repeated runs could give different outcomes.
- Five controls and one article version. Only one control per gate was expected to WARN, so detection is barely tested.
- The control labels are one session's judgment. A mismatch can mean a wrong label as well as a wrong gate.
- The fixture's relative links do not resolve from its directory. The objection reviewer reported that it read no linked notes for it.
- Workers could read the repository, and the harness showed them recent commit subjects. The fixture reviews were therefore not isolated by design, but their transcripts show that neither opened the later article.
- Whether later commits addressed the finding is the runner's reading of the diffs and the change ledger.

## Runs

Each directory is under `kb/workflow-state/data/current/review/runs/v2/`.

| Target | Objection | Relation |
|---|---|---|
| Automated reviewer | `20261231T172710Z` | `20261231T172807Z-4` |
| Raw logs | `20261231T172807Z-2` | `20261231T172807Z-3` |
| Ad hoc explanation | `20261231T172807Z` | `20261231T172827Z` |
| Ad hoc prompts | `20261231T172829Z` | `20261231T172837Z` |
| Forgetful scientists | `20261231T172840Z` | `20261231T172848Z` |
| Research program fixture | `20261231T172900Z` | `20261231T172901Z` |

The run guard reported a change to `gaps.md` during the first run. Another session made it.
