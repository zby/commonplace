# The Commonplace research program: working plan

**What we want to discover:** How can people and AI agents organize open-ended knowledge work so that they can tackle problems they couldn’t specify at the outset? Our [practical aim](../../reference/commonplace-declared-frame.md) is more useful knowledge, with better reasons to trust it, for the human judgment spent. An arrangement can be worth developing even if people always direct the research.

This is a proposal for discussion, not an article outline or a schedule. The [workshop record](./plan.md) explains the selection of guiding ideas. The [reconstruction](./reconstruction.md) documents what we’ve actually investigated. The comparisons below are proposals, not results or preregistered experiments.

## Why apparently simple tasks lead to research problems

An LLM lets us attempt an intellectual task before we understand how to do it. Sometimes we can get useful results before we can even say precisely what counts as success. The gaps become harder to ignore when we try to correct a failure or make an improvement last.

- **Remember what we learned.** Storage and retrieval can answer “What did we decide?” They don’t settle what a future agent should do differently. To benefit from experience beyond one context window, somebody has to decide what mattered, put it where it can change later work, check the consequences and revise it when it misleads. That is a problem of continual learning. Today [people supply many of those judgments](../../theory/questions/what-gaps-remain-in-our-learning-loop.md).
- **Correct a mistake once.** An instruction can fix the example in front of us. To know where else it should work we need to distinguish [the same flaw in reasoning from the same cause of failure](../../theory/questions/can-we-fix-an-llms-mistake-once-and-for-all.md). Even calling two mistakes “the same” commits us to a comparison.
- **Take initiative.** An agent can list improvements without being able to recognize which one deserves the next hour. To assess its choices we need evidence about what came of them, including evidence we may have lost by rejecting an idea.

These problems interact. Better memory depends on judgment about what to keep. Improving judgment depends on keeping evidence about earlier decisions. We can start with people filling the gaps, then vary who notices, explains, criticizes and acts on a problem. The question is which changes improve the joint work, not how many human decisions we can remove.

## Why study science, and why now?

We keep encountering problems that scientists and philosophers have already studied. Philosophy can help us formulate a problem before we try to solve it. For instance, an example that agrees with an explanation may agree equally well with its rival. That distinction changes the job we give a critic: look for a case [where the explanations predict different outcomes](../../theory/competing-causal-theories-can-guide-distinguishing-experiments.md).

Science is our primary model because creating, criticizing and transmitting knowledge across generations are central to it. Companies and other agentic systems offer further comparisons. A [shared problem tells us where to look](../../theory/problem-matches-guide-method-search-mechanism-matches-bound-transfer.md). To borrow a practice, we need to know why it helps and whether those conditions survive. Three reviewers help if they catch different errors. Three instances of one model might miss the same ones.

Agents give us two practical opportunities. A document written to explain a method can also help an agent carry it out. And we can return to the same point in an investigation and vary the information, instructions or collaborators available to fresh instances of the same model. We can investigate both what knowledge to pass on and how to organize its use.

## What gives the research direction

Sometimes a conjecture suggests a test. Sometimes the problem comes first, and finding a plausible explanation is the work. An unexpected result can start an inquiry, as can a distinction borrowed from another field. Our methods guide us too: deciding to build tools for our own research gives us a reason to investigate the difficulties we encounter using them.

A guiding conjecture earns its place if it changes which problems we pursue, which alternatives we compare or what we expect to find. It needn’t account for every investigation. We expect both the problems and the conjectures to change as we work.

## Guiding conjectures

### 1. Learning without weight updates can sustain substantial improvement

The knowledge base, instructions and programs belong to the agentic system just as its models do. A retained change that alters later behavior counts as [learning](../../reference/vocabulary-collisions/learning.md). The conjecture concerns **improvement**: can a system keep doing better work over many investigations by changing its explicitly represented knowledge while leaving model weights fixed?

Compare earlier and later versions of the knowledge base on fresh problems that neither version contains answers to. Keep the model and available resources comparable. Record what the human supplied, including the effort of maintaining the material. Try withholding the proposed improvement. If later versions help only with familiar examples, require the original researcher to explain them again, or cost more to use than they save for comparable work, we have found a limit. Repeat with a stronger model to see which benefits it can supply unaided.

**Stronger conjecture:** for some kinds of work this approach may be preferable even when weight updates are available. An explicit correction might reach the next investigation [sooner](../../theory/shorter-learning-loops-can-accelerate-discovery.md), require fewer observations, or be easier to inspect and revise. Conversely, [repeatedly recognizing when to retrieve and apply it](../../theory/one-case-for-continued-weight-updates-rests-on-the-recurring-cost-of.md) may cost more than updating the model. Inspecting an instruction doesn’t reveal how the model interprets it. A fixed-model comparison alone cannot settle this contest; we’d need a credible weight-update alternative with comparable evidence and costs.

### 2. Retaining explanations can reduce the observations needed to adapt

This is one possible reason for the first conjecture to hold. Suppose a team skips build tests for documentation edits. A README change breaks the build because the packaging program reads that file. A correction can name the README. An explanation suggests looking for **other files the build reads**, even if they look like documentation.

We expect the advantage when [one dependency changes but a relevant relationship survives](../../theory/revising-retained-theory-should-take-fewer-samples-than-reconstruction.md). Give comparable investigators the same past observations and budget. Compare a revisable explanation with well-chosen examples, a descriptive summary and searchable records with directions to the evidence. Change which files the build reads. Count the new observations needed to recover equally reliable decisions, including decisions to skip unnecessary tests.

If reconstruction repeatedly does as well, or a misleading explanation costs more than it saves, narrow the claim. Even a clear saving here would not show that explanations are worth maintaining indefinitely or that they outperform weight updates.

## Methodological principles

### 1. Develop research instruments and use them on the theories behind them

We build tools from our understanding of knowledge work and use them to develop that understanding. For example, an editing tool can ask whether a claim goes beyond its evidence. Applying it to a paper about good criticism might expose a gap in the theory behind the tool. That gives us a practical test and, if the tool helps, a better instrument for the next investigation.

These benefits need separate evidence. A tool can flag a real problem yet consume more attention than it saves. It can also reward the very assumptions that need criticism. Look for consequences beyond its own verdicts, including [what later investigators can do differently](../../theory/improvements-can-accumulate-without-compounding.md). The [five-link comparison](../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md) is a useful warning: exposing a weakness in one review instruction didn’t test its replacement.

### 2. Experiment with how intellectual work is organized

For example, give one investigator a draft and its author’s reasoning. Give another the evidence first and ask for an independent account before showing the draft. Does the second arrangement uncover assumptions the first takes for granted? Check for both confirmed errors and false alarms. Compare with one agent spending similar computational resources on the whole job. Count the human work of preparing the materials, reconciling disagreements and deciding what to trust.

**An open question:** When should a division of labor outperform giving one investigator more time? Independent criticism might help when an author’s framing conceals alternatives, but hurt when critics need the author’s hard-won context. Varying access to the reasoning could distinguish these cases. We can run that comparison before we have a general theory of when to divide the work. See the [other scientific practices to investigate](./plan.md#scientific-practices-to-try-with-agents).

## Current problem: which ideas deserve development?

We want to make faster progress, so we asked what else agents could take on. Zbigniew Lukasiak reports that most explanations here started with his intuitions. Agents helped develop, criticize and apply them. They can also suggest more ideas than we can pursue. That leaves us with a practical problem: how to recognize which suggestions deserve the next hour of work.

**Generating leads.** Compare asking for suggestions with asking agents to investigate unexpected disagreements in past work. Which produces leads that survive further investigation, and how much judgment does sorting them require?

**Recognizing promise.** “Writers shouldn’t choose the evidence reviewers see” is a poor rule if it rules out useful quotations. Yet it suggests testing whether independent searches reveal qualifications that selected passages omit. A good critic of finished explanations might discard this beginning too soon.

Compare immediate selection with letting some ideas develop first, counting the alternatives that work displaces. Pursue a sample of rejected ideas too: [the decisions themselves can prevent us from finding out what we missed](../../theory/even-complete-records-may-not-show-that-we-were-too-cautious.md). If immediate selection produces as much useful knowledge for comparable effort, that counts against delay in those conditions. The [targeted rollouts workshop](../targeted-rollouts/README.md) owns the evolving design.

## What counts as progress?

A useful result changes what we can explain, predict or do. Ruling out an explanation can redirect the next experiment even if no software changes. A tool can be worth keeping without establishing why it works. And a succession of better outputs doesn’t establish that we’re getting better at improving our methods.

In parallel, help [other researchers use Commonplace on their own subjects](../first-downstream-run/README.md). Find out which benefits depend on the original researcher’s experience or on studying the wiki itself. Early reports of complexity are reasons to investigate the burden on the researcher, not measurements of net benefit.
