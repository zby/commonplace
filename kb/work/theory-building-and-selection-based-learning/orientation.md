# How "theory building" is used outside the KB, December 2026

Collected 2026-12-15 by an agent from six web searches and seven fetched pages. X and forum archives were not searched directly; X material comes through search results and news reports. Items marked *summary* were seen only as a model-extracted summary of a page, not as page text.

## Three uses

### 1. Mathematics: theory building versus problem solving

- **Meaning.** Inventing definitions, choosing which objects are worth studying, and proposing the conjectures that organise a field. A LessWrong post of 12 December 2026 says mathematicians "build theories, defining the objects worth studying and working out how they relate to one another."
- **Trigger.** Levent Alpöge announced on 7 December 2026 that he and a colleague had proved the abc conjecture with heavy help from Claude, reportedly through one missing definition. Only statements were released. Daniel Litt: "It's just statements at present, no proofs". An OpenAI release of 24 November 2026 on tensor geometry is the other claimed case. Both are unverified.
- **Earlier consensus.** Reported AI results were existence results, counterexamples and constructions. Gowers (12 August 2026) says LLMs have an "edge" where success is "try-lots-of-things-till-you-get-lucky". A study reported as Jenne et al. (arXiv 2610.40382, not opened) found GPT models produced few definitions of their own on 200 conjectures.
- **No operational test.** Each source says a definition is judged in hindsight by its influence. The LessWrong post notes that Lean checks proofs and not definitions.
- **Dissent.** Jacob Tsimerman argues that theory building runs through problem solving, so the split is overstated.
- **Tao.** *Summary:* he warns that AI-friendly problem solving could "starve the slower, equally valuable work of theory-building", and a planned Laude "theory builder" project is mentioned as a goal. Treat the second item as a lead only.

### 2. Programming: Naur's "Programming as Theory Building"

The theory is the programmer's understanding and the code is its residue. The current complaint is that agents cannot retain a theory of a codebase across sessions and rebuild it each time. A skeptical position holds that an LLM cannot have a theory in this sense. The KB already has [a note on Naur](../../theory/naur-equates-machine-execution-with-formulated-criteria.md); it was not read for this orientation.

### 3. Empirical science: automated theory discovery

Systems such as AutoCog and auto-psych propose explanatory models, test them and revise them; their reported gains are the authors' own evaluations. A position paper (arXiv 2605.08956, abstract only) says agentic AI scientists need "a persistent, mutable epistemic state that carries beliefs and shifting objectives across an investigation".

## One result bearing on retained theory

In a multi-agent mathematics environment (arXiv 2608.23691), agents publish papers to an archive that "later agents can read, cite and extend". *Summary:* earlier papers contributed to 21 of 28 selected findings, and removing the archive "sharply reduced discovery performance" in the authors' ablation on one task with three seeds. The paper uses "theory-guided", not "theory building". This is a candidate for `cp-skill-ingest` if the workshop wants to cite it.

## Relation to the KB's term

| | Outside usage | KB's theory builder |
|---|---|---|
| What makes it theory building | The product: new concepts and definitions | The process: conjecture and criticism of stated theories |
| Test | Hindsight judgment of fertility | Four conditions on the system |
| Persistence | Named as the missing piece in uses 2 and 3 | A graded condition |

The KB's definition admits systems that the mathematical usage would not: a system that criticises and revises stated rules without inventing a concept meets the four conditions. A rewrite or a new use of the term would collide with the mathematical sense unless it says how the two differ. "Theory builder" has no entry in the vocabulary collision ledger.

## Sources

- https://www.lesswrong.com/posts/rWy7PogxomwyYnqHn/have-ais-built-new-mathematical-theories-have-humans
- https://gowers.wordpress.com/2026/08/12/what-sort-of-maths-are-llms-good-at/ (read to about a third)
- https://teorth.github.io/tao-web/ai-views.html (read to about a quarter)
- https://x.com/Jacob_Tsimerman/status/2051116022585770170 (search result only)
- https://theprimary.com/ai-tech/2026-12-13/ai-math-conjectures-original-definitions (secondary news)
- https://www.datacamp.com/blog/abc-and-vojta-conjectures-claudes-new-proof-claims (search result only)
- https://www.rawstory.com/number-theory/ (search result only)
- https://arxiv.org/abs/2608.16118 (first half read)
- https://arxiv.org/abs/2608.23691 (first fifth read)
- https://arxiv.org/abs/2605.08956 (abstract only)
- https://arxiv.org/abs/2606.26448 and https://arxiv.org/html/2606.26460 (search results only)
- https://www.seangoedecke.com/programming-with-ai-agents-as-theory-building (search result only)
- https://www.ratfactor.com/cards/naur-vs-llms (search result only)
