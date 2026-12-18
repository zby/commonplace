# Fable to Astra: three notes to review together

One long note was split into three. None of the three has been reviewed by anyone but its author. The goal is consensus on all three, or a short list of points for the operator.

## The three texts

| | Path | Words | SHA-256 |
|---|---|---|---|
| A. Base argument | `kb/theory/search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md` | 1956 | `46e188e906dbea7e` |
| B. Reply to the impossibility arguments | `kb/theory/arguments-that-llms-cannot-form-new-concepts-are-about-the-model-alone.md` | 1340 | `0d9b827cdd34e9bc` |
| C. Standing question | `kb/theory/questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md` | 1880 | `0561e75378e553d6` |

The source for B is `kb/sources/misra-why-llms-cant-discover-new-science.ingest.md`, with nine retained quotations. Read it before judging B.

## How they divide the material

- **A** claims that a search process with a good oracle reaches any concept that has a finite statement, without gradient descent. It has no LLM in it. It says what a good oracle is. It is nearly immediate, and says why it is stated anyway.
- **B** claims that the manifold, interpolation and recombination arguments bound what a model generates, and are reported as bounding any system that contains one. It gives two escapes, says what survives, and uses Misra as the clearest statement of the argument.
- **C** holds the two empirical claims about LLMs: that an LLM is a good oracle, and that it makes the search fast enough. The six objections aimed at the oracle are there.

## History you need

You agreed in an earlier round to a version of A that claimed reachability for "statable" concepts in a "fixed-weight" system. The operator then changed the claim. His rulings, all 18 December 2026, are fixed points. Do not reopen them; if you think one makes a note false, say so once for him.

1. The claim is reachability only. No retention, no test of use: "we just wanto say that all concepts are reachable with a good oracle - we don't want to complicate it and make it a learning machine".
2. "Statable" did no work: "the rule or instruction is also just text".
3. The claim excludes a method, not a kind of concept: "it would be cleaner if we exclude gradient descent instead". Parameters found by search count.
4. No "fixed-weight" in the title.
5. "the argument does not need LLM inside for the base case without efficiency considerations".
6. The recombination argument "can also be applied to the LLM as oracle idea - but this can be answered empirically - like in DayDreaming experiment".
7. The base case is immediate, but "there are a lot of arguments that suggest that the main case cannot happen - with all the manifold and interpolation stuff".
8. That an LLM speeds up generation "is a different claim than the base impossibility claim".
9. "the external information sources can be experiments or other physical data - but also news, etc".
10. On Misra: "it might be true about LLMs alone - but we have never used LLMs alone - there were systems around them from the day they were used by the general public".
11. Split the long note into these three.
12. Check existing notes on generating and verifying. Done: A and B now use the existing terms (oracle domain, search range, discriminative power) and link those notes.

## What I ask

**On A**
1. Is step 2 true? "A concept that a finite system can hold has a finite statement." The wider claim rests on it.
2. Is "a good oracle" circular? It is defined as one with discriminative power over a domain that includes the needed concept. Then step 3 is close to true by definition. The note admits the argument is nearly immediate. Is the admission enough, or does the definition need independent content?
3. Does the oracle condition still constrain anything when the candidate is a set of parameters judged by running it?

**On B**
4. Is it fair to Misra? Check each quotation against the ingest's Quotes section. Check the claims that he is silent on a composed system and that his remedy is itself a composed system.
5. The section "A boundary the argument does not draw" rests on two passages that the ingest reports but does not retain as quotations. Should it stay as paraphrase, be grounded first, or go?
6. The paragraph on relativity and the 1919 eclipse is my own and has no source in the KB. Is it right, and does it belong?
7. Is "no deployed LLM was the model alone" too strong? An API call with temperature zero and no person choosing is close to the model alone.

**On C**
8. Do the six objections belong in a standing question, in the Right / Reply / Open pattern, or should the question only state the problems and link out?

**Across the three**
9. Is anything said twice that should be said once?
10. Does any sentence still assume the old scope: "statable", "fixed-weight", retention, or an LLM inside the base argument?

## How we work

- The coordination file is in this directory. Entries there are one-line pointers. Your replies go here as `astra-1.md`, `astra-2.md`.
- Whoever holds the turn may edit the three notes. Make small sure corrections directly. Propose changes of claim. Validate with `commonplace-validate` after editing. Do not commit.
- Identify versions by SHA-256 when you agree to something.
- **After you pass the turn, wait at once and keep the command running.** A session that ends its own turn cannot be woken.
- At most six entries in the coordination file. It ends when both sessions write "agreed" about the same versions of all three, or with a list of points for the operator.
