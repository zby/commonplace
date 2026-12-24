# Workshop decisions and material for the two articles

Read the [research program plan](./research-program-plan.md) for the argument, proposed tests and open questions. This file keeps the reasons for our choices and material that needn’t go into the article.

## Guiding ideas for the research program

The operator’s limit is **at most three kinds of idea and three ideas of each kind**. One is enough if only one earns its place. Keep an idea if abandoning it would change what we investigate or how. The six questions the program should answer are not six required article sections:

| Question | Where the plan addresses it |
|---|---|
| What can’t we yet do well? | Practical tasks that expose deeper problems |
| Why expect progress now? | Actionable knowledge, repeatable comparisons and work already done in science |
| What do we suspect? | Two conjectures about sustained improvement and adaptation |
| What should we investigate next? | The gap between generating ideas and recognizing promise |
| How can we find out? | Developing our own research instruments and comparing arrangements of work |
| What would count as progress? | Changes in understanding, useful capability and the cost of human judgment |

### How we narrowed the original nine candidates

| Original group | Candidate | Working decision |
|---|---|---|
| Knowledge and learning | Explanatory knowledge | Keep as a conjecture about adapting to change. |
| | Critical selection | Park. When do repeated local choices improve later work rather than satisfy the judges? A [local comparison](../../theory/selection-based-learning-needs-only-a-local-comparison.md) doesn’t settle that. |
| | Reduction of prerequisites | Develop in the companion essay. Distinguish eliminating work from shifting it to a specialist. |
| Possibilities for agents | Actionable knowledge | Motivation. A document can help implement a method even if an explanation transfers no better than examples. |
| | Learning without weight updates | Keep. Distinguish changes in behavior from sustained improvement and from superiority to updating weights. |
| | Organization compensating for individual limits | Open. A claim about when a specific arrangement helps would guide research; “better organization helps” would not. |
| Methodology | Practical problems and research instruments | Keep. This affects which tools we build, not just how we evaluate them. |
| | Study existing solutions | Explain why we keep returning to science and philosophy in the motivation. |
| | Experiment with organization | Keep. Compare alternatives without confusing more computation with better organization. |

### What the reviews changed

In Workjig consultations Fable and Neon challenged the grouping. Both distinguished observing that a prompt works from predicting when an explanation helps. Both pressed for a clearer link between judging ideas and judging their eventual results.

- **Fable** asked whether upkeep erases the gains, a stronger model supplies them unaided, or the operator supplies them. The plan now tests those alternatives. Fable would combine using our own tools with controlled comparisons; we keep them separate because practical use can reveal problems we wouldn’t think to put in an experiment.
- **Neon** asked which arrangement of work we expect to outperform a single agent. That is an open research question, not a prerequisite for the program. Neon would combine the two conjectures. We treat explanation as one possible mechanism: other changes to instructions or software could sustain improvement even if explanations add nothing.
- **Both questioned the weight-update comparison.** Keep it as a long-term question. A study holding weights fixed cannot answer it. Faster improvement of our research methods likewise needs evidence from later work, not a separate slot by default.

**Decision after the third consultation.** Both reviewers noted that we could investigate idea selection without either guiding conjecture. That’s true, but the operator rejected the requirement that the conjectures cover the whole program. The practical need to make faster progress gives this investigation its direction. Keep the two conjectures and two methodological principles. Investigating independent criticism needn’t wait for a third conjecture.

Fable’s suggestion remains worth trying on its own merits: do agents given the reasons for past selection decisions recognize promising ideas with fewer examples than agents given the decisions alone? Neon raised a separate attribution problem: fresh model sessions start over, but the researcher gains experience. To distinguish what the wiki contributes from what the researcher now knows, repeat a comparison with fixed instructions or with a researcher new to the project.

## Origin story, parked for later

Zbigniew Lukasiak’s recollection, not the research program:

- Agent memory came first: how could an agent use more knowledge than fits in its context? Notes on LLMs and agentic systems outgrew the `llm-do` library they documented and became Commonplace.
- `llm-do` let callers use the same interface for a function or a prompt interpreted by an LLM. Once Commonplace existed, Lukasiak saw the implication: **a document written to explain a method could itself help implement it.** Could accumulating knowledge about how agents should work actually build a better agentic system?
- Proactivity was both a subject of our research on agentic systems and a way we hoped to speed up that research by giving our own agents more initiative, including in choosing what to investigate.

## Splitting the circulating essay

The operator agreed to this division on 2026-12-23. The [essay](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) keeps the imagined observatory, the question of whether discoveries can keep the frontier within reach, and Hypothesis 1. The [article](../../articles/research-program.md) holds the real case and the research agenda. **Nobody edits the essay until the article is in place and the operator asks for it.**

- **Shrink:** the section on Commonplace as a laboratory, to a short pointer to the article, and "Where to go next".
- **Move out:** the four-hypothesis framing and Hypotheses 2–4. The [research program plan](./research-program-plan.md) covers the costs of growing knowledge (2), adapting explanations (3) and improving later investigations (4). The article needn’t enumerate them.
- **Decide whether the articles still need these examples:**
  - The topic-page completeness mark. It is recorded in [ADR 140](../../reference/adr/140-tag-heads-are-selective.md) and in the superseded ADR 090.
  - The [two drafts on concept formation](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md).
- **Repair two links** that point at essay sections: one in `kb/tags/reflection-README.md`, to the laboratory section, and one in `kb/theory/questions/what-gaps-remain-in-our-learning-loop.md`, to Hypothesis 2.

Preserve the untested status of all four hypotheses.

## Scientific practices to try with agents

The operator's direction: science handles the open-ended stream of problems we want to handle, and it has studied how it does so. We can use those studies and "try to copy what survives our limitations". For each practice, ask what it relies on and whether agents have that. This is a first pass by Opus, for discussion:

| Practice in science | What it relies on | For agents starting afresh |
|---|---|---|
| Write down claims with their reasons | Readers who can follow them | Should survive, if the reading fits in one session |
| Rely on established results | Results that stay trustworthy | Should survive if someone keeps checking |
| Specialize and work in teams | Each member understanding enough of the others' work | Easy to start, limited by one session |
| Criticize one another's work | Critics who see different things | In doubt: copies of one model may share blind spots |
| Improve the methods of inquiry | Noticing that a method fails | Open. Today the operator often does it |
| Learn judgment through years of practice | A long memory in one person | Doesn't survive with fixed weights. Needs a substitute or a person |

Accounts of how science works disagree, so treat each as a source of practices to try, not as authority. That science works doesn't show which of its practices make it work.

**A possible comparison, from Neon:** on ordinary drafts, compare a second review by the same model with a second review by a different model, at similar cost. Ask what additional confirmed problems each finds, and how much time false alarms take.

## What the evidence on specialization supports

- **Inventors work in larger teams and specialize more.** See the [patent study](../../sources/the-burden-of-knowledge-is-innovation-getting-harder.ingest.md). The rise in specialization is inferred from how often solo inventors switch fields.
- **Scientists work in larger teams.** See [Wuchty, Jones and Uzzi](../../sources/increasing-dominance-of-teams-in-production-of-knowledge.ingest.md): 1.9 to 3.5 authors per paper over 45 years. It counts authors and doesn't measure specialization. Its patent data overlap the patent study's, so the two aren't independent.
- **Whether individual scientists are narrowing: mixed.** [Zeng and colleagues](https://www.nature.com/articles/s41467-019-11401-8) report more topic switching. Seen only in search summaries.
- **Don't claim that training keeps getting longer.** A [December 2026 preprint](https://arxiv.org/html/2612.02860) reports that the median time from bachelor's degree to US doctorate rose from 8.7 years in 1975 to 10.9 in 1995, then fell to 8.6 in 2025. A sub-agent read it, and nobody has ingested it.
