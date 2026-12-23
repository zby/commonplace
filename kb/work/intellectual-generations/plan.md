# Plan: what this workshop still has to use

Working material, not an article. It collects what the earlier drafts and discussions left unfinished. Reorganize it as the work changes.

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
