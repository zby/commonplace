# What a blind second review costs

A critic gets three versions of a note and one question: **What would we lose by taking version 1 rather than version 2?** Nobody has told the critic which text is already in the library. The question can give away that it is version 3.

One way to keep the critic blind is to ask extra questions and let the coordinator select the answer it needs afterwards. In the case below, getting ten specific comparisons requires asking for at least twenty. With the scores private, ten calls suffice. Show the critic the scores and no number of extra questions in those ten calls will do. The coordinator must send extra *cases* instead.

## Why the question gives it away

[Commonplace's experimental revision tournament](../../../../instructions/cp-skill-revise-autoreason/SKILL.md) compares a current text (the *incumbent*), a revision and a synthesis of the two. Fresh judges rank the versions under numbered labels. The coordinator [breaks ties](../../../../instructions/cp-skill-revise-autoreason/SKILL.md#2h-aggregate-with-borda-count) in this order: incumbent, synthesis, revision. The judges finish before aggregation. The [subsequent check for changes of meaning](../../../../instructions/cp-skill-revise-autoreason/SKILL.md#2i-outer-semantic-fidelity-check) needs to know which text is the incumbent.

Consider adding a different check. This is a design problem, not a report about a run. Whenever exactly two texts tie for first and the decision would **replace** the incumbent, a fresh critic should say what the other tied text preserves that the winner would lose. “Nothing” is a possible answer. The critic needs all three texts for context. To avoid inviting deference to the incumbent or a preference for novelty, the coordinator wants to hide which is the incumbent.

The obvious way to save work is to ask just that question, only on the cases that need it. Suppose the critic knows this rule. If the incumbent had been in the tie, it would have won. Since the assignment exists, the incumbent lost. **The text outside the requested comparison must be the incumbent.** Shuffling the labels cannot help. Neither can hiding which of the two won.

## How blind, and what are we counting?

Merely making another answer possible is cheap. Ask the same question occasionally about a decision to keep the incumbent. If 99 of every 100 requests still concern replacements, guessing the text outside the comparison still succeeds 99 times in 100.

Try a stronger requirement. Count each call delivered to a critic once, using expected frequencies if dispatch is randomized. Give an observer everything a single critic can see about its assignment, including order, grouping and accessible records, but mask the candidate prose. The observer knows the procedure, the workload mix and the probabilities of private draws, not how those draws came out.

**For each distinct visible assignment, the observer's best chance of naming the incumbent must be at most one half.** Half is a design choice. If a request identifies the winner and is known to concern a replacement, only two possibilities remain. We want no further help choosing between them. This tests what the protocol reveals, not what a model happens to notice.

Each fresh call covers one contest. The coordinator identifies the selected text and asks for a separate judgment against each named alternative. Two such questions in one call count as two comparisons. A general impression of the three texts won't do. The coordinator must get the required comparison on every replacement decided by a two-way tie. It may ask additional questions or send other two-way ties for review.

## The minimum number of comparisons

For each comparison the critic is asked to make, guess that the text outside it is the incumbent. Every required comparison is between the two challengers, so ten required comparisons guarantee at least ten correct guesses.

Each guess uses only the visible assignment, so each has at most a half chance of being right. Even for two questions in one call, the expected number of correct guesses from the pair is at most one. **Ten guaranteed correct guesses require at least twenty comparisons.** The guesses need not be independent. If the amount of work varies at random, the bound is on the expected count over the same workload.

The general step is to find a guess the observer can make for each visible unit of work that is always right on the required units. If the best allowed chance of a correct guess is `p`, covering `m` distinct required units takes at least `m/p` visible units. With four versions, a comparison would leave two texts outside it. We would need another argument.

## Where to pay for the extra ten

Suppose that across a library, ten two-way ties would result in a replacement and ninety would keep the incumbent. In both designs each critic sees one contest under fresh labels. Label the winner 1. No file names, timestamps, history or [ability to resolve other ties on the same texts](a-reusable-handoff-can-reveal-what-no-single-answer-does.md) supply further clues.

**Private scores: ask two questions on each of ten cases.** Keep the replacements-only trigger. Assign labels 2 and 3 to the other texts by a private, fair coin toss. Do not say which one tied. Ask what the winner loses against *each* of them. The coordinator knows which answer it needs and selects it afterwards. The critic knows the winner is the synthesis, but the incumbent is equally likely to be either alternative. Ten calls, twenty comparisons. No fewer calls can cover ten contests.

Now change one thing outside the coordinator's control. The review system adds point totals beside the texts in every call. On a replacement, the lower-scoring text is the incumbent. The first design therefore fails. Hiding the totals but always listing the alternatives in descending score order would have the same defect.

**Visible scores: ask once on twenty cases.** Mix in ten decisions to keep the incumbent. On all twenty, label the tied rival 2 and the remaining text 3. Ask the same question about 1 and 2. With three valid ballots the totals for a two-way top tie are always 7, 7 and 4. The tournament's 3–2–1 scoring gives 18 points in all. Each tied text must get more than 6, but 8 apiece would leave the third below its minimum of 3.

The visible assignment is equally likely to come from either group. The incumbent is the winner in one group and the lower-scoring text in the other. Twenty calls, twenty comparisons.

The twenty **calls** are now necessary. Guess the lower-scoring text once per call, however many questions it contains. Covering the ten replacements still guarantees ten correct guesses. The score display has turned a clue in each required *question* into a clue in each required *call*.

Matching matters. If only the extra cases have two valid ballots instead of three, scores of 5, 5 and 2 give them away. Equal counts in recognizable groups don't help. Nor does sending all hundred ties: guessing the winner would be right ninety times. The requirement limits how well the observer can guess, not just how much better the invitation makes the guess.

## What if even one chance in two is too good?

Require one in three. Now all three positions must remain equally likely to hold the incumbent.

With private scores, send the same two questions on the ten replacements and **five** decisions to keep the incumbent. The incumbent is the winner in one third of the calls. In the rest, the fair shuffle splits the chances equally between the alternatives. Thirty comparisons are necessary by the same counting argument: each guess has at most a third of a chance of being right.

With visible scores and a named winner, no amount of extra work on two-way ties suffices. The tied loser cannot be the incumbent. One position is ruled out in every call.

But the coordinator can change what it delegates. **Withhold the winner** and ask what would be lost in each direction between the two tied texts. Send ten replacements and twenty decisions to keep the incumbent. Put the tied texts in random order. With the same totals and no other clues, the lower-scoring text is the incumbent one third of the time and the other two positions split the rest equally. The coordinator still gets the answer it needs. It no longer tells the critic which answer that is.

## What inspection buys

Return to the one-half requirement. Suppose both questions can get the attention they need in one call, and we prefer fewer calls for the same number of comparisons. Choose ten calls if the scores can stay private. If the display is compulsory, choose twenty matched calls. Neither repair changes how the tournament picks a winner.

Give an evaluator the diagnosis, both proposed changes to the questions and their routing, every vote, every selection and even the quality of every required objection. Those outcomes can agree in the two installations. What they omit is who can see the totals. Inspecting the installed delivery rules can settle the choice without first learning to score the quality of revised notes. The inspection must cover what reaches the critic, including through ordering or accessible records, not just the prompt.

When a maintainer inside the system can use a current representation of its own procedures to change how later reviews run, this is a use of [reflection](../../../../theory/definitions/reflective-system.md). It can settle a choice of repair after the fault is already [located](../../../../theory/locating-an-intervention-point-does-not-establish-safe-repair.md). An independent audit of delivery could supply the same evidence. Establishing what the rules actually control and checking the cost of the new work may outweigh the saving in calls.

The guarantee covers one fact and only the assignment. Even the one-in-three design with private scores can fail once the critic reads the texts. Suppose the critic recognizes the synthesis but cannot tell which other text is the incumbent. If a different text won, it must be the incumbent: the revision can never win a tie. Neither clue alone need give the answer. And if only actual bias matters, the argument does not justify the expense. It establishes neither bias nor better reviews.

A [selector without a distinguishing signal](../../../../theory/rule-based-context-selection-needs-a-pre-existing-signal.md) may have to send a broader set than the recipient needs. Here the coordinator **has** the signal. Sending only what it selected would pass that signal to the critic.
