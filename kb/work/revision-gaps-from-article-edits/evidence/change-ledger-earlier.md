# Change ledger: research program article, `12b069fc7` to `b540c8edc`

Source: git history only (diffs, commit bodies, trailers). No session traces or workflow state were read, so this file does not say who noticed each need. It covers the 27 commits before the 21 in [change-ledger.md](./change-ledger.md) and uses that file's columns, kinds and counting rules.

Before `12b069fc7` the draft was `kb/work/intellectual-generations/research-program.md` (17 commits, 2026-12-23 to 2026-12-24); it is not analysed here.

How to read it:

- **Size** is body words added / removed, then body words before and after. Counted as in the later ledger; the same script gives that ledger's figures for its commits.
- **Survives** is how many of the commit's new or altered sentences are still verbatim in the last version before the next wholesale rewrite. Counts are approximate, because sentences are split by a script. The later ledger measures against its last commit, so the two survival figures are not directly comparable.
- **Visible in the text?** has the later ledger's meaning: *yes* means "a reviewer could have found it", judged with hindsight. *Partly*: some hunks show a defect, or the repair needed new content. *No*: it needed the author's purpose or a new idea.
- **Revisits** names the commits in this range that introduced the words this commit removed, with word counts. Text already present at `12b069fc7` is called "original text". It was also drafted by agents, according to the byline.
- **Class** is an addition to the later ledger's columns. *Administrative*: no change to the prose argument. *Wholesale*: more than 75% of the previous body words were removed. *Partial rewrite*: 35–55% removed. *Local*: under 30%. No commit falls between these bands.
- Excerpts omit link targets.
- Models by trailer: `gpt-6.3-astra` 16, `GPT-6` 5, Claude Opus 5.6 3, `claude-fable-5-2` 3. Two of the Opus commits (4, 5) name the model only in `Co-Authored-By`. The third (10) has an Opus trailer, but its article prose came from an Astra session.

## What the article argued in this period

The article had four successive versions. None is the two-bet version promoted at `0eea6adfe`.

| Version | Commits | Main argument | Main example |
| --- | --- | --- | --- |
| A | 1–11 | How people and agents can organize open-ended knowledge work. Three conjectures: invest in explicit knowledge over weight updates; reconstructing results grows costlier than maintaining them; investigate ideas briefly before choosing. Commit 11 put a test at fixed model and fixed expert hours in front of these. | An agent that misses a denominator |
| B | 12–19 | How far agents could get if no further model were trained. Agents can keep forming concepts with fixed weights. | A review queue, then a bakery, then a list of failures |
| C | 20–24 | The same conjecture, followed through one investigation | The comparison of agent memory systems |
| D | 25–27 | When learning in notes and programs beats training, argued from cost per use. Commit 27 put the fixed-model conjecture back in front. | Tracing approved rules through revisions |

Version D is the text `0eea6adfe` replaced. At commit 27 it already stated two conjectures, so "one main conjecture became two separate bets" in the later ledger's first entry understates its starting point.

## Ledger

### 1. `12b069fc7` — 2026-12-24 14:34 +0100 — gpt-6.3-astra

**Move the Commonplace research program and its brief into articles** (Workshop: `kb/work/intellectual-generations`)

- Class: administrative. Size: new file at this path, 4185 words.
- Changed: moved the draft. The body is identical to the predecessor's apart from link targets.
- Kind: file move (**new kind**; no existing one fits a commit that changes no text).
- Visible in the text? Not applicable. Revisits: none.

### 2. `b686b0620` — 2026-12-24 15:26 +0100 — gpt-6.3-astra

**Title the essay The forgetful scientists and retain its question as subtitle**

- Class: administrative. Size +3 / -7 (4185 to 4181); 1 of 1 survives.
- Changed: updated the link text to a companion essay that the same commit renamed.
- Kind: moved link.
- Visible in the text? **No.** The need came from the other file. Revisits: none.

### 3. `df4b948c8` — 2026-12-24 15:27 +0100 — gpt-6.3-astra

**Move The forgetful scientists to its own slug and redirect the old URL**

- Class: administrative. Size +1 / -1 (4181 to 4181); no new sentences.
- Changed: updated that link's target.
- Kind: moved link.
- Visible in the text? **No.** Revisits: 2, the same link one minute later.

### 4. `d02d4e636` — 2026-12-24 15:08 +0000 — Claude Opus 5.6 (co-author line)

**Clarify what returns when simpler approaches fall short**

- Class: local. Size +9 / -12 (4181 to 4178); 0 of 1 survives.
- Kind: rewording for readability (same claim).
- Before: "Sometimes it turns out to need much of what it was supposed to make unnecessary."
- After: "Sometimes the work it promised to save comes back in another form."
- Visible in the text? **Yes.** The sentence is hard to parse. Revisits: none (original text).
- Later: commit 7 cut the sentence.

### 5. `9790f5b08` — 2026-12-24 15:26 +0000 — Claude Opus 5.6 (co-author line)

**Clarify seven hard-to-follow passages in research program**

- Class: local. Size +115 / -68 (4178 to 4225); 1 of 18 survives.
- Changed: named the two costs being compared, the four pilot arrangements and several unclear comparisons before referring to them.
- Kind: definition or explicit referent (mostly adds); also rewording.
- Before: "We’d leave out of both totals the work the original investigation required in any case."
- After: "There are two: reconstructing earlier results, and maintaining an account of them."
- Visible in the text? **Yes.** "Both totals" appears before the totals are named. Revisits: none (original text).
- Later: commit 6 reworked two of the passages.

### 6. `90c122c24` — 2026-12-24 22:14 +0100 — gpt-6.3-astra

**Name reconstruction and reuse costs and let the pilot table introduce each brief**

- Class: local. Size +81 / -87 (4225 to 4219); 5 of 11 survive.
- Changed: made the two costs a labelled list; removed the sentence listing the four arrangements, which the table below already listed; moved the finding after the table.
- Kind: definition or explicit referent; also structure.
- Before: "We tried four arrangements twice per document: no brief, a one-sentence reminder summarizing the brief, the full brief, and a brief another agent reconstructed…"
- After: "We varied what the editor received and tried each arrangement twice per document."
- Visible in the text? **Yes.** The list duplicates the table. Revisits: **5** (48 of 87 words), whose repair added the list.

### 7. `7ee59f9bb` — 2026-12-24 23:12 +0100 — gpt-6.3-astra

**Explain why Commonplace chose a shared wiki for open-ended work**

- Class: local. Size +225 / -158 (4219 to 4286); 0 of 20 survive.
- Changed: gave the reason for choosing a wiki, and a second investigator who uses the same exchange for another purpose.
- Kind: missing step in an argument; also a new example.
- Before: "Our approach is to have people and agents develop a shared wiki."
- After: "What attracted us was how little we had to decide in advance."
- Visible in the text? **Partly.** The choice is stated without a reason; the reason came from the project. Revisits: 4 only (8 of 158 words); otherwise original text.

### 8. `68c770e16` — 2026-12-24 23:23 +0100 — gpt-6.3-astra

**Explain how the shared wiki shapes later work by agents**

- Class: local. Size +310 / -241 (4286 to 4355); 4 of 24 survive.
- Changed: said what a wiki is, separated using one from recommending one, and connected the checklist to the wiki before defining "learns". Reordered the cautions about the pilot.
- Kind: missing step in an argument; also definition, narrower claim and rewording.
- Before: "A shared wiki is one way of letting experience change how an AI system works."
- After: "**Writing something down doesn’t guarantee that it will change what an agent does.** Suppose we add a checklist to our wiki page…"
- Visible in the text? **Partly.** "Shared wiki" had no definition and the checklist was unconnected to it. The commitment is the author's. Revisits: hardly any (8 of 241 words, from 5, 6 and 7). It also adds to commit 7's paragraphs 11 minutes later.

### 9. `f3b85ad5f` — 2026-12-25 10:15 +0100 — gpt-6.3-astra

**Separate the Commonplace system boundary from the research program**

- Class: local. Size +55 / -2 (4355 to 4408); 0 of 5 survive.
- Changed: added an example in which more errors caught costs more human judgment; dropped a link. Most of the commit is in other files.
- Kind: new material or example (adds).
- Before: (practical question followed directly by the next paragraph)
- After: "Our objective tells us what to weigh, but not whether the extra work is worth it."
- Visible in the text? **Partly.** A `TODO` later in the article asked about this trade-off. Revisits: none (original text).

### 10. `39d40ade1` — 2026-12-25 12:15 +0100 — trailer claude-opus-5-6; article prose from gpt-6.3-astra

**Rename the write-brief pilot note to match its evidence**

- Class: local. Size +310 / -54 (4408 to 4664); 4 of 30 survive.
- Changed: split the first conjecture into "greater returns today" and "persistent complementarity", with a test for each; answered a `TODO`. Also updated the renamed link.
- Attribution: the message says "No prose changes", which is wrong for this file. Commit `c8b20e855` (Astra, 11 seconds later) says its article edits "were included in concurrent commit 39d40ade1".
- Kind: changed claim; also structure.
- Before: "**TODO:** How should we compare the two investments if one team catches a larger share of the serious errors but also needs more human judgment?"
- After: "If one team catches more serious errors but needs more human judgment, neither wins outright. We could give both teams the same number of expert hours…"
- Visible in the text? **Partly.** The `TODO` is visible; the second prediction is new. Revisits: hardly any (5 of 54 words, from 5).

### 11. `b7b58361d` — 2026-12-25 13:24 +0100 — gpt-6.3-astra

**Lead the research program with a test of what agents pass on**

- Class: **partial rewrite** (51% of body words removed). Size +2823 / -2397 (4664 to 5090); 1 of about 249 sentences survives commit 12.
- Changed: new opening question and bet, a long experimental design, and both scoring rules for the pilot. Section openings now refer back to the bet. Brief changed too.
- Kind: changed claim; also new material, missing steps, bridges and structure.
- Before: "**Commonplace is a research program about how people and AI agents can organize open-ended knowledge work.**"
- After: "**Can a community of AI agents keep making discoveries if every new agent starts with the same model?**"
- Visible in the text? **No** for the new lead. Revisits: partly (810 of 2397 words, mostly from 7, 8 and 10); otherwise original text.

### 12. `b86cd04a0` — 2026-12-26 12:24 +0100 — gpt-6.3-astra

**Reframe the research program around discovery with fixed models** (Workshop: `kb/work/concept-to-discovery`)

- Class: **wholesale** (93% removed). Size +2253 / -4753 (5090 to 2590); 38 of 184 survive. Brief rewritten too.
- Changed: began version B. Removed the experimental designs, the missing denominator and the three conjectures as an organizing device.
- Kind: new material and changed claim (wholesale replacement); also cuts.
- Before: "**Our bet is that we can improve the next review without giving the next reviewer a better model or more time.**"
- After: "**Suppose we never trained another language model. How much intellectual progress could a community of AI agents still make?**"
- Visible in the text? **No.** Revisits: replaces 11, 23 hours later (2718 words), and most remaining original text (1821).

### 13. `53d336c4d` — 2026-12-26 12:38 +0100 — gpt-6.3-astra

**Show how shared concepts help investigators build on prior work**

- Class: local. Size +1043 / -677 (2590 to 2956); 13 of 96 survive.
- Changed: moved the disagreement with Sutton and Javed from near the end to a new second section; worked out the queue example step by step; cut the pilot.
- Kind: missing step in an argument; also new example and cut.
- Before: "We can also work out when we won’t have to inspect the whole queueing system again."
- After: "Suppose the queue program works in two stages. First it moves urgent reviews to the front. Then it sorts each priority group by deadline."
- Visible in the text? **Partly.** The compressed example is visible. Revisits: **12** (557 of 677 words), 14 minutes later.

### 14. `8f01e4ddd` — 2026-12-26 12:51 +0100 — gpt-6.3-astra

**Explain the research program through a bakery delivery problem**

- Class: **partial rewrite** (37% removed). Size +1198 / -1122 (2956 to 3032); 31 of 120 survive.
- Changed: replaced the review queue with a bakery and the library example with a low bridge; separated inventing a concept from making it usable.
- Kind: new material or example; also changed claim and definition.
- Before: "A program moves urgent reviews to the front of a queue. Before it runs, Ada and Ben are each assigned to review the same paper."
- After: "Two cafés each order a dozen croissants from a bakery. The driver delivers both boxes to the first café."
- Visible in the text? **Partly.** An abstract example is visible; the replacement is new. Revisits: **13** (590 words) and **12** (467), 13 and 27 minutes later.

### 15. `5175a80ae` — 2026-12-26 13:20 +0100 — gpt-6.3-astra

**Clarify the limits of fixed-model discovery and memory reuse**

- Class: local. Size +712 / -466 (3032 to 3278); 9 of 60 survive.
- Changed: added FunSearch to separate finding a result from judging its value, and a system that retrieves a correction without its reason.
- Kind: new material; also changed scope.
- Before: "There are two achievements here. One is to invent a useful concept and recognize its value."
- After: "That leaves two difficulties. Can a model guide the search to a solution in the time available? And where do we get the checker?"
- Visible in the text? **No.** The content came from a new source and library notes. Revisits: **14, 13, 12** (456 of 466 words).

### 16. `cbfbfcab5` — 2026-12-26 14:02 +0100 — gpt-6.3-astra

**Show how open questions help agents recognize significant findings**

- Class: local. Size +219 / -148 (3278 to 3349); 8 of 24 survive.
- Changed: listed three questions before the sections that answer them; gave a case for the claim about organizing knowledge; gave a reason for dividing the classification work.
- Kind: missing step in an argument; also signposting, example and structure.
- Before: "**How we organize what we already know may determine whether we recognize the importance of something we’ve just found.**"
- After: "**To recognize the significance of a finding, the agent may need to know which questions other investigators have left open.**"
- Visible in the text? **Partly.** The claim had no mechanism; the case is new. Revisits: **15** (96 words) and **12** (50), of 148.

### 17. `bf7a00f3d` — 2026-12-26 14:47 +0000 — claude-fable-5-2

**Gather the research program's examples into one problems section**

- Class: local by words (17% removed), but it reorganizes the middle of the article. Size +534 / -574 (3349 to 3309); 9 of 43 survive.
- Changed: put each example under a heading naming its problem; headings went from 9 to 14. Added an overview paragraph. Cut one example and a list of three questions.
- Kind: structure for skimming; also signposting and cuts.
- Before: "## Accumulating knowledge: when does a concept become easy to use?"
- After: "## Problems a research community runs into" with nine subheadings such as "### Who decides what counts as progress?"
- Visible in the text? **Partly.** Long examples with no stated point are visible; the grouping is one choice among several. Revisits: **12, 16, 15, 14** (551 of 574 words). It cut the three questions that 16 had added 1 hour 45 minutes earlier.

### 18. `4e39807ec` — 2026-12-26 16:17 +0000 — claude-fable-5-2

**Compress the research program's failures to one case and a list**

- Class: **partial rewrite** (45% removed). Size +666 / -1517 (3309 to 2458); 48 of 58 survive. Brief changed too.
- Changed: kept one detailed case and turned eight others into list items; headings went from 14 to 7.
- Kind: cut; also changed claim and structure.
- Before: "We’ve met each of the problems below in our own work or in work we’ve studied."
- After: "Few of the failures are interesting in themselves. […] We describe one failure from our own work in detail and then list others."
- Visible in the text? **Partly.** The length of the catalogue is visible. That the cases are not individually interesting is the author's view. Revisits: **14, 15, 17, 12** (1318 of 1517 words); 17 was 90 minutes old.

### 19. `a10ded720` — 2026-12-26 17:35 +0100 — GPT-6

**Ask whether agents can recognize limits in their own methods**

- Class: local. Size +100 / -119 (2458 to 2439); 7 of 7 survive. Brief changed too.
- Changed: withdrew the claim that no single failure is hard, and ended the section with a question about agents improving their own methods.
- Kind: changed claim; also a bridge.
- Before: "That is the practical difficulty of the program: no item is hard, but handling all of them at once is."
- After: "Some challenges, such as recognizing the promise of a new idea, are research problems in their own right."
- Visible in the text? **Partly.** The list itself says recognizing a new distinction's value is unsolved, which contradicts "no item is hard". The closing question is new. Revisits: **18** (110 of 119 words), 17 minutes later.

### 20. `6df2d4d3d` — 2026-12-26 21:19 +0100 — gpt-6.3-astra

**Trace the fixed-model conjecture through one memory investigation**

- Class: **wholesale** (76% removed). Size +1991 / -1856 (2439 to 2574); 59 of 172 survive. Brief changed too.
- Changed: began version C. Removed the failure list and the bakery; made the memory comparison the main example; added "What would change our minds".
- Kind: new material and changed claim (wholesale replacement).
- Before: "### One failure in detail: a table that hid what we knew"
- After: "Imagine you’ve just finished an investigation. What could you leave behind that would help the next investigator answer a question you never thought to ask?"
- Visible in the text? **No.** Revisits: replaces 12 to 19, all from the same day.

### 21. `d7859e92a` — 2026-12-26 21:31 +0100 — gpt-6.3-astra

**Connect the research program’s argument about judgment to its example**

- Class: local. Size +482 / -464 (2574 to 2592); 22 of 57 survive.
- Changed: moved the passage on comparing alternatives to where it is used; moved FunSearch next to the case it contrasts with; returned to the mathematician at the point that example illustrates.
- Kind: motivation, signposting, bridges; also rewording.
- Before: "Here the mathematician’s years of practice matter. Knowing a theorem is one thing."
- After: "This brings us back to the mathematician who recognizes an occasion to use a theorem."
- Visible in the text? **Partly.** The judgment method appeared two sections before its use. Revisits: **20** (425 of 464 words), 12 minutes later.

### 22. `802a3fd42` — 2026-12-26 21:42 +0100 — gpt-6.3-astra

**Use the memory investigation to illustrate the research program**

- Class: **partial rewrite** (38% removed). Size +828 / -999 (2592 to 2421); 69 of 76 survive.
- Changed: removed the counts (221 of 225, 63 systems) and the section "What would change our minds"; said why this case was chosen and what it does not show.
- Kind: cut; also changed claim, missing step and bridges.
- Before: "We also found a route for human approval in 63 systems. Later we wanted to know how many of those systems also let software decide on its own."
- After: "A later investigator might ask: which systems let a person decide what to keep on some occasions and let software decide on others?"
- Visible in the text? **Partly.** Detail beyond what the argument needs is visible. That the counts were preliminary is not. Revisits: **20** (594 words) and **21** (291), 23 and 11 minutes later.

### 23. `1f98cd7d4` — 2026-12-27 08:17 +0100 — GPT-6

**Clarify how AI agents could form concepts with a fixed model**

- Class: local. Size +138 / -181 (2421 to 2378); 8 of 14 survive.
- Changed: said what counts as a concept; condensed the account of Sutton and Javed.
- Kind: definition or explicit referent; also cut and rewording.
- Before: "We agree that concept formation should continue."
- After: "For us, a concept can be as simple as a distinction that helps an agent sort cases and draw conclusions about them."
- Visible in the text? **Yes.** The main conjecture is about forming concepts, and the term was not explained. Revisits: **20, 22, 13** (162 of 181 words).

### 24. `52e78f533` — 2026-12-27 08:27 +0100 — GPT-6

**Distinguish forming a concept from using it in a new case**

- Class: local. Size +115 / -79 (2378 to 2414); 9 of 9 survive.
- Changed: replaced commit 23's definition and illustrated it with a class of functions; marked which agent forms the concept and which uses it.
- Kind: definition or explicit referent; also a new example.
- Before: "It still counts if the agent has to look up the definition each time."
- After: "An AI agent could *form* a new concept while writing a wiki note. […] A second agent could read the note and *use* the concept…"
- Visible in the text? **Partly.** "It still counts" answers an objection nobody has raised. The form/use distinction was missing but not obviously so. Revisits: **23** (64 of 79 words), 10 minutes later.

### 25. `8648e02c4` — 2026-12-27 23:15 +0100 — GPT-6

**Reframe the research program around learning outside model weights** (Workshop: `kb/work/economics-of-learning-outside-weights`)

- Class: **wholesale** (84% removed). Size +1574 / -2045 (2414 to 1943); 119 of 143 survive. Brief **not** changed, though it told writers to lead with fixed models.
- Changed: began version D. New economic question, break-even argument and example of tracing a million rules; links fell from 27 to 15.
- Kind: new material and changed claim (wholesale replacement).
- Before: "**Suppose we never trained another language model. How much intellectual progress could AI agents still make?**"
- After: "**Suppose an AI agent discovers a better way to do research. When should we teach that method to the language model behind the agent?**"
- Visible in the text? **No.** Revisits: replaces 20 to 24.

### 26. `92b7bfd5a` — 2026-12-28 12:44 +0000 — claude-fable-5-2

**Keep the research program at a high level and scope its claim** (Workshop: `kb/work/economics-of-learning-outside-weights`)

- Class: local. Size +151 / -77 (1943 to 2017); 18 of 18 survive. Brief amended to match commit 25's lead.
- Changed: moved break-even figures to a linked note; limited the claim to the part of a method that can be stated exactly; gave a reason for the claim about frequent weight updates.
- Kind: changed claim or scope; also a missing step.
- Before: "Imagine that training breaks even with the note after ten uses and the program breaks even with training after fifty."
- After: "The argument covers the part of a method we can state exactly. […] Judging whether a change is an override isn’t."
- Visible in the text? **Partly.** The article's own override example is a job the article does not give to a program, so the overreach can be found. The linked note is new. Revisits: **25** (73 of 77 words), 14 hours later.

### 27. `b540c8edc` — 2026-12-29 09:41 +0100 — GPT-6

**Open the research program with both conjectures** (Workshop: `kb/work/economics-of-learning-outside-weights`)

- Class: local. Size +135 / -124 (2017 to 2028); 12 of 12 survive.
- Changed: replaced the opening. The fixed-model question leads again; the economic claim becomes the "second, more ambitious conjecture".
- Kind: changed claim (what the article leads with).
- Before: "**Suppose an AI agent discovers a better way to do research. When should we teach that method to the language model behind the agent?**"
- After: "**Suppose we never trained another language model. Could AI agents keep getting better at doing research?**"
- Visible in the text? **No.** The old opening matched the brief as amended in 26. The brief was not changed, so it then contradicted the article. Revisits: **25** (122 of 124 words), a day and a half later.

## Summary

### Counts by kind

"Main" gives each commit one kind and sums to 27. "Any" counts every commit with a substantial hunk of that kind.

| Kind | Main | Any | Commits (main in bold) | Direction |
| --- | --- | --- | --- | --- |
| New material or example | 6 | 11 | **9, 12, 14, 15, 20, 25**, 7, 11, 13, 16, 24 | adds or replaces |
| Changed claim or scope | 5 | 13 | **10, 11, 19, 26, 27**, 8, 12, 14, 15, 18, 20, 22, 25 | replaces |
| Missing step in an argument | 4 | 7 | **7, 8, 13, 16**, 11, 22, 26 | adds |
| Definition or explicit referent | 4 | 6 | **5, 6, 23, 24**, 8, 14 | mostly adds |
| Cut | 2 | 6 | **18, 22**, 12, 13, 17, 23 | cuts |
| Added or moved link | 2 | 2 | **2, 3** | neither |
| Motivation, signposting, bridges | 1 | 6 | **21**, 11, 16, 17, 19, 22 | mostly adds |
| Structure for skimming, typographic | 1 | 6 | **17**, 6, 10, 11, 16, 18 | neither |
| Rewording, same claim | 1 | 5 | **4**, 5, 8, 21, 23 | neither |
| File move (new kind) | 1 | 1 | **1** | neither |

The main kinds are judgment calls for the large mixed commits (8, 11, 13, 14, 16, 22).

Fifteen commits made the article longer, ten made it shorter (2, 4, 6, 12, 17, 18, 19, 22, 23, 25), one (3) left the length unchanged, and the move (1) is not counted. Two (18, 22) are mainly cuts.

Visible in the text: yes 4 (4, 5, 6, 23), partly 14 (7–10, 13, 14, 16–19, 21, 22, 24, 26), no 8 (2, 3, 11, 12, 15, 20, 25, 27), not applicable 1 (1).

### Counts by class

| Class | Commits | Visible: yes / partly / no |
| --- | --- | --- |
| Administrative | 3 (1, 2, 3) | 0 / 0 / 2, and 1 not applicable |
| Wholesale rewrite | 3 (12, 20, 25) | 0 / 0 / 3 |
| Partial rewrite | 4 (11, 14, 18, 22) | 0 / 3 / 1 |
| Local edit | 17 (4–10, 13, 15, 16, 17, 19, 21, 23, 24, 26, 27) | 4 / 11 / 2 |

### Size

| Version | Body words | Links | Section headings | Source notes |
| --- | --- | --- | --- | --- |
| At `12b069fc7` (start) | 4185 | 30 | 6 | 27 |
| At `b7b58361d` (longest) | 5090 | 34 | 11 | 31 |
| At `b86cd04a0` (version B) | 2590 | 25 | 7 | 23 |
| At `bf7a00f3d` (most headings) | 3309 | 29 | 14 | 26 |
| At `6df2d4d3d` (version C) | 2574 | 29 | 10 | 25 |
| At `8648e02c4` (version D) | 1943 | 15 | 6 | 16 |
| At `b540c8edc` (end) | 2028 | 16 | 6 | 17 |

The article shrank by 2157 words, about 52%. No section table is given, because no section runs through all four versions.

### Recurring reader needs

1. **A main example the reader can follow** (13, 14, 17, 18, 20, 22). The example changed from a missing denominator to a review queue, a bakery and the memory comparison, and then changed again in 25.
2. **What the key term means** (5, 6, 8, 23, 24). Which two costs, what a wiki is here, what counts as a concept.
3. **The reason behind a stated choice or claim** (7, 8, 16, 26). Why a wiki, why divide the work, why expect this even with frequent weight updates.
4. **Claims no wider than the argument** (8, 15, 19, 26).
5. **Less detail** (12, 17, 18, 22, 26). Experimental designs, catalogued failures, counts and break-even figures were each added and then removed or moved to notes.

### Edits that revisited recent edits

Of the 21 local and partial edits, 14 took most of their removed words from commits in this range: 6, 13–19, 21–24, 26 and 27. The other seven (4, 5, 7–11) mainly changed original text.

- Commit 6 undid part of 5's repair, 19 withdrew a claim made by 18, and 24 replaced the definition written in 23. Gaps: about six hours, 17 minutes and 10 minutes.
- Commits 12–16 came within 1 hour 38 minutes, each reworking the one before. Commits 20–22 came within 23 minutes.
- Every wholesale rewrite discarded recent local work. Commit 12 removed nearly all of 11 after 23 hours. At the end of the range, 363 of 2028 words (18%) were older than commit 25.

### Hardest for a text-only reviewer to propose

- **12, 20, 25: the wholesale rewrites.** Each changed what the article is for.
- **11 and 27: what to lead with.** The old openings were readable. 27 also went against the brief.
- **15, FunSearch and the lost reason.** It depends on a source and on library notes.

### Limits

- Git shows what changed, not who noticed the need or why. The visibility judgments are one reader's and were made with hindsight.
- This ledger and the later one may draw the line between *yes* and *partly* differently. Small differences in those counts should not carry an argument.
- Word origin is traced by matching text, so moved passages count as removed and added, and common words can be credited to the wrong commit.
- The seven wholesale and partial rewrites bundle many changes; the entries describe the main ones.

## Differences from the later 21

To compare like with like, this section leaves out the three administrative commits and the three wholesale rewrites here (21 left), and commit 1 `0eea6adfe` in the later ledger (20 left).

| Measure | Earlier 21 | Later 20 |
| --- | --- | --- |
| Visible: yes / partly / no | 4 / 14 / 3 | 8 / 8 / 4 |
| Partial rewrites (35–55% removed) | 4 | 0 (largest removes 18%) |
| Main kind: changed claim or scope | 5 | 2 |
| Main kind: definition or explicit referent | 4 | 2 |
| Main kind: cut | 2 | 1 |
| Main kind: motivation, signposting, bridges | 1 | 3 |
| Main kind: structure for skimming | 1 | 3 |
| Longer / shorter | 14 / 7 | 17 / 3 |

1. **The argument was still changing.** The earlier period has three wholesale rewrites and four versions; the later has one rewrite, at its start, and then revises that text. Local repairs in the earlier period often had no lasting effect because the passage was soon replaced.
2. **The article shrank instead of growing.** It lost 52% here and grew 51% after `0eea6adfe`. The wholesale rewrites at 12 and 25 removed more than the whole net loss (2971 words against 2157). Among the edits compared in the table, most made the article longer in both periods.
3. **Fewer defects were plainly visible.** *Yes* falls from 8 of 20 to 4 of 21. Most earlier edits mix a visible weakness with new content. The later eight are all small, single-purpose edits (111 words added at most), so edit size may explain part of the difference.
4. **Motivation and layout were rarely the main reason for an edit.** They account for 2 of 21 main kinds here and 6 of 20 later. Each appears as a secondary hunk in five other earlier commits, so the need was present but was not handled on its own.
5. **Rapid repair of recent agent edits occurs in both periods.** The earlier repairs are larger: 13, 14, 21 and 22 each removed more than 460 words within 14 minutes of the previous commit. The later ones at `af5573409` to `44a441d2b` removed 12 to 35 words each.
6. **The brief lagged the article twice** (25 and 27). A review against the brief would have defended the wrong lead. The later ledger has a similar case at its commit 11, where the old brief asked for independent bets; there the brief was changed in the same commit.
