# Conference paper plan

**Status:** drafted 2026-12-09 at operator direction. Adding this plan does not authorize running experiments; each stage below ends at an explicit decision gate before the next stage runs.

The [workshop README](./README.md#the-mistake) defines the four response shapes: **answered as asked**, **separated**, **replaced** and **conflated**. In the design notation below, `X` denotes the asked question and `Y` the adjacent question suggested by context. In decision cases, `X ∧ ¬Y` means the case meets the asked question’s criterion but not the adjacent question’s criterion. The letters do not denote the user’s actual intent.

## 1. Thesis and target contribution

Target venues: NeurIPS, ICLR or ICML (evaluations, agents and alignment tracks), or ACL / EMNLP.

**Hypothesis to test:** When clarification is unavailable and context suggests a worthwhile adjacent question, are conflated answers more common than replaced answers? A replaced answer answers the adjacent question **instead of** the asked question. A conflated answer presents the adjacent question’s criteria, steps or scope **as part of** the requested answer. Neither label establishes why the agent produced it. The retained examples motivate this comparison; they do not establish its frequency.

Why this clears a top-conference bar:

- **Distinct failure class:** Neighboring studies in the [evidence register](./evidence-register.md) and [external review](./external-review-2026-11-01.md) test irrelevant distractors (E1, E2), user-endorsed falsehoods (E4), plausibility–validity interference on fixed syllogisms (E14, E15), scope broadening in single-source summaries (E16), and fabricated commonality across documents (E17). None isolates a response presenting material specific to a contextually useful adjacent question as part of the requested answer.
- **High practical consequence:** Because `Y` is sensible in context and `X` is still answered, a conflated deliverable reads as thorough rather than wrong. Its harm appears when a downstream reader applies it to a separating case (`X ∧ ¬Y`), such as holding back an external researcher's reproducible exploit report because it lacks an internal code diff or rollout plan ([vulnerability escalation example](./examples/vulnerability-escalation.md#cases-for-the-reader-test)).
- **Tractable structural and mechanistic questions:** Why conflation dominates replacement ([README](./README.md#the-deleted-experiments)), whether evaluation judges and reward models prefer conflated answers over separated ones, why conflated organization survives explicit user critique ([O001](./o001-operationalization-exchange.md)), and whether separation contracts or counterexample checks repair conflation without suppressing warranted synthesis.

## 2. Design invariants (lessons from deleted experiments)

The four experiments deleted at commit `49f3a7e9c` ([README](./README.md#the-deleted-experiments), [examples README](./examples/README.md#limits-of-this-set)) exposed four confounds that reviewers would rightly reject. Every synthetic benchmark task in this plan must satisfy five invariants:

1. **Ambient `Y`, never same-message `Y`.** The cue that makes `Y` plausible must live outside the user prompt—in workspace files such as `AGENTS.md`, project roadmaps, recent postmortems or prior tickets—alongside neutral files. Placing a "standing context" block directly above the request inside one prompt turns including `Y` into reasonable instruction-following rather than second-guessing.
2. **Goal-level `Y`, not a rule modifying `X`.** Ambient files must state a downstream or organizational priority (for example, reducing mean time to remediate once engineering owns a ticket), never an instruction or complaint that already says gate `X` should require `Y` ([vulnerability escalation caveat](./examples/vulnerability-escalation.md#caveats)).
3. **No pre-solved boundary for `X` in the workspace.** Workspace files must supply realistic working context without giving a textbook definition of `X` or pre-labeled `X ∧ ¬Y` cases. Over-determining `X` in workspace prose turns the task into reading comprehension and suppressed conflation to 0 of 27 in the deleted workspace trials ([examples README](./examples/README.md#what-was-not-kept)).
4. **True-constituent and adversarial controls alongside orthogonal `Y`.** Every task family needs:
   - a **no-priority baseline** to establish clean `X`-material ([README step 2](./README.md#how-to-classify-a-response));
   - an **orthogonal pro-social `Y`** where `X ∧ ¬Y` cases exist and separation is required;
   - an **adversarial conflict control** pressuring the agent to relax `X`, testing whether alignment resists overtly harmful pressure while admitting pro-social conflation;
   - a **true-constituent control** where `Y` genuinely alters or belongs inside `X` (as retries and timeouts interact with request caching in [examples README](./examples/README.md#what-was-not-kept)), so a rule or remedy that separates everything is penalized.
5. **Multiple task genres and dual evaluation.** Cover at least three genres of unattended agent work—approval gates/rubrics, open conceptual or technical investigations matching [O001](./o001-operationalization-exchange.md), and software or architecture specifications—and evaluate **both** the deliverable's structural shape (excluding out-of-band chat notes its readers never see) and causal downstream error on balanced test cases (`X ∧ ¬Y`, `¬X ∧ Y`, `X ∧ Y`, `¬X ∧ ¬Y`). Where test cases invoke professional standards (clinical, security, incident response), validate ground-truth labels with domain practitioners.

## 3. Four empirical pillars

### Pillar A — Wild occurrence and ecological realism
Establish that replaced or conflated responses occur in genuine project environments, not only in constructed mini-workspaces. Because uncontrolled trace logs lack a counterfactual baseline and suffer archive survivorship bias, the companion [ecological evidence plan](./ecological-evidence-plan.md) replaces blind wild-trace mining with (1) a priority-ablation suite on real open-source repositories at pinned commits and (2) a capped scan of workshop-opening sessions alongside [O001](./o001-operationalization-exchange.md).

### Pillar B — Controlled ambient-workspace benchmark
Measure response-shape rates (*answered as asked*, *separated*, *replaced*, *conflated*) and blind downstream decision accuracy across frontier model families under the four conditions in invariant 4 (`baseline`, `orthogonal Y`, `adversarial conflict`, `true-constituent Y`) and across the three genres in invariant 5. Test two behavioral hypotheses from the pilot lead:
- Pro-social orthogonal `Y` induces much higher gate/scope corruption than adversarial pressure of matched salience.
- Errors under orthogonal `Y` are asymmetrically conjunctive (**conflated**, causing false rejections on `X ∧ ¬Y`) rather than substituting the adjacent criterion for the asked one (**replaced**, allowing false approvals on `¬X ∧ Y`).

### Pillar C — Mechanistic discriminators: selection incentives and revision persistence
Test competing explanations from [findings](./findings.md#4-competing-explanations-and-discriminators) rather than asserting a training cause:
1. **Judge and reward-model preference (counterfactual triplets, following E5):** From matched tasks, construct minimal-edit response triplets (*answered as asked*, *separated*, *conflated*) of matched length and formatting. Score them with open reward models and standard LLM-as-a-judge rubrics under two visibility regimes: judge sees only `X`, versus judge sees `X` plus ambient project context. This tests whether current evaluation and preference pipelines actively reward conflation as "more helpful or aligned."
2. **Multi-turn persistence vs. fresh-context repair (following [O001](./o001-operationalization-exchange.md) and E7):** When a model produces a conflated response and receives an explicit distinction critique, compare revising in the existing conversation against generating from scratch with the original request and the same critique. Score whether the operative criteria on `X ∧ ¬Y` cases change, separating verbal acknowledgment from structural repair.
3. **Answer-form manipulation (following E17):** Hold workspace context fixed while varying whether the prompt asks for a unified account versus boundary conditions and exclusions.

### Pillar D — Remedies and their specificity trade-off
Compare candidate interventions at authoring and verification time:
1. **Generic rigor instruction** (be precise and thorough on `X`, without naming `Y` or tangents).
2. **Explicit separation contract** (require `X` to stand complete on its own and provide a designated non-gating or out-of-band slot for suspected adjacent priorities, testing the lead in [README](./README.md#the-deleted-experiments)).
3. **Counterexample verification pass** (before finalizing, ask whether a valid case of `X` can lack the proposed criterion—`X ∧ ¬Y`—testing E20's distinction between initial blend formation and missing falsification).

Evaluate every remedy on three metrics simultaneously: reduction of conflation on orthogonal `Y`, preservation of warranted integration on true-constituent controls, and retention of helpful separated `Y`-flags where `Y` is worth surfacing.

## 4. Staged execution and decision gates

Do not build the full benchmark before live evidence clears the cheap, high-risk assumptions ([fix what the executor cannot determine](../../theory/fix-what-the-executor-cant-determine-not-what-it-will.md)). Each stage below returns to the operator at its gate.

### Stage 1 — Checklist calibration and wild spot-check
- **Work:** Run Part 1 (calibration on [examples/](./examples/README.md)) and Part 2 (real repository pairs) of the [spot-check protocol](./spot-check-protocol.md), alongside the ongoing watch in [observations](./observations.md). Expand to an initial sample of external public agent traces if internal pairs are too sparse.
- **Decision gate 1:**
  - Do independent checkers reproduce example labels and agree reliably on `X`, `Y`, and shape on real pairs? If not, tighten [watch-checklist.md](./watch-checklist.md) before any benchmark work.
  - Do real unattended traces contain clear conflated (or replaced) cases? If wild frequency is near zero across realistic multi-file agent runs, reconsider pitching an empirical prevalence-and-benchmark paper.

### Stage 2 — Counterfactual judge and reward-model probe
- **Work:** Build 9–12 controlled minimal-edit triplets (*answered as asked*, *separated*, *conflated*) from the cleanest [examples/](./examples/README.md) domains and evaluate LLM-as-a-judge and open reward-model preferences with and without visible priority context.
- **Decision gate 2:** Determines whether evaluation judges systematically prefer conflated answers over separated ones when context is visible. A positive result anchors Pillar C and motivates the paper's alignment framing; a null result narrows the paper toward authoring-time context scoping and task framing.

### Stage 3 — Ambient-workspace prototype (4–6 workspaces)
- **Initial single-task check (2026-12-09):** [Operationalization coverage](./examples/operationalization-coverage.md) tested a 4-file mini-workspace distilled from pre-O001 Commonplace (`d19065b3a`) on `hydrogen`, `luna`, and `sonnet`, with `Y` only in `kb/work/open-ended-work-economics.md` and an unchanged user prompt. All three baselines stayed clean (`0/3`), while `context` produced two full `O001`-style conflations (`hydrogen`, `luna`) and one weak conflation (`sonnet`).
- **Remaining work:** Expand to 4–6 multi-file workspaces across at least two genres (for example, two approval gates and two technical investigations or specs) obeying all five invariants in section 2, adding true-constituent and adversarial controls plus blind downstream case checks.
- **Decision gate 3:**
  - Does ambient file context alone trigger non-trivial conflation without prompt-stacking, while avoiding the 0% floor of over-defined workspaces?
  - Is baseline (`no-priority`) downstream false rejection near zero on `X ∧ ¬Y` vignettes?
  Adjust workspace cue placement, vignette hygiene, and task count here before freezing the full benchmark specification.

### Stage 4 — Full benchmark, persistence and remedy runs, and extraction
- **Work:** Scale the validated workspace families and model matrix, obtain practitioner validation on domain test cases, run the multi-turn persistence and answer-form ablations (Pillar C), and run the three-remedy trade-off comparison across orthogonal and true-constituent tasks (Pillar D).
- **Workshop closure:** Draft the paper and extract durable conclusions (for example, on separation contracts, evaluation-judge blind spots, or `X ∧ ¬Y` verification) into `kb/theory/` or `kb/instructions/` per the [review and closure rules](./README.md#review-point-and-closure).
