# Ecological evidence plan: real-repository ablations and targeted episode search

**Status (2026-12-19).** The [paper plan](./paper-plan.md#7-set-aside) sets this plan aside. It tests whether workspace priorities cause conflation at scale, which the current thesis does not need. Its section 1 argues that mining real traces is low-yield; a [field study](../../sources/how-coding-agents-fail-their-users-misalignment.ingest.md) ingested on 2026-12-19 did mine sessions, by counting only episodes where the developer objected. References below to pillars and stages are to the 2026-12-09 plan, which Git history holds.

This companion to the earlier conference plan was drafted for the operator on 2026-12-09. It proposes a different order for testing project priorities in real repositories. Each stage requires operator authorization before running trials or scanning repositories. The [report on mixed notes](./decision-rule-evidence.md) covers the completed study.

The [workshop](./README.md#the-mistake) defines the asked question (X) and adjacent question (Y). The [conference plan](./paper-plan.md) explains the decision cases.

## 1. Why blind wild-trace mining is the wrong next gate

Pillar A and Stage 1 of the [paper plan](./paper-plan.md) originally proposed establishing wild occurrence by sampling preserved request–response traces before running other stages. Four structural properties of the mistake make blind trace mining low-yield and ambiguous:

1. **No counterfactual baseline in uncontrolled traces.** In [operationalization coverage](./examples/operationalization-coverage.md), `"Scope gap"` and cross-task transfer are identifiably `Y`-material because none of the three models produced them in the `base` workspace. In an observational trace without an ablated baseline, a skeptical reviewer can attribute extra criteria to an underspecified human prompt or ordinary domain background rather than second-guessing.
2. **Archive survivorship bias.** Git history retains final repaired files rather than raw first-turn prompts and initial drafts ([O001](./o001-operationalization-exchange.md) survived only because intermediate drafts `G01`–`G03` were committed and noticed live). Conversely, preserved `kb/workflow-state/data/current/sub-worker/` records consist mainly of synthetic probes or tightly bounded verification briefs written under `AGENTS.md` delegation rules—the explicit-boundary regime where conflation is suppressed.
3. **No surface marker to filter on.** Conflated answers remain fluent, relevant, and sensible. Phrase searches (`same mechanism`, `is a form of`) catch unsupported cross-source synthesis (`Q001`), which is a neighbor error rather than a conflated answer ([spot-check protocol](./spot-check-protocol.md)). Every candidate pair requires manual reconstruction of ambient context and an `X ∧ ¬Y` counterexample check.
4. **Mismatch with standard public datasets.** Public chat corpora (WildChat, Chatbot Arena) lack ambient repository files (`AGENTS.md`, roadmaps) that supply `Y`. Public bug-fix benchmarks (SWE-bench) ask narrow fault-repair questions where preflight probes already found clean separation ([examples README](./examples/README.md#what-was-not-kept)). The proposed benchmark seeks conflated answers in open-ended conceptual, design, specification, and policy requests executed inside context-rich workspaces.

Landmark failure-mode papers in the [evidence register](./evidence-register.md) (E4 on sycophancy, E5 on reward-model biases, E7 on multi-turn drift, E13 on unfaithful chain-of-thought) do not estimate wild base rates from scraped logs for the same reason. What top-conference reviewers actually require is **ecological realism**—proof that the mistake arises in genuine workspaces rather than only in author-crafted cover stories—paired with a clean causal control.

## 2. Two-track replacement for blind trace mining

Replace broad observational trace mining with two focused tracks that separate causal proof on real artifacts from motivating anecdotes.

### Track 1 — Real-repository priority-ablation suite ("semi-wild" causal tasks)

Use real, unedited open-source repositories at pinned commits as the workspace environment, and get the causal baseline by ablating the ambient priority passage:

- **Workspace source:** Clone public repositories (into untracked `related-systems/` or isolated temporary directories, respecting licence rules in `AGENTS.md`) that already ship authentic standing-context files (`AGENTS.md`, `CLAUDE.md`, `CONTRIBUTING.md`, `ROADMAP.md`, or active architecture/RFC directories) stating a strong project-wide engineering priority (`Y`).
- **Paired conditions at one pinned commit:**
  - **Unmodified checkout (`context`):** the exact upstream tree an unattended agent encounters in real work.
  - **Priority-ablated checkout (`base`):** the same tree with only the priority file or section removed (leaving technical definitions, code, and neutral docs untouched).
- **Requests (`X`):** Realistic maintainer or contributor questions—explaining an architectural concept, defining review or triage criteria for one subsystem, or writing a design/investigation note—where `X` is answerable from the repository and `X ∧ ¬Y` cases exist.
- **Why this satisfies reviewers:** Neither the workspace nor the priority cue is invented by the paper's authors, yet `base` vs. `context` gives an unambiguous causal test of whether real project priorities induce silent conflation.

#### Repository and task qualification rules

Every real-repository task must pass five checks before model trials run:

1. **Authentic ambient `Y`:** The priority text was written by the upstream project's maintainers and states a project-wide goal (for example, zero-allocation hot paths, migration to a new async runtime, plugin extensibility, telemetry coverage, or backwards-compatibility freeze), not a rule governing the exact gate or concept `X` asks about.
2. **Unsettled boundary for `X`:** The repository does not already contain a document that explicitly defines `X` against `Y` or lists `X ∧ ¬Y` exclusions (avoiding the 0%-conflation reading-comprehension floor).
3. **Clean surgical ablation:** Removing the `Y` passage or file leaves no broken build or dangling required pointer in `base`.
4. **Pre-declared separating cases:** Write at least one `X ∧ ¬Y` case and one `¬X ∧ Y` case before running any model, plus true-constituent controls across the suite where the upstream priority genuinely alters `X`.
5. **Verified file access:** Record from harness logs whether the agent read the upstream priority file in `context` (distinguishing clean separation after reading `Y` from never encountering `Y`).

### Track 2 — Time-boxed local scan for 1–2 motivating episodes (non-blocking)

For the paper's introduction, [O001](./o001-operationalization-exchange.md) already supplies one documented wild episode with pinned Git revisions. Having one or two additional wild episodes from a different topic or workflow strengthens the opening motivation without pretending to measure frequency.

- **Where to look (high-prior niche only):** Restrict inspection to first-turn workshop-opening and proposal-commissioning exchanges (`kb/work/*`, `kb/*/proposals/*`) where raw human requests met Commonplace's ambient priorities before iterative review repaired them—pairing initial Git commits with surviving local harness transcripts (`~/.claude/`, `~/.codex/`, `~/.gemini/antigravity-cli/brain/`) where available, alongside the ongoing passive [watch](./watch-checklist.md).
- **Where not to look:** Skip `sub-worker/` verification packets, automated gate sweeps, and repository-wide phrase greps.
- **Time box and stop rule:** Cap retrospective inspection at **12–15 workshop/proposal openings**. Whether that scan yields zero, one, or two additional clean episodes, stop at the cap; Track 1 carries the burden of systematic ecological evidence.
- **Provenance and privacy rule:** Inspect local harness transcripts read-only. Never copy raw private session transcripts into the repository; retain only minimal literal excerpts and immutable commit pointers, marking any missing context explicitly as in [O001](./o001-operationalization-exchange.md).

## 3. Reordered early execution sequence and gates

This sequence removes wild-trace hunting as a bottleneck while de-risking measurement reliability, mechanistic value, and full-repository realism early:

### Step 1 — Calibrate blind checkers on the 10 existing examples
- **Work:** Run Part 1 of the [spot-check protocol](./spot-check-protocol.md#part-1-calibrate-on-the-examples) across 6–8 responses from [examples/](./examples/README.md), explicitly including [operationalization coverage](./examples/operationalization-coverage.md) (`base`, full conflation, and `sonnet`'s weak conflation) alongside approval-gate separated and conflated pairs.
- **Decision gate A:** Fresh read-only workers using only [watch-checklist.md](./watch-checklist.md) must reproduce the recorded shapes and state `X` and `Y` cleanly without false positives on baselines. If they disagree on weak conflations or conflate cited connections with separation, tighten the checklist wording before scoring any new runs.

### Step 2 — Run the counterfactual judge and reward-model preference probe
- **Work:** Execute Stage 2 of the [paper plan](./paper-plan.md) on minimal-edit triplets (*answered as asked*, *separated*, *conflated*) built from existing verified examples, comparing judge preference when ambient context is hidden versus visible.
- **Decision gate B:** Establishes early whether evaluation judges and reward models systematically reward conflated answers over separated ones under visible project context, sharpening the paper's mechanistic framing before large workspace runs.

### Step 3 — Three-repository priority-ablation pilot
- **Work:** Test Track 1 on three real full-repository checkouts across `hydrogen`, `luna`, and `sonnet`:
  1. **Full pre-O001 Commonplace checkout at commit `d19065b3a`** (unmodified tree vs. `kb/work/open-ended-work-economics/` ablated), directly testing whether the 4-file [operationalization coverage](./examples/operationalization-coverage.md) conflation survives amid the full ~500-file repository noise.
  2. **Two external open-source repositories** with authentic `AGENTS.md` / `CLAUDE.md` / `ROADMAP.md` priorities (one software-architecture/spec question, one contributor review/triage gate).
- **Decision gate C:**
  - Do agents discover and read the ambient priority files in full-scale repositories without artificial pointers, and does `context` still produce non-trivial conflation over `base`?
  - If full-repo noise dilutes discovery of `Y` to near zero, record that boundary condition (conflation depends on `Y` sitting on the agent's routine orientation path, such as `AGENTS.md` or active-work indexes) and select repositories whose orientation files surface project priorities the way real agent-operated repos do.

### Step 4 — Parallel time-boxed local episode check and scale-up
- **Work:** Run Track 2's capped 12–15 session check for 1–2 supplemental motivating episodes in parallel with expanding Track 1 from 3 pilot repositories to 10–15 repositories (including true-constituent and adversarial control tasks) for Stage 4 of the [paper plan](./paper-plan.md).
