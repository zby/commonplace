# The Commonplace research program and the forgetful scientists

**Operator decision, 2026-12-23.** This workshop began on 2026-12-22 as a revision of the [circulating fixed-weight essay](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md). Develop **two self-standing articles**, not one longer replacement. Leave the circulating essay intact until the new article is ready.

> The research program article should explain what we are trying to discover and how we intend to investigate it. The thought experiment should explain why one of those questions is so interesting.

## Two articles and a living plan

**New research program article.** The subject is open-ended knowledge work involving AI agents: work for which we cannot specify all the future problems, necessary knowledge or methods in advance. Science is our primary model, not the subject or the only possible model. Explain why we start there rather than, for example, with a large enterprise: the creation, criticism and transfer of knowledge across generations, the scale of that activity and the studies of how it works. Ask what makes a practice useful and whether that mechanism survives the change to agents.

Show how studying science and other agentic systems, developing explanations, running comparisons and investigating failures in Commonplace inform one another. Distinguish conducting research from developing useful software and operating the wiki. A negative result can advance the research. People and agents working together are worth studying even if agents never take over every judgment.

Give readers the main questions, working conjectures, competing explanations and proposed investigations. Explain their relationships and priorities without repeating each supporting argument. Fixed weights are an experimental condition and a practical constraint, not the boundary of the program. Keep the article short enough that readers and agents can use it without loading every investigation.

**Existing essay.** Later, let the forgetful scientists carry a self-standing inquiry into cumulative progress across generations. Keep the observatory, the distinction between dividing and reducing prerequisites, and the possibility that discoveries can keep the frontier within reach. Explore what changes when individual continuity shrinks and what personal experience might contribute. The essay can ask how far science could go without obliging the research program to settle whether progress can continue forever.

**Living research plan.** This is working material, not an article or necessarily a single document. It can include rough questions, competing proposals, abandoned leads, partial results and experiments at different stages. Let its organization emerge from use. Someone returning to an investigation should be able to find where it stands, what might be worth trying next and why. Don’t require a settled order of work or a coherent narrative across investigations. Keep the changing details out of both essays.

The [declared frame](../../reference/commonplace-declared-frame.md) remains the reference for the system boundary, practical objective and attribution of results.

## Material for the new article

The [reconstruction](./reconstruction.md) supplies the evidence. Read [Opus’s review and the operator’s answers](./reconstruction-review-opus.md) alongside it: the closing questions now have answers. The five problems belong together without requiring five sections. The operator reports that many explanations began as personal intuitions that agents helped develop and criticize. Giving agents more responsibility for proposing and choosing ideas is an aim, not a result.

**Across all five problems: what changes with a stronger model?** Give this one short passage, not a sixth research problem. For instance, a reminder to check citations might become redundant. A stronger model still needs access to the source, and an author’s choice of what counts as adequate evidence is not settled by model capability. Ask which tasks to leave to people, agents or a program. Compare the same work before and after the upgrade separately from the harder work we might then attempt. See [what a note does for its reader](../../theory/model-upgrades-obsolete-notes-by-function-rather-than-uniformly.md), [why a function is external](../../theory/why-a-harness-function-is-external-predicts-its-fate-across-upgrades.md), [fixed difficulty versus harder assignments](../../theory/scaling-absorbs-scaffolding-at-fixed-difficulty-not-at-the-frontier.md) and [when to reconsider a programmed rule](../../theory/codification-and-relaxing-navigate-the-bitter-lesson-boundary.md).

**Completed example, option A: the [write-brief pilot](../../theory/evidence/full-write-briefs-cut-edit-drift-one-line-briefs-did-not.md).** Trace one prediction through a comparison, a surprise and [the decision about briefs](../../reference/adr/092-write-briefs-are-optional-sidecars-named-by-a-validated-pointer.md). Distinguish the frozen protocol from the later choice of how to score two requests for clarification. That choice affects what we can conclude about reconstructed and one-line briefs. Check the record before assigning credit for individual steps.

**Completed example, option B: the review limit.** Use this instead of a second full case if the division of work is the point. The two fives below count different things.

- **Agents:** In the [paired comparison](../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md), fresh GPT-5.4 sessions reviewed twelve notes with and without a five-link limit. Four findings appeared only with fuller reading; a fifth difference also appeared on a capped repeat. [ADR 079](../../reference/adr/superseded/079-grounding-reviews-budget-sixteen-distinct-linked-artifacts.md) first raised the reading limit to sixteen. The trial did not test the eventual authoring rule.
- **People and policy:** The archived workshop records the operator’s concern as protecting reviewer attention rather than fitting the context window (`git show 2d29938fa:kb/work/review-attention-price/README.md`). [ADR 082](../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md) later removed the reading caps and limited distinct tracked sources left without verified quotations. [ADR 122](../../reference/adr/122-collections-set-the-unquoted-source-limit.md) explicitly credits the operator with choosing Notes and Articles at that time. The 27 August entry in that archived workshop credits the maintainer, Zbigniew Lukasiak, with proposing the shift from reviewers to writers. Earlier, the reviewer in job 8051 disclosed four unopened links. The working note from that session questioned the number five (`git show 5d07395e3`). It does not say who first raised the question or proposed the trial.
- **Program:** `validate_unquoted_sources` in `src/commonplace/lib/validation.py` enforces the applicable collection’s limit. It does not judge whether the evidence supports the claim. Five unquoted sources is a convention, not a measured optimum. Check the live contracts before naming today’s collections.

**Prospective example: [idea sourcing and triage](../targeted-rollouts/README.md#progressive-checks-promise-and-realized-quality).** Publish the question and present expectations without waiting for a conclusion. Give readers something specific to criticize:

- Where might a promising idea come from? A researcher’s intuition, a surprising observation or a connection an agent notices between existing explanations. Which deserves the next hour?
- A judge good at recognizing finished explanations might discard weak beginnings that would reward further work. Compare immediate selection with letting some ideas develop before choosing, for the same total effort. If early selection consistently buys as much useful progress, that counts against paying for delay in those settings.
- We usually see outcomes only for ideas we pursue. Continue a sample that would otherwise be rejected to look for missed opportunities. Do not equate rejection with refutation or retention with success.

These are candidate comparisons, not a settled design. The article can date and preserve its expectations so later readers can distinguish them from hindsight. Reserve **preregistered** for an actual protocol fixed before the relevant runs, with outcomes and interpretation rules specified. Keep protocols, results, deviations and subsequent revisions distinct. Do not promise a particular algorithm, launch date or result. The targeted rollouts workshop owns the evolving design.

**Parallel aim:** help researchers use the wiki on their own subjects. The [first downstream run](../first-downstream-run/README.md) records early feedback about complexity and the demands on the operator, not a completed comparison.

## Order of work

1. **Next: review the commission for the [new article](./research-program.md).** Its frontmatter names the short write brief. The examples above are working material, not a prescribed outline.
2. Develop and independently review the new article before asking the operator to adopt it. The prospective investigation can proceed separately.
3. Before cutting anything from the circulating essay, identify a suitable home for each conjecture and proposed investigation. Account for all four existing hypotheses: reducing prerequisites, affordable reuse and upkeep, adapting explanations, and improving investigative methods. Preserve their untested status. They need not be the only questions or determine the new article’s structure.
4. Only after the program article is in place, revisit the current essay and its commission with the operator. Move the formal research agenda out where it now has a better home; keep the reasoning the thought experiment needs. Connect the articles without making either required reading for the other. Preserve the circulating URL, byline, draft status and inbound anchors unless separately authorized.
5. Use the agreed program to orient ongoing investigations. Let the working plan change as results, failures and unexpected questions suggest new priorities. Check implications for the [landing page](../../index.md), declared frame and repository README separately.

**Workshop state.** The [earlier working copy](./draft.md) and its paired brief record the superseded single-article approach. Do not use them to commission either new draft. Preserve them together until any unique commitments have been accounted for. The live essay is the baseline for later edits. No outline, rewrite, publication or change to the declared frame is commissioned by this record.

**Close when** the operator has decided the disposition of both articles and the living plan, and those decisions have been carried through or explicitly handed off. Validate changed artifacts and check navigation before retiring the workshop and its index entry.

## Background, not current instructions

The [operator’s earlier direction](./discussion/operator-direction.md) and [discussion synthesis](./discussion/astra-3.md) explain the shift away from session length as the lead question. The subsequent decision to make *general knowledge work* the subject takes precedence over their proposed titles. The [closed exchange](./discussion/COORDINATION.md) and [original plan](./discussion/README.md) remain together for reference. The [compression and abstraction workshop](../compression-abstraction-and-explanation/README.md) covers the related theoretical investigation.
