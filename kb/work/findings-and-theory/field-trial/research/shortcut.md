# Should we investigate why nobody used a shortcut?

**For one maintenance decision, sometimes not.** A cheap way to rule out the advertised saving is to find another requirement that forces exactly the work the shortcut was meant to avoid. This is a way to order an investigation, not a way to infer why somebody did not use a feature. It connects [46 and 47](../rounds/first.md) with [62](../rounds/second.md).

## A case where a usage study could not rescue the promise

A historical plugin could follow a moved installation. Without it, the user reran setup to repair links. Does uptake tell us how many setup invocations it saved?

At `e466a0a73`, see `kb/work/framework-delivery/probe-results.md:3–21` and `design.md`, especially the base installation and concrete read permission. Under that design setup repaired **both** links and permissions. When the path stayed the same, ordinary upgrades required no setup call to start with. Moving to a new, uncovered path required setup for permissions even if all the links repaired themselves. For a history consisting of these two event classes, perfect selection cannot remove a single setup invocation. No frequency estimate is needed. The plugin also required independent acceptance. The project dropped the remaining test of this option: see `6536aabbf:kb/work/framework-delivery/results-claude-code.md` step 6, and the [later decision](../../../../reference/adr/086-projects-read-the-library-from-the-installed-package.md) under Harness plugins.

The trial did not predict that historical outcome. It reconstructed the contrast. It counts invocations, not time saved inside a call, and does not price future plugin-only functionality. A permission route that remains valid after moves could change the decision. A separate reason to run setup can eliminate the plugin’s saving without making automatic relinking cease to work.

## Why “everyone uses it” is not an upper bound

The initial proposal suggested perfect uptake. F found a trap. Suppose two difficult lookups each save six minutes, eight easy lookups each lose one, and maintenance costs eight. Universal use saves four before maintenance. Using it only on difficult lookups saves twelve. Rejecting the shortcut from universal use would get the direction wrong.

For **separable** occasions, grant a hypothetical chooser free selection, free skips and the most favourable credible saving on each occasion. Sum only positive savings. If even that cannot justify the avoidable cost on the same horizon, no finer estimate of uptake alone can reverse the comparison. Use comparable units and include transition cost on the right alternative. If there are other goals, bound their combined contribution or state that the conclusion applies only to the advertised one. When one use teaches a later user or several components can jointly eliminate a call, bounding isolated uses may not bound the package. Compare the package instead. A bound that might pay is not evidence that the actual shortcut does.

This applies [the cost of work removed](../../../../theory/an-insufficient-summary-precedes-the-source-rather-than-replacing.md#count-removed-fallback-work-not-compression) and [stopping when bounds decide](../../../../theory/an-objection-can-show-where-to-split-a-comparison.md). It isn't a new economic law. The decision it changes is **which evidence to buy first**. When the cost of constructing a bound approaches the cost of observing use, the supposed shortcut for the investigator may itself fail this test.

## The motivating tag case does not settle so cheaply

[The earlier investigation](../evidence/boundaries.md) distinguished a lookup that the old mark allowed the reader to skip from an exact list the page need not print. We found two reasons not to infer the benefit of the retired mark from the operator's report of continued searches:

- **Actual contrary reports, different promise.** The 45-report sample was selected by date, not search behavior (`07e990f67:kb/work/connect-report-mining/README.md:13`). Its `batch-1-raw-findings.md:38` names three reported skips for `self-improving-systems` among the first 15. These are secondary records, not measured saved calls. The then-current mark promised direct links. `git diff 5a8078e25^ 5a8078e25 -- kb/types/tag-readme.md` changes the guarantee while preserving permission to skip. Pooling these older successes with later searches treats two offerings as one.
- **A later sample with no relevant opportunity.** See `fdd800151:kb/work/tag-maintenance-and-collection-scope/search-checks.md:5–18`. Neither exact membership question had the relevant mark. Source discovery, untagged notes and backlinks were not what the mark guaranteed. Those five deliberately selected checks cannot establish ordinary demand. Nor is the number of editorial links added a lower bound on avoidable work: they may have been worth adding anyway. [The historical link test](link-check.md) shows how the count changes with the promised service.

The old check also caught omissions. A collector can enumerate assigned members without protecting the editor against leaving one out of a curated path. [ADR 140](../../../../reference/adr/140-tag-heads-are-selective.md) is the decision; this investigation neither prices that separate service nor reopens it. To estimate net historical value one would need a defensible workload for the same version, comparable alternatives, the residual work and avoidable upkeep. To ask whether the same action could mask a changed guarantee we needed only the two contracts.
