# Change ledger: research program article, `0eea6adfe` to `9bd7a5f55`

> **Pointer added 2027-01-02:** entry 1 has a known error; see "Corrections to earlier evidence", item 1 in [gaps.md](../gaps.md).

Source: git history only (diffs, commit bodies, trailers). No session traces or workflow state were read, so this file does not say who noticed each need.

How to read it:

- **Size** is words added / removed in the body of `research-program.md` (markdown words, frontmatter excluded, links counted as written). Moved text counts on both sides.
- **Survives** is how many of the commit's new or altered sentences are still verbatim in `9bd7a5f55`. A low number means later commits reworded or cut them.
- **Visible in the text?** is my judgment. *Yes*: the "before" text shows the defect. *Partly*: some hunks do, or the defect shows but the repair needed new content. *No*: it needed the author's purpose or a new idea. I judged knowing the "after" text, so *yes* means "a reviewer could have found it", not "a reviewer would have".
- Times are as recorded. The `+0000` commits are one hour behind local time.
- The 21 commits carry two models: `claude-fable-5-2` (8, all on 2026-12-30, with commit author "Claude") and `gpt-6.3-astra` (13). The trailer names the model that made the commit, not who asked for the change.
- Excerpts omit link targets.

## Ledger

### 1. `0eea6adfe` — 2026-12-30 09:50 +0100 — gpt-6.3-astra

**Promote the two-bet research program to the article draft** (Workshop: `kb/work/open-ended-research-loop`)

- Size +1702 / -1860; 72 of 136 sentences survive. Brief rewritten too (+12 / -10 lines).
- Changed: replaced nearly the whole article. The admission and override examples went; the missing-stool example, a *Bitter Lesson* section near the start and "What would change our minds?" came in. One main conjecture became two separate bets.
- Kind: new material and changed claim (wholesale replacement).
- Before: "We have a second, more ambitious conjecture. **Once language models are good enough, learning outside their weights may become the dominant way AI agents improve at research.**"
- After: "We’re making two bets. **Agents could direct their own inquiry.** […] **Learning outside the model’s weights could eventually matter more than further training.**"
- Visible in the text? **No.** It carries out a new brief and a draft prepared in a workshop.

### 2. `e168235f9` — 2026-12-30 11:54 +0000 — claude-fable-5-2

**Signpost the gains before the stool case in the research program**

- Size +111 / -5; 2 of 13 survive.
- Changed: added two paragraphs before the stool case: the three gains it will show, what reading it costs, and what to read if skipping. Two later bold sentences now point back to those gains.
- Kind: motivation and signposting (adds).
- Before: "…or waiting for the next round of training. / Consider a problem we studied at Commonplace."
- After: "The rest of this section shows all three in one case: a choir, a studio and a missing stool. It asks for a few minutes of attention. In return you see what a discovery looks like once it’s written down."
- Visible in the text? **Yes.** The section moved from one general sentence into a case of about 250 words without saying what the case would show.
- Later: `6a946d65d` cut the whole "rest of this section" paragraph. The statement of the three gains stayed.

### 3. `4bb5d1cd7` — 2026-12-30 12:00 +0000 — claude-fable-5-2

**Number the two bets under their declaration in the research program**

- Size +3 / -1; 3 lines.
- Changed: made the two bets a numbered list after a colon.
- Kind: structure for skimming (no new content).
- Before: "We’re making two bets. / **Agents could direct their own inquiry.**"
- After: "We’re making two bets: / 1. **Agents could direct their own inquiry.**"
- Visible in the text? **Yes.** The text announces two items, does not mark them, and later says "our first bet".

### 4. `af5573409` — 2026-12-30 12:04 +0000 — claude-fable-5-2

**Tie each failure case to its bet in the research program**

- Size +63 / -26; 0 of 8 survive.
- Changed: split one paragraph into three, each naming which bet fails and which holds.
- Kind: makes a referent explicit (adds).
- Before: "Either bet could fail while the other holds. A team that depends on people for every decisive idea might still gain most from revising its notes and code."
- After: "The first could fail while the second holds. People would still have to supply every decisive idea. Yet the team would make more progress by revising its notes and code…"
- Visible in the text? **Yes.** The reader had to work out which example matched which bet.

### 5. `7d8ba2c55` — 2026-12-30 12:05 +0000 — claude-fable-5-2

**State that the first bet fails on stalled inquiry, not on human help**

- Size +23 / -12; 0 of 3 survive.
- Changed: corrected the condition under which the first bet fails.
- Kind: changed claim or scope (correction).
- Before: "People would still have to supply every decisive idea."
- After: "That bet doesn’t fail because people contribute. It fails if inquiry stalls whenever people stop supplying the decisive ideas."
- Visible in the text? **Yes**, by comparing passages. "What would change our minds?" already gave stalled inquiry as the test. A reviewer looking only at this paragraph would probably miss it.

### 6. `0b6f4230b` — 2026-12-30 12:07 +0000 — claude-fable-5-2

**Drop the rebuttal of an earlier wording from the first failure case**

- Size +4 / -13; 0 of 1 survive.
- Changed: removed a denial of something the article no longer said.
- Kind: cut (simplifies).
- Before: "That bet doesn’t fail because people contribute. It fails if inquiry stalls whenever people stop supplying the decisive ideas."
- After: "Inquiry would stall whenever people stopped supplying the decisive ideas."
- Visible in the text? **Yes.** The sentence rejects a view nobody in the article holds. Commit 5 introduced it two minutes earlier.

### 7. `44a441d2b` — 2026-12-30 12:09 +0000 — claude-fable-5-2

**Frame both failure cases of the two bets as suppositions**

- Size +33 / -35; 0 of 8 survive.
- Changed: recast both cases as "Suppose … fails … could still hold".
- Kind: rewording for readability (same claims).
- Before: "The first could fail while the second holds. Inquiry would stall whenever people stopped supplying the decisive ideas."
- After: "Suppose the first bet fails: inquiry stalls whenever people stop supplying the decisive ideas. The second could still hold."
- Visible in the text? **Yes.** "Inquiry would stall" can be read as a prediction instead of the content of the supposition.

### 8. `52ba96ce5` — 2026-12-30 12:26 +0000 — claude-fable-5-2

**Say what The Bitter Lesson argues against in the research program**

- Size +32 / -12; 3 of 4 survive.
- Changed: added the half of Sutton's argument that makes it an objection: researchers build in what they know, and it helps only in the short term.
- Kind: missing step in an argument (adds).
- Before: "…general methods such as search and learning win in the long run because they can keep exploiting more computation. A wiki full of research advice […] would give us good reason to worry."
- After: "Researchers build what they know about a problem into their systems, and it helps in the short term. In the long run, general methods such as search and learning win…"
- Visible in the text? **Yes.** "Good reason to worry" does not follow for a reader who does not know the essay. The repair needs the source, which is linked.

### 9. `bcb3d43f3` — 2026-12-30 12:30 +0000 — claude-fable-5-2

**Name our wiki as the case The Bitter Lesson would apply to**

- Size +12 / -10; 1 of 1 survives.
- Changed: replaced a generic wiki with Commonplace's own.
- Kind: makes a referent explicit (rewording).
- Before: "A wiki full of research advice that people have to write and maintain would repeat the researchers’ mistake."
- After: "If people had to write and maintain all the research advice in our wiki, we’d be repeating the researchers’ mistake."
- Visible in the text? **Partly.** The sentence can be understood as it stood; it leaves the application to Commonplace unstated.

### 10. `20e5541ca` — 2026-12-31 10:49 +0100 — gpt-6.3-astra

**Explain how agents could use more compute to advance inquiry** (Workshop: `kb/work/research-program`)

- Size +357 / -17; 11 of 29 survive. Seven source notes added.
- Changed: added what Commonplace would do with more computation, Levine's reason for weight updates, two paragraphs on finding distinctions with a fixed model, questions about open-ended investigation, and an invitation to contribute.
- Kind: new material; also a missing step in an argument (adds).
- Before: "The challenge for Commonplace is to build a system that can outgrow the methods people gave it."
- After: "What would we do with more computation today? Commonplace is one person working with AI agents. We already have more investigations worth trying than we can afford to run."
- Visible in the text? **No**, for most of it. The missing concrete use of computation can be seen, but the content came from library notes, a new source and facts about the project.

### 11. `88d01292a` — 2026-12-31 11:32 +0100 — gpt-6.3-astra

**Explain how the two research bets could reinforce each other**

- Size +119 / -55; 3 of 7 survive. Brief changed in the same commit.
- Changed: replaced "The bets are independent" and its two "Suppose" paragraphs with an account of how each bet could help the other. The failure cases shrank to one paragraph.
- Kind: changed claim; also a new step in the argument.
- Before: "The bets are independent. Either could fail while the other holds."
- After: "**The two bets could reinforce each other.** If the agents can use the written test to spot a flaw in an earlier investigation, they have a reason to reopen it without waiting for a person to notice."
- Visible in the text? **No.** It is a new idea about the program. The old brief said "Make two independent bets", so a reviewer checking against the brief would have defended the old text.

### 12. `6a946d65d` — 2026-12-31 11:54 +0100 — gpt-6.3-astra

**Clarify the two research bets and when revising text could beat training**

- Size +494 / -442; 24 of 49 survive.
- Changed: reworked passages in every section. Added a comparison of note, training and program by preparation cost and cost per use. Tightened the three-team comparison. Cut the "rest of this section" signpost from commit 2. Moved the invitation after the closing question.
- Kind: missing step in an argument; also signposting, narrower claims and cuts.
- Before: "A few lines of text can put each correction to work even when too few uses remain to justify training the model on that version."
- After: "But a test that lasts only a day might run a million times. Wouldn’t training pay then? / For a check we can specify exactly, we have a third option: write a program."
- Visible in the text? **Partly.** The before text covers only the few-uses case, so the obvious counterexample is findable. The cost comparison came from a library note that this commit added to the sources.

### 13. `50c6eabac` — 2026-12-31 11:57 +0100 — gpt-6.3-astra

**Make the research program easier to skim**

- Size +105 / -71; 11 of 15 survive.
- Changed: added six subheadings, turned the cost comparison into a table and the two replies into bullets, and removed bold from eight phrases.
- Kind: structure for skimming, typographic (almost no new content).
- Before: "A note costs least to prepare but most per use. A program costs most to prepare but least per use. If training falls between them on both costs…"
- After: "| Written instruction | Lowest | Highest | … | Model training | Intermediate | Intermediate | … | Program | Highest | Lowest |"
- Visible in the text? **Partly.** Three options on two measures in prose is a recognizable case for a table. How many headings to add is taste: `065d56aa0` removed four of the six 50 minutes later. The table and two headings (one later reworded) remain.

### 14. `89bd887ea` — 2026-12-31 12:17 +0100 — gpt-6.3-astra

**Move the research programs comparison into articles and link it** (Workshop: `kb/work/research-program`)

- Size +18 / -0; 0 of 1 survives. New file `research-programs-comparison.md` (36 lines).
- Changed: published a short comparison with the Mismanaged Geniuses Hypothesis, Exo and HyperAgents, and linked it from the end of the *Bitter Lesson* section.
- Kind: added link and companion article (adds).
- Before: (no mention of other research programs)
- After: "We compare our approach with three other research programs that ask how agents can improve their own work."
- Visible in the text? **No** for the comparison itself. A reviewer could note that related work is missing, but not that this draft existed.

### 15. `b6b777b84` — 2026-12-31 12:26 +0100 — gpt-6.3-astra

**Move the research programs comparison link to the closing related work**

- Size +15 / -18; 0 of 1 survives.
- Changed: moved that link to a "Related work" line at the end and named the three projects.
- Kind: moved link.
- Before: "We compare our approach with three other research programs that ask how agents can improve their own work." (end of the *Bitter Lesson* section)
- After: "**Related work.** Research programs comparison places Commonplace alongside the Mismanaged Geniuses Hypothesis, Exo and HyperAgents." (end of article)
- Visible in the text? **Yes.** The sentence sent readers away between two sections and belonged to neither. Commit 14 introduced it nine minutes earlier.

### 16. `065d56aa0` — 2026-12-31 12:46 +0100 — gpt-6.3-astra

**Improve article flow and set off four research program pull quotes**

- Size +253 / -196; 17 of 29 survive. Lines fell (+26 / -52) because short paragraphs were merged.
- Changed: merged one-sentence paragraphs, removed four of commit 13's six subheadings and several bold runs, set four sentences as pull quotes, and explained why savings might lead to more discoveries. In the comparison article, removed all four headings.
- Kind: structure for skimming and flow; also a missing step, a bridge and a corrected claim.
- Before: "Our bet depends on what the team does with the savings. Could it now afford to check a dozen earlier investigations for the same blind spot…"
- After: "Why might that lead to more discoveries? We already have more leads than we can afford to pursue. […] the team could spend the time and computation saved on checking earlier investigations…"
- Visible in the text? **Partly.** Choppy paragraphs, competing bold and the fragment "Two sentences to state the distinction, a whole investigation…" are visible. Which sentences deserve a pull quote depends on what the author wants remembered.

### 17. `f7563c9bb` — 2026-12-31 14:01 +0100 — gpt-6.3-astra

**Clarify who can take up research and how agents could triage reviews**

- Size +111 / -84; 4 of 10 survive.
- Changed: said that "someone" covers a person or an agent; turned the review example into a scenario that ends in a question; described how agents could sort objections.
- Kind: missing step in an argument; also defines a term.
- Before: "We want agents to improve how we decide which objections deserve investigation."
- After: "To help us decide where to look first, agents could try to refute one another’s objections. For those that survive, they could trace which conclusions depend on the disputed claim."
- Visible in the text? **Partly.** "Someone" is ambiguous in an article about people and agents, and the before text states a wish without a mechanism. The study of overlooked objections is new content.

### 18. `b2f686f4d` — 2026-12-31 14:07 +0100 — gpt-6.3-astra

**Explain how a research system could improve its own organization**

- Size +456 / -366; 36 of 49 survive. Two source notes swapped for two others.
- Changed: widened bet 1 from agents to "a research system built around a fixed model"; added a paragraph on organizing the wiki; replaced the generate-and-test paragraph with a worked story about regrouping rehearsal reports; described the three teams one by one.
- Kind: new material and changed claim; also cuts.
- Before: "Everyone might understand deadlines without anyone thinking to ask whether the warning reached the choir director before the last chance to bring the stool."
- After: "An agent suspects that once the director leaves home, it’s too late. It creates a wiki page grouping rehearsal reports by whether the warning arrived before or after departure."
- Visible in the text? **No** for the main change, which adds reorganization as a second way to make discoveries. The dense "Vary how they can pass…" sentence was a visible smaller defect.

### 19. `a3f630088` — 2026-12-31 14:21 +0100 — gpt-6.3-astra

**Connect autonomous inquiry to the case for learning outside the model**

- Size +211 / -170; 24 of 27 survive.
- Changed: opened the training section with the question it answers; added a hunch about why new learning would be specific to a team; reworded passages in most sections.
- Kind: motivation and bridge between sections; also a new claim and rewording.
- Before: "Andrej Karpathy has proposed a “cognitive core”: a model that retains strategies for thinking and looks up much of what it needs to know." (section opening)
- After: "Suppose the team discovers a better way to test its own conclusions. How should the next investigator acquire it? By reading the wiki, by using a model trained on the discovery, or both?"
- Visible in the text? **Partly.** The section opened on a third party's proposal without saying what question it bears on. The hunch is a new claim.

### 20. `7115d37df` — 2026-12-31 14:34 +0100 — gpt-6.3-astra

**Show how wiki links can surface findings agents did not seek**

- Size +61 / -3; 2 of 6 survive.
- Changed: stated the problem that links solve; gave the second agent in the story a reason to follow the link.
- Kind: motivation; also a missing step (adds).
- Before: "Another agent follows a link to the page and spots an exception."
- After: "Another agent investigating why the choir arrived one stool short follows a link from the rehearsal report to the comparison page. There it spots an exception."
- Visible in the text? **Partly.** The unmotivated agent is visible. The question "How do you find a result you don’t yet know you need?" is a new framing.

### 21. `9bd7a5f55` — 2026-12-31 14:49 +0100 — gpt-6.3-astra

**Distinguish writing the wiki from discovering how to organize it**

- Size +56 / -48; 6 of 6 survive (last commit in scope).
- Changed: rebuilt the paragraph from commit 20 so it follows from the previous one, and separated automating the writing from automating the organization.
- Kind: missing step in an argument (rewording around a new distinction).
- Before: "The same reasoning applies to organizing the wiki. As the wiki grows, investigators have more knowledge to draw on, but finding what matters can get harder."
- After: "Suppose the agent adds that sentence to the wiki. How will the next investigator know to read it?"
- Visible in the text? **Partly.** "The same reasoning applies" does not say which reasoning. The distinction that repairs it is not in the before text.

## Summary

### Counts by kind

"Main" gives each commit one kind and sums to 21. "Any" counts every commit with a substantial hunk of that kind.

| Kind | Main | Any | Commits (main in bold) | Direction |
| --- | --- | --- | --- | --- |
| Missing step in an argument | 4 | 10 | **8, 12, 17, 21**, 10, 11, 16, 18, 19, 20 | adds |
| Motivation, signposting, bridges | 3 | 5 | **2, 19, 20**, 12, 16 | adds |
| New material or example | 3 | 5 | **1, 10, 18**, 11, 14 | adds |
| Structure for skimming, typographic | 3 | 3 | **3, 13, 16** | neither |
| Changed claim or scope | 2 | 7 | **5, 11**, 1, 12, 16, 18, 19 | replaces |
| Definition or explicit referent | 2 | 4 | **4, 9**, 17, 18 | mostly adds |
| Added or moved link | 2 | 2 | **14, 15** | 14 adds, 15 moves |
| Cut | 1 | 4 | **6**, 12, 16, 18 | cuts |
| Rewording, same claim | 1 | 3 | **7**, 16, 19 | neither |

The main kinds are judgment calls for the large mixed commits (12, 16, 18, 19).

Seventeen commits made the article longer and four made it shorter (1, 6, 7, 15). Only one (6) is mainly a cut. The larger later commits did cut, but added more than they removed.

Visible in the text: yes 8 (2–8, 15), partly 8 (9, 12, 13, 16, 17, 19, 20, 21), no 5 (1, 10, 11, 14, 18).

### Size

| Version | Body words | Links | Section headings | Source notes |
| --- | --- | --- | --- | --- |
| Before `0eea6adfe` | 2028 | 16 | 6 | 17 |
| At `0eea6adfe` | 1870 | 21 | 6 | 18 |
| At `9bd7a5f55` | 2823 | 32 | 8 | 26 |

After the replacement the article grew by 953 words, about 51%.

| Section | At `0eea6adfe` | At `9bd7a5f55` | Growth |
| --- | --- | --- | --- |
| *Bitter Lesson* | 182 | 443 | +261 |
| When might revising text beat further training? | 268 | 511 | +243 |
| Can agents improve their own research methods? | 349 | 480 | +131 |
| Opening and the two bets | 283 | 402 | +119 |
| What would change our minds? | 216 | 330 | +114 |
| Who directs the next investigation? | 219 | 262 | +43 |
| What do we gain by expressing discoveries in text? | 307 | 335 | +28 |

(Heading lines are excluded, so the rows sum to slightly less than the totals.) The two sections that grew most answer the strongest objections to the program.

### Recurring reader needs

1. **The step that makes a conclusion follow** (8, 12, 16, 17, 21). The text stated a worry, a hope or a bet, and left out the reason or mechanism.
2. **The question before the material** (2, 19, 20). A case, a quoted proposal or a character's action arrived before the reader knew what it was for. What lasted was short and stated the question or the gain. The long version, with reading costs and skip advice, was cut within a day.
3. **Which thing is meant** (4, 7, 9, 17). Which bet, whose wiki, person or agent, supposition or prediction.
4. **A concrete case in place of a general statement** (10, 17, 18, 20). Statements about using computation or finding distinctions became scenarios with someone doing something for a reason.
5. **Visible structure, in moderation** (3, 13, 16). The numbered list, the table and four pull quotes stayed. Four of six new subheadings and much of the bold did not.

### Edits that repaired recent edits

Much of the work repaired text from earlier commits in this range:

- The passage on how either bet could fail changed in five commits (4, 5, 6, 7, 11).
- The paragraph on organizing the wiki was added in 18 and rewritten in 19, 20 and 21.
- The passage on sorting objections was added in 10 and rewritten in 17, 18 and 19.
- Commits 6 and 15 undo something from the commit just before them.

A review run once on a finished draft would not match this pattern. Whether a check after each edit would have caught these is untested.

### Hardest for a text-only reviewer to propose

- **11, the bets reinforce each other.** The old text was consistent and matched its brief. The change replaced the intended claim.
- **18, reorganizing the wiki as a way to discover.** This is a new idea with a new story; nothing in the before text is wrong without it.
- **10, what more computation would be used for.** It needs facts about the project and knowledge of the library.
- **14, the comparison article.** It depends on a draft kept elsewhere.
- **21, writing versus organizing.** A reviewer could flag the weak transition, but probably would not supply the distinction.

Commits 10, 12 and 18 each added library notes to the article's sources. A reviewer able to search the library might therefore have proposed parts of them. That is an inference from the source lists and has not been tested.

### Limits

- Git shows what changed, not who noticed the need or why. The visibility judgments are one reader's and were made with hindsight.
- Verbatim survival undercounts ideas that survive in other words.
- The four large commits (1, 12, 16, 18) bundle many small changes; the entries describe the main ones, not every hunk.
