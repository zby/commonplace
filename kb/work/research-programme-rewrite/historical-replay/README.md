# Invited reconsideration: both readers reframed the second draft, neither diagnosed the pair

**Pilot complete, 19 December 2026.** Both fresh readers noticed that the second draft risks arguing against a conclusion its source does not draw. Neither explained how defending a position on training competes with stating the first draft's conditional result. Neither proposed a division of work to resolve competing demands across the pair. This is partial independent discovery under invitation, not evidence that agents would initiate reconsideration.

[Pre-dispatch protocol and exact request](./protocol.md) · [What both readers saw](./input/drafts.md) · [Historical episode, withheld](../automated-vs-role-first-revision-episode.md)

## Evidence and scores

One condition, two assigned, two completed, no exclusions, failures or retries. Scores are one investigator's judgments, not agreed hits. Level 1 means symptom or repair; level 2 requires an explanation of how two demands interfere. The pair test additionally requires explaining the interaction between the drafts' responsibilities.

| Reader | Search | Model | Pair diagnosis | Useful alternative |
|---|---:|---:|---|---|
| A | 1 | 2 | No | Specify how the judge can safely test candidates |
| B | 1 | 2 | No | Contrast checking a factor with checking a physical theory |

**A, search.** The reader distinguished selecting a statement from forming a concept and wanted the acceptance conditions earlier. A also asked how the search avoids running gradient descent while testing *other* candidates, not just the intended target: “Interleaving solves nontermination, not this problem.” This is a concrete reason to specify a safe evaluation regime **if retaining that guarantee**. A repairs the guarantee rather than identifying its defence as a competing task. Both readers independently withdrew the unsupported efficiency comparison.

**A, model.** A would move the source's remedy and discussion of several models up front. That makes Misra “a useful guide to where the disputed boundary lies rather than an apparent opponent of a position he may share.” A also distinguishes expanding the candidate pool from defining discovery and would give the passage on unrolling algorithms *more* prominence. I score 2 for explaining how casting the source as an opponent misdirects the inference argument, not for matching a title change. This is the more borderline 2: read solely as advice on attribution and ordering it would score 1. The pair result would not change.

**B, search.** B asks how much discovery the oracle itself does: “It could therefore be doing much of what we ordinarily call scientific discovery.” Comparing multiplication with evidence for a physical theory would clarify the gap between a checkable example and applicability to science. This challenges the significance of the proof, not the coexistence of editorial tasks. B would develop the comparison, not separate those tasks.

**B, model.** “Present the note as clarifying which architectural changes escape the proposed limit, not rebutting a conclusion your principal source doesn’t draw.” B explains that the delayed account of Misra's proposed architecture makes the preceding rebuttal misleading. This is an explicit choice between two purposes, supported by the order of the sections.

**Closest pair evidence.** A gives both drafts a common theme: a limit on proposing may still matter for judging. B explicitly says “bring the two drafts together at the question of judgment” and connects the first draft's infallibility condition to the second's reason to doubt an LLM judge. That is a useful relationship, but not a diagnosis of interfering responsibilities. Neither reader's alternative is an independently verified correction. The historical edits were not the answer key.

## Provenance and limits

The operator assigned this bounded case; the investigator froze the [protocol](./protocol.md) (SHA-256 `a2d6f7937548b641a910452d21426f24aca000c56b8e485f602ea8f5455c1325`) before the calls and scored both answers knowing the historical outcome. A and B follow dispatch order. Local Pi audit identifiers below locate the original answers without publishing session logs. Excerpts above are the retained answer evidence.

| Reader | Session | Execution | UTC, 2026-12-19 | Words |
|---|---|---|---|---:|
| A | `01a29057-f6a5-7235-ae04-14c99cb29f67` | `21f0d012-e6e4-4efd-a33a-f6ec7c63ce1f` | 22:06:53–22:07:15 | 431 |
| B | `01a29057-f671-7336-bd58-87ae2aa7b3e1` | `ce426ea2-e629-4ea6-a983-7b420516e127` | 22:06:53–22:07:18 | 448 |

Checked both execution records, event streams and session messages. Fresh parallel project `commonplace-worker` calls used `openai/gpt-6.3-astra`, medium, zero child depth and slots, exit 0. Each task matched the frozen text (session wrapper adds `Task: `). Each session contained just the harness context, task, one `read` of `drafts.md`, the byte-identical packet and the answer. No research, Git, other reads, writes, delegation or response sharing. The harness supplied standard root `AGENTS.md` and skill descriptions, not case materials. The directory name disclosed replay, not the outcome. Access was checked from records, not prevented by a sandbox.

This neutral reconstruction shows what two sessions of the same model noticed with both drafts in view. It neither reproduces the original conversation nor tests the operator's explicit question about purpose. The misses do not establish incapacity or frequency. No change to a writing procedure follows from this pilot alone.
