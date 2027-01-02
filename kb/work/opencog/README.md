# What can Commonplace use from OpenCog?

On 2027-01-01 the operator commissioned repeated exploration, theory development and pruning, starting with one hour. Investigate [OpenCog Hyperon](https://superintelligence.io/portfolio/opencog-hyperon/) and its predecessors for useful infrastructure, research results and experience with long-running development. The operator suspects that projects can lose focus as they collect smaller efforts of very uneven quality. Test this; do not make it the explanation by default.

A component may repay study even if the architecture fails. Conversely, projects of uneven quality could still build effectively on one another. Look for an identifiable result that another effort **used**, what that effort still had to do, and how this changed on a later occasion. Compare with what developers could do separately. Keep the project's history distinct from claims about how often this happens elsewhere, especially in autonomous systems.

## Where to resume after two hours

**Look for edits the next author could skip.** [The MeTTa-MOSES port history](./histories.md#which-later-changes-did-the-tests-inherit) shows both outcomes in the same three files. A shared import list carried new modules into two tests without separate edits to add them there. Another dependency appeared explicitly in all three files. The interesting quantity is the work a later change still requires, not how much code is shared. Loading a module does not mean checking its behavior.

[The project histories](./histories.md) also explain why one hoped-for integration did not happen, which backward-chaining experiments traveled to new projects and why several superficially similar fixes should not be counted together. There is evidence of both reuse and reconstruction. We have no defensible estimate of the share of projects that lost focus, or that would have done better independently. Do not rank the portfolio or recommend switching Commonplace to MeTTa on this evidence.

[The mixed learning comparison](./meaning.md) asks what a third program can do with a result learned for two other purposes. There is empirical evidence that a well-chosen second task can change how well a model recognizes the inputs it uses. There is no demonstration here that ordinary successive additions keep earlier skills affordable to check. The arithmetic tasks were trained jointly. The port’s repairs were made by people.

**For Commonplace.** When changing how an agent checks a note, pick one past failure that the change should catch. Can the old example still expose it when run through the same configuration as ordinary reviews? If a test deliberately pins an earlier policy, keep it for that purpose. Do not count it as evidence about today’s defaults. The port’s [test setup](./histories.md#a-check-a-later-task-actually-inherited) illustrates both the value of sharing and the reason to keep some differences explicit.

Three design arguments survived the second cycle. They are not three empirical findings about OpenCog:

- [What an editor must preserve](../../theory/a-starting-point-for-edits-need-not-copy-the-original.md) depends on what happens when nobody accepts a change.
- [Which repairs get investigated](../../theory/local-repairs-can-hide-a-case-for-changing-a-shared-rule.md) can depend on whether a maintainer groups similar incidents before discarding cheap ones.
- [Which second check to run](../../theory/a-second-use-can-make-an-answer-reliable-for-a-third.md) can depend on the frequency of cases that would still need work for a later decision. This conclusion requires verified decisions, not just more training.

**Next decision.** Before another broad search, check whether a bounded follow-up can observe both routine changes and failures. Start with consecutive changes to the port’s shared setup. Identify which tests inherited each change, which needed separate edits, and which actually distinguished the old behavior from the new. Count changes that needed neither a correction nor a comment. Also look for [requests before selection](../weng-formal-symbolic-learning/comparison.md#a-rival-explanation-for-sustained-progress): even a complete record of merged changes misses proposals abandoned before integration. If only successful demonstrations are available, stop rather than extrapolate from more of them.

[Second-hour evidence and review record](./second-reviews.md) · [Editor draft](./prototype.md) · [Independent work draft](./independence.md) · [Reuse draft](./reuse.md)

## Earlier work

[First exploration](./exploration.md) · [First decisions](./decisions.md) · [First reviews and stopped draft](./reviews.md). Drafts in this directory are inputs, not current conclusions.

## Cycle

1. **Explore.** Read project pages, follow references, seek both failed and working cases. Ingest the sources that can change a judgment. Keep source leads, competing explanations and discriminating observations here. The earlier [memory-based scan](../cognitive-architecture-transfer-scan/opencog.md) suggests questions, not evidence. Coordinate with [the executable learning investigation](../weng-formal-symbolic-learning/README.md) on changes to programs and the expense of checking later revisions.
2. **Exploit.** At the point where a case changes a Commonplace decision, check existing coverage and put the open question and evidence in a workshop draft. Use `cp-skill-develop` for chosen contributions to `kb/theory/`, including its independent review and guarded publication. Obtain separate Neon and Fable comments through Workjig on the same text. Use the applicable Commonplace reviews, including critique, friction, premises, all four compression checks, synthesis and role. Reconsider the whole argument rather than adding one qualification per comment. Discovery alone does not authorize applying links. Leave an unsupported or redundant idea unpublished.
3. **Clean up.** Remove unproductive branches from active work. Keep a short reason when it prevents rediscovery. Record which judgment changed, remaining blockers and the next observation worth buying. Reopen selection after that observation, not after exhausting a list of projects.

Record each cycle's source and review references with its decisions. Keep full sources and worker output private. This is a literature and development-history investigation, not authority to change production, run benchmarks, commission repository analyses, commit or start another timed cycle. Close once the useful results and consequential limits have durable homes and no remaining lead warrants another cycle. Remove this workshop and its navigation entry then.
