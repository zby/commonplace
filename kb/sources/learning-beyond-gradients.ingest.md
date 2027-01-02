---
description: "Weng’s Breakout controller shows how replay can guide a coding agent’s revision of an executable rule. The repair later interfered with paddle contact. What it cost to check both behaviors remains unknown."
source: https://trinkle23897.github.io/learning-beyond-gradients/
captured: "2027-01-01"
capture: html-article-extraction
capture_scope: partial-source
genre: practitioner-report
snapshot_sha256: 5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669
ingested: "2027-01-01"
occasion: "integrate Weng's formal-symbolic learning into Commonplace's broader account of learning; investigate coupling complexity, history compression, feedback, what decomposition lets an investigator answer, and limits."
type: types/ingest-report.md
domains: [heuristic learning, coupling complexity, EnvPool, Atari57]
tags: [continual-learning, learning-theory, self-improving-systems, improvement-loop, observability]
learning_claims: true
---

# Ingest: Learning Beyond Gradients

## Classification

Jiayi Weng describes experiments prompted by a need for cheap, reproducible policies to test the game environments in EnvPool, which Weng maintains. The [personal account](https://trinkle23897.github.io/learning-beyond-gradients/) includes configurations and local reruns. Weng credits the coding agent Codex with writing the experiment reports in the appendix.

## Summary

Weng calls the process of using a coding agent to revise software from experience *Heuristic Learning*. The *Heuristic System* it maintains includes the policy, state detectors, tests, trial history and means of updating them. In Breakout, replay showed the paddle returning the ball along a repeating path that cleared no more bricks. Periodically offsetting the paddle’s target after a long stretch without reward raised the reported score from 387 to 507. But the offset could also pull the paddle away just before contact. The version that reached the maximum score of 864 reduced the offset near contact late in the game, among other changes. Weng calls the burden of managing such interactions *coupling complexity* and argues that coding agents could keep it manageable by simplifying accumulated patches and testing old capabilities. In a separate unattended search across 57 Atari games, median human-normalized scores led two reinforcement learning baselines early but trailed them near ten million environment steps.

## Quotes

> The policy was already good at returning the ball, but it sent the ball into a periodic route: it would not die, but it would not clear more bricks either. A human writing by hand might keep tuning "return accuracy." Codex inspected the video and the last few dozen steps of trace, then localized the issue to a lack of perturbation in the ball trajectory.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:263-263` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> The first effective mechanism was loop breaking: if there had been no reward for a long time, periodically add an offset to the predicted landing point and knock the ball out of the local cycle. That moved the score from <code>387</code> to <code>507</code>.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:267-267` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> The final useful change was a late-game condition: after the first wall of bricks, the stuck offset only applies when the ball is still far from the paddle; when the ball is close, the offset is gradually released, otherwise the last few bricks pull the paddle away. It also added a tiny paddle-drift compensation for the one-step delay between action and paddle position.</p>
> <pre><code class="language-python">if score &gt;= 432 and stuck_release_horizon_steps &gt; 0:
>     release_ratio = clip(steps_to_paddle / stuck_release_horizon_steps, 0.0, 1.0)
>     offset *= release_ratio
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:297-300` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> Here I define <strong>coupling complexity</strong> as the level of strategy complexity a coding agent can maintain in order to support HL. More concretely, it is how many interdependent states, rules, tests, feedback signals, and historical constraints an update has to account for at the same time.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:187-187` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> This cannot be measured by lines of code. A 500-line policy with clean module boundaries, good tests, reproducible state, and clear logs may be easy to maintain. An 80-line policy where every line affects every other line, with no logs or replays, may be a time bomb.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:188-188` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> An HS that only grows and never compresses will keep increasing coupling complexity until it exceeds maintenance capacity.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:197-197` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669` — HS = heuristic system; last of Weng's "working hypotheses"

> After more iteration with Codex, I started calling this process <strong>Heuristic Learning (HL)</strong>
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:78-78` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> Its feedback is consumed by a coding agent, and can come from environment reward, test cases, logs, videos, replays, or human feedback.</li>
> <li>Its updates do not use backpropagation. The coding agent directly edits policies, state detectors, tests, configuration, or memory.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:82-83` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669` — "Its" = HL; two adjacent items of the defining list

> HL is the learning and update process. The object maintained by HL over time can be called a <strong>Heuristic System (HS)</strong>.</li>
> <li>An HS is more than an isolated <code>policy.py</code>. It contains at least a programmatic policy, state representation, feedback channels, experiment records, replays or tests, memory, and an update mechanism executed by a coding agent.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:84-85` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> If HL has ancestors, they are expert systems and rule systems. Before coding agents, their maintenance cost was brutal.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:139-139` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> The problem was not that heuristics were useless. The problem was that humans could not afford to keep maintaining them.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:146-146` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> HL can forget too, just in a more engineering-shaped way:</p>
> <ul>
> <li>A new rule fixes one failure mode and breaks an old scenario.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:160-162` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669` — first of five listed ways

> So HL does not automatically solve Continual Learning. It turns "avoiding forgetting" into a more engineering-oriented problem.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:168-168` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669`

> After every new best score, simplify the code and verify that the score does not regress before keeping it.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:417-417` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669` — last stop rule in Weng's "Atari57 batch prompt summary"

> policy.py: the current best heuristic, simplified where possible.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:408-408` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669` — first output file in the same prompt summary

> Codex tried deadbands, serve offsets, stuck offsets, brick-balance bias, and lookahead steps. Many directions did nothing.
> --- `kb/sources/.snapshots/learning-beyond-gradients.md:297-297` @ `sha256:5614374b45fce804fbe4bdd479cf0c0a108dba7e687d11a64904406ae61c2669` — Breakout, the move from 839 to 864

## Connections Found

Breakout illustrates [diagnostic richness](../theory/diagnostic-richness-constrains-outer-loop-learning-quality.md): scores rank controllers, but video and recent steps suggested why accurate returns stopped producing points. Inspecting the failure, revising a rule and testing it in later trials illustrates a mechanism for [learning with fixed model weights](../theory/deployed-systems-can-learn-from-feedback-with-fixed-model-weights.md). The code carries the repair without requiring a model update. The report does not verify identical weights across edits or show continued adaptation after deployment.

## Learning Claims (our opinion)

Weng’s agent probes the environment, writes detectors and rules, runs episodes, inspects failures and carries selected changes into later trials. In the Atari57 batch (57 games × two observation modes × three repeats), the prompt requires simplifying each new best policy and checking that its score holds before keeping it. That is a rejection criterion for simplifications, not evidence that every edit passed an independent test.

The learner here includes the coding agent, its tools, the policy it runs and the records it uses. Neither the pretrained model proposing edits nor the controller executing them performs the whole update alone. The diagnosis can be stated in ordinary language. The control rules have a [formal-symbolic form](../theory/definitions/representational-form.md): the controller mechanically applies the conditions and actions they specify. Breakout gives the clearest evidence for assessing the [theory-builder conditions](../theory/definitions/theory-builder.md):

- **Localized content:** The published branches separately specify when to offset the landing target and when to reduce that offset. Each condition can be challenged without replacing the geometry calculation.
- **Consumption:** The offset enters the target position that guides paddle movement. The appendix gives the same seed and step cap for the 387 and 507 runs, with the offset disabled and enabled respectively.
- **Content-directed criticism:** Weng reports that Codex inspected the replay and trace and identified the need to vary the ball’s path. The problem was not inaccurate returns but repeating the same successful return.
- **Iteration:** The earlier repair itself became a candidate for correction. The later rule keeps the offset but, at scores of 432 or more with a positive release horizon, scales it down as the time to contact falls below that horizon. This fits the diagnosis that the offset could pull the paddle away. The account does not establish whether that diagnosis guided the choice or explained it afterward.

Retained edits changed later play, and the reported gains support improvement on those configurations. Weng reports three episodes at 864 using game memory (RAM). Codex then reused the controller with detectors reading screen pixels (RGB). The 14,504 environment steps to the first RGB maximum count only play during transfer and retuning, not discovery of the controller from pixels alone. Independent searches across games do not show that one game’s repairs helped the next.

The agent could change what it computed from observations, remember time since reward and compose actions into sequences. The Atari batch fixed observation access within each run, game dynamics settings and the scoring task. As the [fixed-decomposition account](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md) predicts, success within those constraints does not vindicate them. In the Atari57 run of Montezuma’s Revenge, a 400-point replay on one seed shows that 86 timed macro-actions could reproduce a route. It shows neither recovery after a deviation nor that recovery was impossible with the available observations and history.

## Extractable Value

1. **Separate the demands of an edit from the updater’s capacity.** Weng’s *coupling complexity* covers both the interactions an edit must respect and how many the agent can manage. For a KB rule change, distinguish which callers and prior cases depend on it from which dependencies the agent can check by replay within budget. Better tools can raise capacity without removing a dependency. [quick-win]
2. **State which question the parts answer.** The assumption about when to offset the target can be criticized separately, as in an [addressable theory](../theory/definitions/addressable-theory.md). What an inspector can derive from the parts within budget is a different question: [decomposition-based answerability](../theory/definitions/decomposition-based-answerability.md). With release enabled, halfway through the release interval the rule halves the offset. Whether the ball then clears the remaining bricks requires more information about the game or a rerun. [quick-win]
3. **Test history compression on the next repair.** Weng proposes folding accumulated exceptions into simpler rules, not merely shortening logs. Compare a patch stack with a consolidated version that passes the same old cases. Give both the next failure. Compare repair effort and check for regressions on withheld cases that distinguish the merged exceptions. To assess net savings, include consolidation cost and track both versions over a series of repairs. [experiment]

## Limitations (our opinion)

The [Codex-written experiment reports](https://trinkle23897.github.io/learning-beyond-gradients/#en-appendix) compare play with and without the offset, not development with replay versus scores alone. The 864 configuration changes several settings and raises the episode cap. It cannot isolate the contribution of tapering the offset.

The [readable-artifact loop](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) depends on being able to check an edit’s effects within budget. The interaction shows what needs checking: can the paddle still break a repeating path while staying close enough to return the ball? It does not show how much those checks cost. No matched long-running comparison measures maintenance cost, forgetting or the effect of compressing history.

The Atari57 comparison counts environment interactions, not the cost of agent inference, diagnosis or editing. Weng also reports results after selecting the best observation mode or run per game. Those results describe what the searches found at best, not performance with a mode chosen in advance. The English article and appendix were captured, but linked media and experiment files were not archived with them. The account therefore supports reported diagnoses and scores, not independent inspection of the trajectories or verification that each search followed the prompt’s simplification check.

## Recommended Next Action

Add the Breakout offset repair to [The readable-artifact loop is the tractable unit for continual learning](../theory/readable-artifact-loop-is-the-tractable-unit-for-continual-learning.md) as a worked example distinguishing what inspection predicts about a rule from what replay must check about its interactions.
