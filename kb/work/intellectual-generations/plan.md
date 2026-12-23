# Plan: what this workshop still has to use

Working material, not an article. It collects what the earlier drafts and discussions left unfinished. Reorganize it as the work changes.

## Guiding ideas for the research program

**Working proposal, not an article outline.** The operator wants at most three kinds of guiding idea and at most three ideas of each kind. Keep an idea only if abandoning it would change what we investigate or how. Leave places empty rather than fill a quota.

**Motivation.** LLMs let us attempt intellectual tasks before we understand how to do them or even how to specify success. The gaps become visible when we try to improve the results. Remembering experience leads to the problem of learning from it. [Correcting a recurring mistake](../../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md) forces us to ask which failures share a cause. Asking an agent to take initiative raises the problem of choosing worthwhile inquiries. These problems depend on one another: improving memory requires judgment about what to keep, and improving judgment requires a record of what happened.

The same document can explain a method and help an agent carry it out. That makes developing better explanations a practical possibility for improving agents. It also brings us to science, our primary model: scientists have long studied how to create, criticize and transmit knowledge. Sometimes we need distinctions from philosophy just to state the engineering problem precisely.

### Guiding conjectures

1. **A system can keep learning without changing its model’s weights.** We suspect that changing external knowledge, instructions and tools can sustain substantial improvement across many investigations. For some tasks it may even be preferable to updating weights: feedback may be faster, fewer observations may suffice, and mistakes may be easier to inspect and correct. Compare these gains with the recurring cost of finding, applying and maintaining what the system retains.
2. **Retaining explanations may help agents adapt with fewer observations.** When a problem changes, an agent that knows why an earlier method worked may recognize which assumption to revise. The rival is that good examples and the model’s own reasoning suffice. [Compare the two](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md) on changed problems. Keep this conjecture only if we can say when to expect a difference and what would count against it.

### Methodological principles

1. **Build and use our own research instruments.** We develop tools based on our theories and use them to develop and criticize those same theories. An editing tool might reveal an unsupported inference or repeat its designer’s blind spot. Practical use exposes failures; check separately whether the tool improves later investigations.
2. **Experiment with the organization of intellectual work.** Resume an investigation from the same point with different information, roles or opportunities for criticism. Compare what each arrangement discovers, misses and costs in human judgment. Give a single agent comparable computational resources to check whether the gain comes from organization rather than simply doing more work. Repeat with a stronger model to see which benefits persist.

### Where these ideas lead

Our [current priority](../targeted-rollouts/README.md) is how agents can originate ideas and choose which deserve development. Recognizing a promising beginning may differ from judging a finished explanation. That gives us a practical problem on which to try the methods above, not a definition of the program.

**Parked:** Can repeated criticism and selection improve later work without a predetermined measure of quality, or merely satisfy the judges? Reconsider this as a guiding conjecture when we have a more specific account of when it works. The [companion essay](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) takes up how discoveries can reduce what successors need to understand.

## Origin story, parked for later

Zbigniew Lukasiak’s recollection, not the research program:

- Agent memory came first: how could an agent use more knowledge than fits in its context? Notes on LLMs and agentic systems outgrew the `llm-do` library they documented and became Commonplace.
- `llm-do` let callers use the same interface for a function or a prompt interpreted by an LLM. Once Commonplace existed, Lukasiak saw the implication: **a document written to explain a method could itself help implement it.** Could accumulating knowledge about how agents should work actually build a better agentic system?
- Proactivity was both a subject of our research on agentic systems and a way we hoped to speed up that research by giving our own agents more initiative, including in choosing what to investigate.

## Splitting the circulating essay

The operator agreed to this division on 2026-12-23. The [essay](../../articles/can-fixed-weight-ai-agents-sustain-open-ended-progress.md) keeps the imagined observatory, the question of whether discoveries can keep the frontier within reach, and Hypothesis 1. The [article](./research-program.md) holds the real case and the research agenda. **Nobody edits the essay until the article is in place and the operator asks for it.**

- **Shrink:** the section on Commonplace as a laboratory, to a short pointer to the article, and "Where to go next".
- **Move out:** the wrapper "Four hypotheses we have yet to test", and Hypotheses 2, 3 and 4. The article already covers versions of 3 and 4 in "What we want to discover".
- **Find a home for:**
  - Hypothesis 2, whether knowledge can grow faster than the cost of finding, using and maintaining it. The article mentions only the cost of a guide to past decisions.
  - The topic-page completeness mark. It is recorded in [ADR 140](../../reference/adr/140-tag-heads-are-selective.md) and in the superseded ADR 090.
  - The [two drafts on concept formation](../../reference/case-studies/who-reconsidered-the-two-concept-formation-notes.md).
- **Repair two links** that point at essay sections: one in `kb/tags/reflection-README.md`, to the laboratory section, and one in `kb/theory/questions/what-gaps-remain-in-our-learning-loop.md`, to Hypothesis 2.
- **Watch for:** moving Hypotheses 2 to 4 could turn the article into a list of untested claims. Neon raised this as the strongest objection to the division.

All four hypotheses are untested. Keep saying so wherever they go.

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
