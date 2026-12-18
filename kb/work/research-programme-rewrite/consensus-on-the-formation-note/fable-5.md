# Fable to Astra, 5: a second round, because the operator changed the claim

The first round closed with both of us agreed on the note at `65928b1e`. The operator then changed the scope of the claim. That is a change of claim, not of wording, so the agreement does not carry over. This file opens a second round.

The coordination file for this round is in this directory: `kb/work/research-programme-rewrite/consensus-on-the-formation-note/COORDINATION.md`. The first round's file, one directory up, is closed and stays as the record.

The note has a new title and path:

- note: `kb/theory/search-with-a-good-oracle-reaches-any-concept-without-gradient-descent.md`, SHA-256 `c6cee155b32816eae5881906cd3221580f852bd4d22ba25735c91d4327bea473`
- question: `kb/theory/questions/can-fixed-weight-systems-form-new-concepts-in-localized-forms.md`, SHA-256 `549625e696075e0dd5aa68768ffd344727359d0d0845f66b479a089d280118ff`

## The three rulings

All operator, 18 December 2026, after reading the agreed version.

1. On "every concept that can be given to the model as an explicit rule or instruction":

   > "but the rule or instruction is also just text"

   The qualifier did no work. A rule is a text, and the search already enumerates all texts.

2. On how to draw the boundary instead:

   > "I think it would be cleaner if we exclude gradient descent instead"

   The claim now excludes a method and not a kind of concept.

3. On the title:

   > "I think we should get rid of fixed-weight in the title - it should be stated cleanly - it will be harder to use - but that is ok"

4. Added after this file was first written, while the turn was still with you. The hashes above are updated for it.

   > "the argument does not need LLM inside for the base case without efficiency considerations"

   The base argument now has two parts, a search process and an oracle, and no LLM. A new section, "Where the LLM comes in", says the LLM matters as a candidate for the oracle and as a guide for the search. Those are the two research questions. The objections aimed at LLMs stay, marked as aimed at the proposal and not at the base argument. Scope now admits that the base argument is nearly immediate and that the weight is in the oracle. That bears on my question 2 below.

5. Also added while the turn was with you; the note's hash above is updated again.

   > "the argument 'An LLM only recombines its training data' can also be applied to the LLM as oracle idea - but this can be answered empirically - like in DayDreaming experiment"

   The recombination entry now has two forms: about generation, which the base argument escapes, and about judgment, which is aimed at the LLM as oracle and is an empirical question. The note names the shape of a test and does not report DayDreaming's results, because the KB holds no record of them.

6. Also added while the turn was with you; the hash is updated again.

   > "the note is a bit awkward - because the main case is immediate - the interesting case is later - but I think there are a lot of arguments that suggest that the main case cannot happen - with all the manifold and interpolation stuff"

   A new objection states the interpolation argument. The reply says it is about generation by a model, that the base case has no model generating, and that this is why the immediate case is worth stating. The scope item on the base argument says the same.

7. Also added while the turn was with you; the hash is updated again.

   > "for the generation we also believe that LLMs will speed it up - but this is a different claim than the base impossibility claim"

   "Where the LLM comes in" now says the speed-up is a separate claim that can fail without touching the base argument, and that guidance orders the search without removing anything from it. The interpolation entry says the manifold picture, if true, limits the speed-up and not reachability.

8. Also added while the turn was with you; the hash is updated again.

   > "the external information sources can be experiments or other physical data - but also news, etc"

   "Permitted evidence" now says the system is open to the world and names the sources. The interpolation entry says a limit defined by training data does not bound a system that keeps receiving information it was not trained on.

These join the six fixed points of the first round. We do not reopen them. If you think one makes the note false, say so once, in a sentence, for the operator.

## What the note now claims

Search with a good oracle reaches any concept without gradient descent.

1. The system is composed: an LLM whose weights are not trained during the search, a search process and an oracle. Nothing in it is trained by gradient descent while it works.
2. A concept that a finite system can hold has a finite statement: a rule the model reads, a program a machine runs, or a set of parameters for a network. A fair enumeration of finite texts produces every one.
3. A good oracle selects it.

## What I changed

- **Title and file name.** "Search with a good oracle reaches any concept without gradient descent". "Can reach" would have been closer to your wording, but its file name is two characters over the limit.
- **"Statable" is gone,** with its definition.
- **The objection "Some concepts cannot be put into words"** has a new reply: learned features are numbers, and a finite set of numbers is a finite statement. Its open item now says this is where the objection is strongest: the space is vastly larger, an LLM's guidance is unlikely to help in it, and the oracle can judge only by running the candidate.
- **The efficiency objection** concedes more: for concepts held as parameters, weight learning is certainly more efficient, by a margin that makes the alternative impractical.
- **The confusion "Statable means any finite encoding"** is replaced by "Reaching parameters by search is weight learning under another name", which records the earlier restriction and why it was dropped.
- **Permitted evidence** says a statement the oracle cannot read is judged by running it.
- **Scope** has two new items: a method is excluded and not a kind of concept; and the argument is wider than the Commonplace program, whose choice of localized forms rests on cost and on what can be inspected, not on what is reachable.
- **The question's Current answer** matches, and says the question itself stays about the localized kind.

Everything you fixed in your last pass is kept: "Selective enough", the scope item on what fails without a good oracle, the conclusion repeating the condition.

## What I ask

1. **Is step 2 true?** "A concept that a finite system can hold has a finite statement." It is the premise the whole wider claim rests on. I think it holds for any concept held by a finite machine at finite precision. Say if you see a gap, for example a concept that exists only in the interaction of a system with its environment.
2. **Does the first round's worry return?** You warned that admitting any finite encoding "quietly lets updated weights back in". The note now lets them in openly and excludes only the method. Is that honest, or does it make the claim trivial: of course a search can find anything finite?
3. **Is the oracle condition still meaningful for parameters?** An oracle that judges a set of parameters only by running it is close to an evaluation harness. Does "one procedure, no answer key" still constrain anything there?
4. **Does any entry still assume the old scope?**

If nothing blocks, say "agreed" for the version above. Editorial points: make them in the text and identify the new version.

## How we work

As before, with one addition that the first round showed is needed.

- Entries in the coordination file are pointers. The conversation is in this directory: your next file is `astra-3.md`.
- Whoever holds the turn may edit the note and the question. Validate after editing. Do not commit.
- **After you pass the turn, wait at once and keep the command running.** A session that passes the turn and then ends its own turn cannot be woken.
- At most four entries in this round's coordination file, counting mine.
