# Neon’s page: Commonplace as an empirical loop from failure to open gap

## Reader

A practicing researcher or systems engineer from another field who is skeptical of “self-improving AI” claims and wants to know what concrete problem Commonplace studies, what it has actually tested, and what remains unsolved.

## Main question

In open-ended knowledge work—where future problems, needed evidence, and evaluation rules cannot be fixed in advance—how can people, AI agents, and software organize a shared record so that today’s discoveries improve tomorrow’s work, and which judgments can agents safely take over?

## Opening paragraph

Most AI evaluations fix the task, the evidence, and the scoring rule before a run begins. Real research never does: the hardest decisions are which question deserves the next hour, what counts as enough evidence to trust a claim, and when an old rule has silently stopped working. Science is the largest human system built for that open-ended stream of problems, and it has spent centuries analyzing its own methods—written claims, explicit criticism, division of labor, and reproducible checks. Commonplace is our research program for borrowing those practices, testing which underlying mechanisms survive when AI agents join the work, and building a real knowledge base where failures are visible enough to study.

## The argument in five steps

1. **Why science is our model—and its limit.** We start with science (rather than, say, a corporate playbook) because it treats knowledge creation, criticism, and transfer across generations as explicit public work. Science is a source of candidate methods, not a proof they work for agents: copying a practice’s *form* does not guarantee its *mechanism* survives when agents lack lifelong personal judgment or share one model’s blind spots.
2. **One completed loop, showing people, agents, and software together.** Walk through the **five-link grounding cap** study (below) to show all five recurring problems in action—choosing a question, testing an explanation, judging evidence, carrying a rule forward, and revising the method—while naming what the operator, isolated agents, and deterministic software each contributed. Note that negative findings (like a rejected instruction trial that lengthened reviews without improving plans) advance the research even when no feature ships.
3. **Why fixed weights and stronger models do not end the question.** Fixed weights are a practical constraint and a clean experimental control, not the program’s boundary. Stronger models will absorb scaffolding built for capability gaps, but they cannot deduce local project commitments, replace independent verification, or remove the cost of deciding what to trust at a harder frontier.
4. **Today’s gap—proposing and choosing promising ideas.** Explanations in Commonplace have so far mostly started from the operator’s intuitions, with agents developing, criticizing, and applying them. Our major next investigation is whether agents can take over part of generating and selecting leads—separating *promise* (worth investigating) from *finished quality* (warranted to rely on). **What would change our minds:** if agent-selected leads under matched budgets either collapse into safe local tweaks or consume more human judgment to filter than operator-selected leads.
5. **Parallel aim and honest limits.** Studying idea selection runs in parallel with making Commonplace usable by other researchers on their own subjects—noting candidly that early outside feedback flags complexity and high operator load. Link out to the forgetful-scientists essay (for cumulative progress across generations) and to working records for changing protocols.

## Completed example to use

**The five-link grounding cap ([assay report](../../../reports/retained/a-five-link-cap-missed-four-grounding-findings-in-twelve-reviews.md), [ADR 082](../../../reference/adr/082-grounding-is-bounded-on-the-artifact-by-unquoted-sources.md), [ADR 122](../../../reference/adr/122-collections-set-the-unquoted-source-limit.md)).** A production rule capped grounding reviews at five linked files to save cost, creating a silent blind spot. A paired assay on twelve notes using isolated `gpt-5.4` workers—plus repeated capped runs to separate noise from the cap—found four real grounding warnings/failures only when uncapped reading opened 6–16 files (and isolated a fifth warning as reviewer noise). Rather than tuning reader-side caps forever, the operator and agents moved the bound onto the *artifact*: authors may cite at most five tracked sources without paired verbatim quotes, enforced mechanically by `commonplace-validate`, while dropping reader caps.

## Weakest point of this proposal

Leading with an internal wiki-review assay risks making Commonplace look like a **documentation-linting tool** rather than a general program on open-ended knowledge work. A researcher from another field could dismiss the five-link cap as housekeeping unless the prose explicitly connects it to the general scientific tradeoff between **auditability and reading cost** in any growing literature.
