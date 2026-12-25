---
description: "Git-history audit of JoelNiklaus/harness-optimization (HEAD c98a168): an automated inner loop evolved harnesses while human+Cursor commits ran the outer reflective loop revising composition, history digests, validation, and scoring."
type: types/note.md
traits: [title-as-claim, has-external-sources]
tags: [learning-theory, self-improving-systems, improvement-loop, reflection]
---

# Niklaus’s harness loop relied on an outer human reflective loop

Inspecting the git history, proposer skill, and harness catalog of [`JoelNiklaus/harness-optimization`](https://github.com/JoelNiklaus/harness-optimization) (`legal_agent_bench/`, checked at `HEAD` `c98a168014412c2333fca635cdcc0c6c901c0ade`) shows that the reported Legal Agent Benchmark harness-optimization run operated as **two nested loops** with different actors and authorities:

1. **An automated inner loop** in which Claude Opus 4.8 read run history, formed a hypothesis, and wrote one new mechanism into a single-file `agents/*.py` harness against a fixed 24-task dev gate — as the report states, "it reads the run history, forms a hypothesis, and writes one new mechanism into the harness" ([Niklaus](../../sources/niklaus-evolve-the-harness.ingest.md), verbatim). The proposer skill (`legal_agent_bench/.claude/skills/meta-harness-legal-agent-bench/SKILL.md`) explicitly forbade modifying `meta_harness.py`, `benchmark.py`, `harness_api.py`, `run_task.py`, or any existing candidate.
2. **An outer human-and-assistant reflective loop** executed in git commits between 2026-06-12 and 2026-06-17 (many co-authored with Cursor), which revised the inner loop's composition method, history representation, proposer guidance, validation rules, evaluation split, and promotion objective outside automated search. Some revisions answered wastes and failures of the inner loop; others corrected the outer loop's own earlier changes.

This bounded evidence is a reason not to read Niklaus’s +16.7 pp held-out criterion gain (63.4% → 80.1% on LAB) as showing that raw trace inspection plus scalar evaluation obviates reflective methodology revision. The automated loop did not revise its own search, composition, validation, or scoring machinery; the outer human-inclusive loop did.

## Evidence from git history, `SKILL.md`, and `HARNESSES.md`

Six dated changes in `legal_agent_bench/` document the outer reflective loop directly:

| Commit (date) | Outer-loop diagnosis and revision | Affected machinery |
|---|---|---|
| [`0df0dbc`](https://github.com/JoelNiklaus/harness-optimization/commit/0df0dbc) (2026-06-12) | Subclassing the frontier (`e348a01`) could compose prompt/tool hooks, not two loop-level mechanisms inside `run()`; switched the proposer to flat copy-and-adapt. | Composition mechanism (`SKILL.md`, proposer prompt) |
| [`f1b5443`](https://github.com/JoelNiklaus/harness-optimization/commit/f1b5443) (2026-06-12) | Added the `output/` cleanliness and exact-filename guardrail to `SKILL.md` (no stray scratch files in `output/`, write deliverables under exact requested filenames), priming the output-delivery problem space while the proposer itself later diagnosed the top-level-only loading bug from `scoring.py` and dev runs. | Proposer guidance (`SKILL.md`) |
| [`15dc9d0`](https://github.com/JoelNiklaus/harness-optimization/commit/15dc9d0) (2026-06-15) | Added `meta_harness._history_digest` and docstring source-of-truth rules because raw history alone led to re-deriving orphaned mechanisms lost to eval noise or branching off the wrong parent ("the dominant historical waste"). | History representation (`meta_harness.py`, `SKILL.md`) |
| [`2c104bb`](https://github.com/JoelNiklaus/harness-optimization/commit/2c104bb) (2026-06-15) | Reversed part of `15dc9d0` the same day: dropped type-based validation ("fuzzy to classify, invites gaming, smuggled in a transfer claim") in favor of a single noise-robustness rule. | Validation policy (`SKILL.md`) |
| [`94fb7e3`](https://github.com/JoelNiklaus/harness-optimization/commit/94fb7e3) (2026-06-15) | Removed the 200-task `search` split after earlier same-day split revisions (`8c1c552`, `449c030`, `05ff0dd`), leaving `dev` as the sole optimization gate. | Evaluation split architecture |
| [`bd46bac`](https://github.com/JoelNiklaus/harness-optimization/commit/bd46bac) (2026-06-15) & [`826f382`](https://github.com/JoelNiklaus/harness-optimization/commit/826f382) (2026-06-17) | Fixed the `cost_lambda` apples-to-oranges promotion bug triggered by `fd3eee3` (recomputing incumbents under current config) and introduced the blended promotion gate (`pooled + all-pass bonus - light cost`). | Promotion objective (`meta_harness.py`, `SKILL.md`) |

Two additional repository records bound how much of the winning frontier came from unaided inner-loop discovery:

- **Proposer priming in `SKILL.md`:** Beyond `output/` cleanliness and exact filenames (`f1b5443`), the human-authored skill explicitly suggested task-type playbooks and runtime self-review (*revise-after-check*), matching the matter-fidelity check-and-redraft family (`matter_fidelity_review` → `matter_audit_quorum` → `matter_audit_allwork`, where the later variants applied 3-vote majority quorum to the audit verdict for reliability rather than `SKILL.md`’s best-of-N draft generation/refinement).
- **Manual promotions and runs in `HARNESSES.md`:** The catalog notes that `toolcall_json_repair` was **manually promoted** during an early run and folded into the frontier lineage, while `self_review_revise` and `issue_spotting_playbook` were manual runs outside the automated loop. As the report confirms for the objective tweaks, "These development changes did not make the objective part of the automated search." ([Niklaus](../../sources/niklaus-evolve-the-harness.ingest.md), verbatim)

## What this establishes about the design space

The case separates two claims that are easy to conflate in harness-optimization reports:

1. **Automated inner-loop optimization works inside a maintained frame.** Within a fixed model, tool set, judge, and dev split, an LLM proposer inspecting traces and prior code can discover and stack real executable improvements without weight updates.
2. **In this run, people revised the frame around that loop.** Two changes answered limits seen in the automated search: subclassing could not compose loop-level mechanisms (`0df0dbc`), and raw run history had not prevented orphaned mechanisms from being re-derived (`15dc9d0`). Two others corrected the outer loop's own earlier changes. A validation taxonomy was withdrawn the day it was added, as hard to apply and open to gaming (`2c104bb`), and a manual change to the cost weight led to a wrong promotion until incumbent scores were recomputed (`bd46bac`).

These four changes acted on the loop's own representation, composition, validation, or scoring rules. In a [reflective system](../definitions/reflective-system.md), an internal process can use a causally connected representation of the system itself. Measured against the automated loop alone, that work happened outside the system; measured against a boundary that includes the people and their assistant, it happened inside. Whether the work was reflective is a separate question from who performed it ([methodological and computational closure track different changes](../methodological-and-computational-closure-track-different-changes.md)).

## Scope

- **Intervention, not necessity:** The commits show that people revised the frame during this run, which is the sense in which the loop relied on them. No run without those revisions is reported, so the history does not show whether the loop would have failed, or how much of the gain would have been lost, without them.
- **Single repository and run:** This evidence comes from one practitioner repository (`JoelNiklaus/harness-optimization`, `legal_agent_bench/`, `HEAD` `c98a168014412c2333fca635cdcc0c6c901c0ade`) and cannot by itself show that automated inner loops *cannot* be extended to revise their own outer harness or skills.
- **Uninspected proposer transcripts:** The Hugging Face Bucket (`joelniklaus/LAB-results`) containing per-iteration proposer traces was not downloaded or inspected. This note therefore does not measure how often the inner proposer reused or generalized prior `pending_eval.json` rationales across distinct failure classes versus re-diagnosing from raw traces.
- **No comparative superiority claim:** Showing that Niklaus’s outer loop was human-operated does not establish that an explicit theory-retaining wiki (such as Commonplace) would outperform raw history plus working code on later problems; that remains a separate empirical wager.

## Open Questions

- Inspecting the Hugging Face Bucket proposer transcripts: how often did the inner proposer generalize an earlier `pending_eval.json` rationale to a different failure class without human priming in `SKILL.md`?
- Which of the four revisions discussed above (composition via copy-and-adapt, `_history_digest`, withdrawing the validation taxonomy, recomputing incumbent scores) could an agent inside a reflective frame have diagnosed from run traces alone?

---

Relevant Notes:

- [Ingest: Don't Train the Model, Evolve the Harness](../../sources/niklaus-evolve-the-harness.ingest.md) — evidenced-by: primary practitioner report establishing the held-out LAB gain, proposer loop structure, and manual objective-weight changes outside automated search
- [Meta-Harness](../../agent-memory-systems/reviews/meta-harness.md) — see-also: code-grounded review of the parent Meta-Harness architecture showing instruction-guided pull over traces and prior manifests
- [Reflective system](../definitions/reflective-system.md) — defined-in: defines the self-representation and system boundary used to place the outer human+Cursor loop outside the automated loop but inside the wider human-inclusive system
- [Methodological and computational closure track different changes](../methodological-and-computational-closure-track-different-changes.md) — grounds: separates whether the outer loop was reflective from whether its decisions were human or computational
- [Learning inside a fixed decomposition inherits its mistakes](../learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) — exemplifies: the inner proposer was forbidden from editing the outer harness, validation, or objective, so frame-level flaws lay outside what it could correct
- [The tag-readme trace read as a self-improving loop](./tag-readme-trace-as-self-improving-loop.md) — contrasts: a parallel human-inclusive reflective allocation trace inside Commonplace itself
