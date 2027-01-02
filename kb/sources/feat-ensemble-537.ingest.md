---
description: "MeTTa-MOSES PR #537 describes a shared limit on adding Boolean rules and how later search uses revised training weights without reusing scores computed under old weights."
source: https://github.com/iCog-Labs-Dev/metta-moses/pull/537
api_url: https://api.github.com/repos/iCog-Labs-Dev/metta-moses/pulls/537
captured: "2027-01-01T22:06:29.065748+00:00"
capture: gh-api
genre: github-issue
snapshot_sha256: 5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986
ingested: "2027-01-01"
type: types/ingest-report.md
domains: [MeTTa-MOSES, AdaBoost, exact-expert boosting, deme merging]
tags: [improvement-loop, self-improving-systems, learning-theory]
learning_claims: true
---

# Ingest: MeTTa-MOSES Boolean ensembles (PR #537)

## Classification

In a [closed pull request](https://github.com/iCog-Labs-Dev/metta-moses/pull/537), Adonis-Tibebe describes porting two ways of combining Boolean rules from Classic MOSES to MeTTa-MOSES and reports local tests. Closed status alone does not establish a merge.

## Summary

In the contributor’s account, all search groups (demes) in one round share a limit on how many rules they can add to the model. Adding a rule changes the training weights for the next round. AdaBoost gives missed input patterns more weight in training and combines the rules by weighted vote for prediction. Exact-expert boosting admits a rule based on how often its positive predictions are correct, even if it selects few inputs. Training gives those inputs less weight. The final model predicts positive if any expert does (`OR`), and the system evaluates its precision and coverage on the original table.

## Quotes

> A candidate can qualify as an exact expert even when it covers only a small part of the table. Admission checks the precision of that rule’s own selections, and training lowers the weights of patterns it already covers. The final model combines the experts with `OR` and evaluates both precision and the coverage constraint on the original table.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — Exact experts

> Candidates from different demes compete for the same `--boost-promote` budget. With three demes and `--boost-promote=1`, the whole expansion can promote one candidate.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — Deme merging and archive updates

> After promotion, the boosted path recomputes archived scores from the saved behavioral vectors, restores score order, and then applies diversity and resizing. The next expansion uses the updated scorer. Batch scoring and hill climbing both receive that scorer, and boosted candidate scoring bypasses cache entries that could contain scores from earlier weights.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — Deme merging and archive updates

> AdaBoost lets several classifiers contribute to a Boolean prediction and gives later candidates more reason to improve examples that earlier candidates missed.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — Motivation and Context

> I also ran `parity3` with seed `3` in ordinary, AdaBoost, and exact-expert modes. The ordinary and AdaBoost runs matched their results from before the reducer patch. The exact-expert run had previously exited without a final result. With the patch, it returned a model with a score of `1.0`. A separate reducer probe found one edge case. The sentinel filter can also remove a direct tree leaf when a CSV feature is literally named `Nothing`.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — How Has This Been Tested?

> This PR ports two Boolean ensemble modes from classic MOSES to the MeTTa pipeline. AdaBoost combines classifiers through a weighted vote.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — Description

> Each candidate keeps its original per-pattern behavioral score, while the ensemble tracks training weights separately.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — AdaBoost

> When a candidate is promoted, the port computes its error from the saved behavioral score and the current training weights. It follows the classic calculation for the candidate’s vote weight, reduces the weights of correctly classified patterns, and increases the weights of missed patterns.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — AdaBoost

> retains ordinary per-deme merging, and adds expansion-wide merging for both boosted modes.
> --- `kb/sources/.snapshots/feat-ensemble-537.md` @ `sha256:5753721b4ad35f33038105a25460430988c0c00030ff70029f4651de3f3b3986` — Production files, merge-demes.metta

## Connections Found

The PR illustrates a [proposal-selection loop](../theory/anatomy-of-the-generate-and-test-learning-loop.md): search proposes rules, promotion selects among them and the model uses the selected rules to predict. We read the reweighting as a direct update within that loop. The account specifies how to change weights after promotion rather than describing a choice among competing weight updates.

## Learning Claims (our opinion)

The reported mechanism supports learning within a run: later search uses the revised weights. The system rescores archived rules from saved results for each input pattern. It also passes the updated scoring function to both batch evaluation and local search, bypassing potentially stale scores. This changes how the next round scores candidates without guaranteeing a different winner. It establishes neither reuse across runs nor improved predictions.

Two [theory builder](../theory/definitions/theory-builder.md) conditions are clear: each Boolean tree states a rule and the model acts on what it says. A per-pattern error can locate a disagreement with a label. The account does not show the system stating which part of the rule, label or test it blames or using such a criticism in the next round.

Exact experts illustrate a [limit of a fixed combination rule](../theory/learning-inside-a-fixed-decomposition-inherits-its-mistakes.md). If an expert makes a false positive, adding more experts by `OR` cannot undo it. That restriction does not follow for a weighted vote.

## Extractable Value

1. **Reuse individual results only while they remain valid.** Suppose two KB revisions each fail one of two equally weighted checks. If only the weights change, the saved verdicts can break the tie when the revisions failed different checks. Recompute totals wherever selection uses them. If a check itself changes, its old verdict may need retesting. [experiment]
2. **Apply a shared limit once to the whole pool.** The PR’s three demes can promote at most one rule together when the limit is one. Likewise, if parallel reviewers propose edits but only one edit may be accepted, make one selection across their proposals. Separate selections could each accept a different edit. [quick-win]

## Limitations (our opinion)

The `parity3` comparison varied a patch to the code that simplifies Boolean trees. It shows that one exact-expert demo finished after the patch, not that boosting beats ordinary search. Nor does that before-and-after test establish agreement with Classic MOSES: the [porting instructions](./metta-moses-classic-moses-as-the-oracle.ingest.md) call for comparing the two implementations on the same table and seed.

## Recommended Next Action

Consider adding the PR’s cache bypass to the [proposal-selection loop note](../theory/anatomy-of-the-generate-and-test-learning-loop.md) as an example of how to keep old scores from masking a change in priorities during later search.
