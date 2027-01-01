# What should the learner keep? Coordinator’s working argument

The operator wants the connection between learning through program construction and the ability to reason about behaviour at scale. This is a draft for dividing and challenging that argument, not a finding about the relative performance of programs and weights.

## Why this problem arises

Suppose a learner could acquire one new skill every day. How soon would it spend most of its time making sure it had not lost an earlier one?

Perhaps never. A support desk keeps routing the kinds of tickets its users send it. People correct mistakes, including mistakes introduced by new training. A distinction that goes unused for years may be forgotten. If it matters again, the desk may learn it again. Where errors are cheap and correction prompt, a service can get better at its changing job without maintaining a catalogue of old skills and reasons to trust them. Even if it does need to preserve old skills, replay can catch failures through interactions nobody thought to inspect.

Now consider a request that must reach the right team the first time it recurs. New product queues can divert it. Perhaps the usual corrections arrive too late. Relearning is not an answer to that problem. Nor is retaining a copy of the old classifier if the new dispatcher never consults it. We have to decide which performance we mean to keep in the new situation, and what entitles someone to rely on it. A continuing record of good service might be the right evidence for an ordinary error rate. A guarantee that every request with a particular trusted designation gets a second review is a different undertaking. Do not silently substitute the second for the first.

What could learning change about the effort of establishing that an earlier result still holds? One answer is that it can change what must be true of each future addition.

## A constructed case: when an old restriction outlives its use

Imagine a drawing program that learns routines from the patterns people ask it to draw. It can repeat a motif around a centre like petals around the centre of a flower. Each routine moves a pen relative to its starting position and direction. After each petal the caller turns the pen by the chosen angle and runs the routine again. The old routines all bring the pen back to its starting point and direction. The caller counts on that. A new routine draws a fern frond and finishes at its tip. It draws the right frond. The next frond starts in the wrong place.

The ability worth keeping is to arrange rotated copies of a drawing around one centre. It is not to make every drawing routine finish where it began. The first implementation made the second a condition of the first. Requiring all future routines to obey it would mistake one way of keeping a promise for the promise itself.

Suppose the learner repairs the frond with a pen-up trip back to the start, restoring the heading too. That can work. It also leaves a question for the next new motif. Suppose instead it changes how repeated drawings are made. It records the strokes of one finished drawing in coordinates relative to the starting pen. The caller places rotated copies of that fixed drawing around the chosen centre. The pen that drew the motif no longer positions the next copy. A program that never returns its pen to the centre is now as usable for this purpose as one that does.

This explains a positive capability in a new situation. Given a completed drawing and faithful placement, the learner can obtain a correctly arranged rosette of a new motif. It need not predict how any of the successive pen moves combine to restore the pen. It can give up that local invariant. The conclusion depends instead on what a recorded drawing contains, how copies are placed, and whether those are the operations the system actually uses. If a stamp can execute a command that moves the next stamp, the argument needs another look. If a motif must react differently to what is already on the canvas each time it is drawn, stamping identical copies may no longer be the job.

This intervention changes the range of additions the learner can make without renewing one particular argument. It does not settle whether the learner will draw a good frond, choose the right motif for a request or find this reorganization in the first place. A fitted model could generate the strokes. If all it delivers to the same placement routine is a fixed drawing, the reasoning goes through. The advantage to investigate belongs to the ability to discover and change the way the parts are put together. Writing the generator in a programming language does not confer it.

## The open conjecture

Repeat that history across many different demands. Some repairs teach the learner what it can stop requiring of the next component. Others invalidate a reason that once applied to a whole family of cases. If many important questions share premises that a learner can preserve or replace cheaply, the work of justifying each addition need not follow the growth of the whole system. If new capabilities regularly cut across those premises, or important questions migrate into the work left unexplained, the apparent advantage may disappear.

A large program might thus remain less opaque than another system for a consequential range of questions, even if neither can be surveyed. The challenge is to explain why the range would keep up with what users learn to ask. Our case shows one way to enlarge it, not evidence that it keeps growing. The corresponding KB question is which conclusions can survive a revised concept because their arguments used less than its old definition, and what lets a later investigator tell. Defer that extension unless it reveals a different obstacle.

## Division proposed for criticism

The standing question owns the problem across successive revisions, the serious alternative to preservation, the comparison across representational forms and the risk that answers survive for a shrinking share of what matters. The answer note owns the step from repairing one offending addition to changing what later additions have to establish. Neither should catalog the entire investigation. If the worked note can be replaced without loss by the existing [abstraction note](../../theory/abstraction-can-remove-prerequisites-for-the-next-advance.md), keep only the question.