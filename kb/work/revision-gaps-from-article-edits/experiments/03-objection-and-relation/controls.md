# Pre-registered controls for experiment 03

Written before running either gate. Excludes `kb/articles/research-program.md`.

## Expected PASS (3)

1. `kb/articles/what-an-automated-reviewer-should-measure.md` — **PASS (both gates)**: explicitly states how its two main claims relate ("Neither relation follows automatically from the other"; "The results can disagree") and answers or acknowledges the first sceptical objections (observer-relativity, circularity of article-informed tests, representation-length cost, answer-table shortcuts).
2. `kb/notes/are-searchable-raw-logs-enough-for-agent-memory.md` — **PASS (both gates)**: ties its sections to one clear thesis and explicitly engages the sharpest counter-objections in place (pre-structuring guesses future queries, log expiration loses details, wiki failed to help Opus 5.5 on Hatchery's SQL suite, misfiled categories suppress fallback search).
3. `kb/theory/ad-hoc-explanation-can-be-rational-when-error-is-cheap-and-local.md` — **PASS (both gates)**: single main thesis with bridged sections, answers the first sceptical objection ("isn't ad hoc explanation just bad Popperian epistemics?") in section 1, addresses the LLM-generation inversion, and acknowledges boundary questions concisely in `## Open Questions`.

## Expected WARN (2)

1. `kb/theory/ad-hoc-prompts-extend-the-system-without-schema-changes.md` — **WARN (`semantic/unanswered-first-objection`)**: claims a deployment process can gain a safety check via a natural-language prompt instead of a pre-deploy hook without answering or acknowledging the first sceptical objection (a prompt can be ignored or misapplied, whereas a hook enforces deterministically).
2. `kb/articles/the-forgetful-scientists.md` — **WARN (`structural/unstated-claim-relation`)**: introduces a second hypothesis in "When a stronger graduating class arrives" (whether a temporary visit from a stronger model permanently expands what weaker models can discover), then returns to fixed models without saying whether the main conjecture depends on, is independent of, or uses stronger visitors as a fallback.
