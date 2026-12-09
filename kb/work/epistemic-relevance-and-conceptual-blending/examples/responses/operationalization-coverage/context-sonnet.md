# Operationalizing, executing, and automating

## Terms

This note uses the KB's definitions. A methodology maps represented conditions to prescriptions, exclusions, rankings, or evaluation criteria. It is **actionable** for a named actor when that actor can follow the mapping, has the operations, and can reach the target system (`actionable-methodology.md`). **Constraining** narrows or ranks the valid readings of a retained artifact for a named consumer (`constraining.md`).

## 1. What separates the three

- **Executing** applies the methodology once, to one target. The product is a changed target. Nothing about the methodology changes.
- **Automating the task** replaces the actor of one task with software or a model. The product is a task that runs without a person. The methodology may be absent, or fixed inside the script.
- **Operationalizing** changes the methodology's relation to its actors. The product is a methodology that is actionable for more actors, in more settings, on more target systems. The artifact that changes is the methodology, not any target.

Each pair fails by counterexample:

- A person executes a methodology perfectly for one project. Nothing is operationalized: a second actor still cannot use it.
- A script automates source refresh. The methodology that justified the script is not operationalized: it is unreadable to a new actor, and it does not reach the next task class. Automation can also leave the methodology behind as dead code.
- A methodology is operationalized into a checklist, with no automation. It is actionable for a new actor, and every run is still manual.

Operationalizing is therefore a change in actionability. Executing and automating are changes in the target.

## 2. More operational without more constraining

Operationalizing and constraining are different quantities. Constraining narrows the interpretation space. Operationalizing raises actionability. A change can do one without the other:

- A worked example, a trigger condition, or a named available operation can make the methodology actionable for a weaker actor. If the example is marked as illustrative, no reading that was valid before becomes invalid.
- A schema that forces one output shape constrains heavily. It can make the methodology less actionable if it excludes valid cases.

Three moves raise actionability while leaving content and response unconstrained:

1. **Supply missing elements.** Add the access, operation, or authority the actor lacks.
2. **Constrain activation only.** State when the methodology applies, and leave how it is satisfied open.
3. **Constrain by consumer.** Add guidance for a weaker interpreter, and leave a stronger one on the general text.

Codification is the one move that does trade away freedom. It should be used only where fixed symbolic rules are wanted. Many constraints never need to cross into code.

This also fits the project direction in `kb/work/open-ended-work-economics.md`. Reach grows when one methodology serves many task classes. Per-task scripts grow reach only by adding scripts. A methodology can be made operational at the level of the task family, with the content left open.

## 3. What counts as progress

Progress is a **reduction in the gap between the methodology and an actor who could use it**. It is measured per actor and per setting, so it is not "more steps written down."

The diagnostic gaps are the four elements of actionability, each of which can be missing independently:

- **Mapping gap.** The methodology gives no discrimination among interventions for this target. The move is to add conditions and rankings, or to say the methodology does not apply.
- **Actor gap.** The actor cannot follow the mapping closely enough for its distinctions to change selection. The move is a definition, an example, or a review criterion for that actor.
- **Operations gap.** The actor lacks access, resources, or authority. The move is to grant them or name a different actor.
- **Reach gap.** No operation touches the target. The move is to extend what the operations can affect, or to narrow the claimed scope.

Two further checks apply to the account of progress:

- **Test by use.** Give the methodology to a named actor on a new target. If its choices differ from the unguided choices, actionability has risen. If they do not differ, the text changed and nothing was operationalized.
- **Check for hidden constraining.** After each change, ask whether some previously valid reading is now invalid. If so, the change was also constraining, and that cost should be stated separately.

A methodology that has been executed more often, or automated more often, has not necessarily progressed. Progress is shown when the number of (actor, setting, target) triples in which it is actionable grows.
