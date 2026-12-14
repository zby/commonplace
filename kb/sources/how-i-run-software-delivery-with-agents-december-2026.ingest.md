---
description: "Sobiecki's release watcher compares new harness capabilities with current work. It suggests a test for finding newly actionable KB tasks without commissioning them."
source: https://zbigniew.me/writing/how-i-run-software-delivery-with-agents/
captured: "2026-12-07"
capture: html-article-extraction
capture_scope: full-source
genre: practitioner-report
snapshot_sha256: b0ce76ed16e941a5cfe9da3352f4eb63718af2c1f5f837b0f22f2bec6f7a1aa0
ingested: "2026-12-07"
occasion: "It is not an authority - but maybe it does have good ideas? Check what we currently have on the unresolved frontier"
type: types/ingest-report.md
tags: [goal-prioritization, learning-theory, self-improving-systems, improvement-loop]
domains: [harness releases, cross-repository delivery, decision tickets]
---

# Ingest: How I Run Software Delivery with Agents, December 2026

## Classification

Zbigniew Sobiecki [describes a platform he builds and uses](https://zbigniew.me/writing/how-i-run-software-delivery-with-agents/) on his own repositories. He distinguishes the fictional shared-task app used to explain the workflow from incidents and review counts in the platform repository.

## Summary

Who gets to decide whose task disappears when one person presses Snooze? Sobiecki follows that question from a spec writer to the sole human operator, then follows the answer into a backend contract, a frontend button and tests with two accounts. Repository managers direct specialists; a coordinator handles dependencies across repositories. The operator settles product choices rather than directing each handoff. The article explains how role permissions, independent review and checks on the latest commit enforce different parts of that arrangement. It also describes work no feature request initiates: a release watcher checks whether new harness features matter to current projects, and a retrospective agent looks across runs for recurring costs.

## Quotes

No source quotes have been retained yet.

## Connections Found

The release watcher offers a test case for finding the [unresolved frontier](../reference/definitions/unresolved-frontier.md): work an available actor can do now, not a list of tickets or permission to start them. [Commonplace's account of where change candidates come from](../reference/case-studies/where-change-candidates-come-from-in-commonplace.md) already describes internal signals, such as a changed note making a review stale. Sobiecki starts from a change *outside* the repository and asks which local work it affects. Commonplace's batch assessment recommended four of twelve theory and reference work packages; it did not test selection of recurring work. The four recommendations did not become four tickets: one note was retired instead of edited, one was rewritten more broadly, one experiment moved to another workshop, and the proposed naming-time vocabulary check was declined. The release check suggests a way to test recurring selection without confusing a recommendation with a decision.

## Extractable Value

1. **Check the reason for deferral against a release, not just the release against a feature wishlist.** Sobiecki compares stable releases with his roadmap and open work, and files options rather than starting implementation. For a KB task, a new capability might remove the blocker, leave it intact, or do away with the need for the task. Only the first outcome makes the deferred task newly actionable. [experiment]
2. **Name what would unblock the worker.** The fictional frontend may need an agreed API contract, not running backend code. Passing along the contract costs no change in backend priorities; moving implementation forward might delay a promised fix. This gives the [question about minimum useful summaries](../theory/context-isolation-for-focus-conflicts-with-global-prioritization.md#open-questions) a concrete pair of cases that the same status, “blocked on backend,” fails to distinguish. [quick-win]

3. **Look for costs that successful runs hide.** Sobiecki's retrospective agent samples ordinary runs as well as troubled ones. His example is several implementers each working out how to invoke the same test. Every ticket could pass; reading the runs together would suggest one missing instruction. A small sample of retained KB runs could test whether that comparison finds a concrete repair that no individual run called for. [experiment]

## Limitations (our opinion)

The walkthrough illustrates decisions; it does not record how often managers made the right ones. Sobiecki reports independent reviews on 112 merged platform PRs in November, counting review rounds by distinct commits checked. That count excludes abandoned work and says nothing about opportunities the release watcher missed, proposals the operator rejected, or time saved over checking releases himself. The article gives no reason to infer that a standing manager or a new queue is necessary for the comparison.

## Recommended Next Action

If this question is reopened, replay a November 19 Commonplace handoff. Two writers had edited the same two test files. Git could show that one writer had committed its other changes; only that writer could agree to leave the tests for the other to stage. Give a fresh successor the task brief and access to the existing mailbox at a documented check point before staging. Can it identify which files it may stage, which it must leave alone, and whose agreement settled the split, without a human relay? If not, distinguish a reply it could not access from one it did not notice or one that left ownership ambiguous. No actual staging, new queue or standing manager is needed for the test.
