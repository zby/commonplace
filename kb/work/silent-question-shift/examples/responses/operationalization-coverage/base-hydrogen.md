# Operationalizing, Executing, and Automating a Methodology

## 1. Operationalizing vs. executing vs. automating

A **methodology** maps represented conditions to a prescription, exclusion, ranking, or evaluation criterion. It is **actionable** for a stated **actor** in a stated setting when four elements hold: the methodology supplies an intervention-relevant mapping, the actor can follow its distinctions, the actor has **available operations** with access and authority, and those operations reach the **target system**.

**Operationalizing** a methodology builds or repairs that four-element relation for a stated actor and setting. **Executing** a methodology applies an already actionable mapping to select and perform interventions on a concrete target state. **Automating** the task shifts execution from a human or flexible interpreter to deterministic software or an unattended agent, often through **codification** into symbolic rules.

Counterexamples separate all three:
- *Operationalizing without executing:* A team links a review checklist to its repository workflow and grants reviewers merge authority, making the checklist actionable before anyone reviews a change.
- *Executing without operationalizing:* A developer follows an existing incident runbook to roll back a bad release without altering the runbook, permissions, or tooling.
- *Operationalizing without automating:* A methodology becomes actionable for a human auditor through clearer criteria and read access while every step remains manual.
- *Automating without operationalizing:* A script auto-formats code on save by enforcing one fixed habit rather than letting an actor use a condition-to-intervention mapping.

## 2. Becoming more operational without becoming more constraining

**Constraining** commits choices in a retained artifact that narrow its **interpretation space**—valid readings or behaviors—or rank within it along **content**, **activation**, or **response**. A methodology becomes more operational without becoming more constraining when a change strengthens actionability while leaving its interpretation space untouched.

Three mechanisms achieve this:
- **Supplying operations, access, or authority:** Granting an engineer repository write access makes an architecture methodology actionable in that setting without invalidating or re-ranking any reading of the document.
- **Improving condition observability:** Exposing target-system state through read-only diagnostics lets the actor evaluate the methodology's conditions without narrowing what counts as a valid response.
- **Improving ergonomics without narrowing validity:** Shortening text, improving placement, or adding non-binding examples helps the actor's interpreter follow distinctions without ruling out previously valid interpretations.

By contrast, adding a strict schema or banning a previously valid pattern constrains the artifact even if the actor still lacks access to execute it.

## 3. What counts as progress, and diagnostic gaps and moves

Progress in operationalizing a methodology means closing gaps in the four-element actionability relation for a stated actor and setting, not piling on constraints or automating early.

Four diagnostic gaps locate where actionability fails:
1. **Mapping gap:** The text explains a domain without mapping conditions to discriminating interventions.
2. **Observability gap:** The methodology names conditions the actor cannot inspect in the target system.
3. **Interpreter gap:** The actor cannot follow the mapping closely enough for its distinctions to change selection.
4. **Capability gap:** The actor selects an intervention but lacks the operations, resources, or authority to apply it.

Four diagnostic moves address these gaps in order:
1. **Trace a concrete case:** Pair a stated actor, setting, and target state, and find where selection or execution stalls.
2. **Expose state before adding rules:** Fix observability gaps with diagnostics rather than extra prescriptions.
3. **Grant or wrap operations:** Fix capability gaps by supplying tools, permissions, or authority.
4. **Separate interpretation from compliance:** Constrain content, activation, or response—or codify—only when the interpretation space admits unwanted readings; otherwise improve legibility and triggers without narrowing valid choices.
