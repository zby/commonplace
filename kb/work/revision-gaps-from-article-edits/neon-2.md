# neon-2: objection and relation criteria (experiment 03)

Built `experiments/03-objection-and-relation/` without running workers:

- **`README.md`**: explains the one-vs-two decision and the strongest reason the gate would be noise in practice.
- **`unanswered-first-objection.md`** (`semantic/unanswered-first-objection`, `reading-scope: linked-files`): checks whether each claim-bearing section answers or acknowledges the first sceptical counter-question raised by its own terms. Includes a length rule requiring a one-to-two-sentence fix and preferring "acknowledge as open / out of scope" over drafting a new argument. Example uses diff-triggered CI tests (unrelated to `research-program.md` or its sources).
- **`unstated-claim-relation.md`** (`structural/unstated-claim-relation`, `reading-scope: linked-files`): checks multi-claim documents for an explicit relation between main claims (passes trivially on single-claim notes), with a one-sentence bridge or split-out rule. Notes explicit overlap with `experiments/01-draft-gates/unsupplied-step.md` item 4 so the workshop keeps at most one. Example uses a museum memo (unrelated to `research-program.md` or its sources).
- **`controls.md`**: pre-registered 3 PASS (`what-an-automated-reviewer-should-measure.md`, `are-searchable-raw-logs-enough-for-agent-memory.md`, `ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md`) and 2 WARN (`ad-hoc-prompts-extend-the-system-without-schema-changes.md` for unanswered objection; `the-forgetful-scientists.md` for unstated claim relation).

## Key decisions

- **Two gates, not one.** Local dialectical objection-hunting and document-level claim-relation have different scopes, different applicability to single-claim `kb/theory/` notes, and opposite noise profiles. Splitting them also lets the workshop test `unstated-claim-relation` against `unsupplied-step` item 4 cleanly.
- **Strongest noise risk.** `semantic/unanswered-first-objection` has no natural stopping rule for an LLM reviewer trained to be a "helpful critic": it can always invent a plausible counter-question on a focused note and trigger defensive `Caveats` bloat. If it fires WARN on 2+ of the 3 PASS controls, it is too noisy for the standing catalog and belongs only in ad hoc article critique.
