# Operationalizing, executing, and automating

Terms follow `kb/theory/definitions/actionable-methodology.md` and `constraining.md`. No `kb/work/` context exists.

## 1. Three different things

- **Operationalizing** a methodology makes it actionable for a named actor in a stated setting. The actor can follow its mapping, has operations it is authorized to use, and those operations reach the target system. It changes the relation between methodology, actor, operations, and target.
- **Executing** is one actor applying the mapping to one target on one occasion. It produces a result, not a standing capability.
- **Automating the task** moves the work of the task from a human or model interpreter to deterministic code.

Each can occur without the others:

- A skill file for a model, with repository access granted, is operationalized. Nothing has run and nothing is automated.
- An expert who applies the methodology from memory has executed it. Nothing is retained, so a different actor in a different setting has nothing to use.
- A script that does the task with fixed rules is automated. It is not operationalized unless the methodology's mapping from conditions to interventions is what the script implements.
- Automation can even remove actionability: if the script hides the conditions the methodology discriminates on, no actor can apply the mapping.

## 2. Operational without more constraining

Constraining narrows or ranks an artifact's interpretation space for a consumer. Operationalizing only needs the actor to use the mapping. The two come apart:

- Granting access, stating authority, and naming the operations make a methodology more operational. No valid reading is removed.
- Making the conditions observable ("when the diff touches a schema") helps the actor notice the situation. It narrows activation only if it replaces a broader trigger. Listing it as one sufficient trigger among others does not.
- Worked examples and discoverable entry points help the actor. They are not constraining unless they rule out readings that were valid before.
- A ranking ("prefer A unless B") orders options without excluding any.

Constraint should be added where variance costs something, and for a named consumer. A stronger model may need less than a weaker one. Codification is the far end: it replaces the interpreter, so it should cover only failures that recur. Counterexample to "more operational means more constrained": a methodology can gain tools and examples while its set of acceptable outputs stays as wide as before.

## 3. What counts as progress

Progress is a wider or more reliable set of actors and settings for which the methodology is actionable. Length, constraint, and automation are not progress in themselves.

Diagnostic gaps, each tied to one required element:

- **Actor gap:** no named actor, or the actor cannot follow the distinctions closely enough for them to change selection.
- **Condition gap:** the mapping depends on conditions the actor cannot observe or represent.
- **Operation gap:** the actor lacks access, resources, or authority.
- **Reach gap:** the operations exist but do not affect the target.
- **Evidence gap:** no one can tell whether an execution followed the mapping, so failures cannot be attributed to the methodology or the actor.
- **Retention gap:** executions teach something, but the lesson does not return to the artifact.

Moves that close them:

1. Name the actor and setting.
2. Make conditions observable.
3. Grant or document operations.
4. Add examples and review criteria.
5. Record execution evidence.
6. Codify a single recurring failure.

Test: pick a new actor in the stated setting and ask what it can do now that it could not before. If the answer is only "do it faster", the change is automation. If it is "do it at all", the change is operationalization.

Actionability does not imply correctness. A methodology can be fully operational and still be wrong, and execution results are the only evidence on that.
