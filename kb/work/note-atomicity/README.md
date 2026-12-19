# Can we detect when a note serves more than one reader task?

Operator direction, 2026-12-19: test atomicity separately before considering
integration into automated revision. Start with existing briefs. The check
may question the commission but cannot change a note, brief or review status.

## Pilot

Run the [draft criterion](./atomicity.md) once per owner, with its brief
and freshly grouped inbound passages. No full revision, separate role worker
or catalog change. Start with the [manifold reply](../../theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md)
and [tool testing example](../../theory/unit-testing-llm-instructions-requires-mocking-the-tool-boundary.md).
The first tests whether the reviewer distinguishes a public reply from
the technical arguments it points to. The second tests whether the reviewer
mistakes an explicitly commissioned example and its limits for another job.

For one approved target, from the repository root in Bash:

```bash
note=kb/theory/manifold-arguments-bound-llms-as-generators-not-generate-and-verify.md
gate=kb/work/note-atomicity/atomicity.md
input=$(mktemp .atomicity-XXXXXXXX) || exit 1
trap 'rm -f "$input"' EXIT
uv run python -c 'from pathlib import Path; import sys
from commonplace.lib.review_workflows.inbound import collect
print(collect(Path.cwd(), sys.argv[1]))' "$note" > "$input" &&
commonplace-review "$note" --criterion-file "$gate" --input "inbound=$input" --input "brief=${note%.md}.brief.md"
```

Use a fresh input per target. For an unbriefed target omit the brief
argument. Follow the review skill's launch limits and check the run guard.
Record the run path, model, input versions, disposition, evidence and
operator assessment here; keep raw results in workflow state. Count
abstentions separately. A short note or agreement with its brief is not
a success measure.

## First walkthrough, 2026-12-19

Manual judgments by the procedure author, not independent reviews. Both
owners had four referring documents. The draft selector accepted both
notes; no model runs yet.

- **Manifold reply — REFOCUS.** The reply needs to explain why an external
  generator changes the inference without promising reliable verification.
  The relativity example answers the source on its own terms. But the
  discussion of inventing a terminal criterion and what a retrospective
  benchmark tests goes beyond that reply. The standing question already
  covers empirical evaluation. No new note is needed.
- **Tool testing — KEEP TOGETHER.** The worked example shows how an attempted
  write can escape an output check. Coverage of alternative write routes
  limits the conclusion a negative trace permits. Splitting that qualification
  from the example would invite a false assurance. The commission explicitly
  requires one example but does not require this particular implementation.

These are hypotheses to challenge. Supply only the criterion and case inputs
above, not this walkthrough, to independent reviewers.

## Next comparison

Before a wider sweep, compare historical and revised versions of the
reachability lemma and manifold reply with contemporaneous links and briefs.
Withhold the later decisions from reviewers. Check both missed independent
tasks and unnecessary splits. Close when the operator decides whether to
adopt, revise or retire the check. Extract any adopted procedure and
evidence before removing this workshop and its index entry.
