---
description: "When can a commit message replace a decision record? A KB link migration shows what a later agent can find, check and revise even when the rationale is identical."
type: types/note.md
traits: [title-as-claim, has-comparison]
tags: [agent-memory, learning-theory, observability, context-engineering]
---

# Git history, agent traces and ADRs divide work differently

A maintainer can group development work by changes to the product, by operations performed while producing it, or by design decisions and their premises. The groups need not coincide. A commit message can do the work of an architecture decision record (ADR) when it carries the decision and its grounds, later maintainers can find it from the work they face, and they can tell whether it still governs. Having the same words on file meets only the first condition.

## Can we drop the old links?

Suppose a KB moves its notes to shorter paths. A later agent sees a directory of redirects and proposes deleting it because every link in the KB already uses the new paths.

- **Git history groups changes by committed state.** One migration commit moves the notes, updates internal links and adds redirects. Its diff gives the agent an old-to-new path map. Reverting the commit wholesale to remove the redirects would also undo the move.
- **An agent trace groups activity by recorded operation.** During migration the internal check passed, but a request to an old URL in a published newsletter returned 404. The agent tried one rewrite rule that stripped directory names. Two notes called `index` then landed on the same page. The agent discarded the rule and generated individual redirects. Neither committed snapshot shows the trial.
- **An ADR groups choices by the problem they settle.** “Keep published URLs working because we cannot edit links in old newsletters.” That commitment governs future moves too. Withdrawing it would leave the case for shorter names intact.

The newsletter request exposes a gap in the internal check. It cannot tell us whether the project agreed to support newsletter readers. Conversely, the commitment alone gives no reason to reject a single rewrite rule. If a later agent proposes one, the trace supplies a pair of paths to try. A rule that distinguishes them might work.

## Same rationale, different ways to reach it

Give the commit message and the ADR identical text and links to the newsletter and the failed request. Copying [a premise already recoverable from a commit](./design-rationale-must-preserve-unregenerable-decision-premises.md) adds no information about why the redirects exist. It can change who finds the premise.

Starting from the redirect directory, a maintainer can follow its history if available. Starting from a proposed move elsewhere, a maintainer may need a topic index. Suppose the project deliberately left tag pages at their original paths. There is no change to those pages to lead a reader to that decision. An index can point to the migration commit just as well as to an ADR.

But a reader following an old commit ID bypasses the index. A later policy change might not touch the redirect directory at all. A maintained ADR at its current path can point to its successor; the original commit message cannot be updated in place. If readers arriving through either path check a current decision index, the commit plus that index serves the same purpose. An unmaintained ADR offers no such assurance.

## What to preserve during the move

**Keep the evidence before you know which trial matters.** Once logging is enabled, capture can be incidental. Interpreting a long trace later is not. A [retained excerpt](./retaining-episode-evidence-keeps-a-distilled-rule-open-to.md) with the attempted rule, tested version, requests and destinations can replace the run for investigating that collision. It cannot answer an unforeseen question about a different attempt it omits. Repeated text can make lossless storage cheap without making the trace cheap to [load into context](./session-history-should-not-be-the-default-next-context.md). Sensitive data and deletion obligations can limit capture and retention.

**Decide what should prompt a future check.** None of the records helps an agent that never looks. A pointer beside the redirects can prompt consultation. A regression test run on every proposed change can instead demand that both published URLs reach their intended pages. It catches a wrong destination even when the response is successful. It cannot settle whether the project should still honor the old URLs.

## Scope

These are ways of organizing records, not exclusive properties of their media. All three can live in one repository. A trace exposes only what was captured. Neither a recorded sequence nor a stated rationale establishes the participants’ actual motives or supplies everything needed to reproduce the run.
