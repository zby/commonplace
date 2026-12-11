# Operationalizing, Executing, and Automating a Methodology

## 1. Operationalizing, executing, and automating

A **methodology** maps represented conditions to a prescription, exclusion, ranking, or evaluation criterion. **Operationalizing** a methodology establishes the four-element relation that makes it **actionable** for a named actor in a stated setting: an intervention-relevant mapping, an actor (with any interpreter it relies on) able to follow its distinctions, available operations backed by access, resources, and authority, and a reachable target system.

**Executing** a methodology means using an already-actionable relation in a concrete case: observing conditions, selecting an intervention via the mapping, and acting on the target system. **Automating** the work shifts execution from a human or model interpreter to deterministic software, often by **codifying** rules into fixed symbolic checks or scripts.

These three come apart by counterexample. A team can operationalize a review methodology—by defining evaluation criteria and granting repository permissions—before anyone executes a review. An engineer can execute a methodology manually every day without automating it. Conversely, a migration script can automate a task without operationalizing a methodology if it runs one fixed procedure and offers no mapping that discriminates among interventions.

## 2. Becoming more operational without becoming more constraining

**Constraining** commits choices in a retained artifact that narrow its **interpretation space**—which readings or behaviors are valid—or rank within it along content, activation, or response. A methodology becomes more operational without becoming more constraining whenever improvements strengthen the four actionability elements while leaving valid readings unchanged:

- **Expanding available operations and access**: granting permissions, tools, or interfaces lets an actor reach the target system without invalidating any previously valid interpretation of the guidance.
- **Improving observability and legibility**: adding diagnostics, state summaries, or clearer organization helps the actor detect which conditions hold. Making an artifact shorter or easier to navigate is not constraining unless it invalidates or down-ranks a previously valid reading.
- **Broadening transfer across settings**: generalizing preconditions so the same guidance applies across multiple target systems or consuming projects increases actionability without narrowing valid responses.

For example, giving an agent read-write repository access makes an existing architecture methodology actionable in that setting, yet every valid reading of what constitutes a good interface remains intact.

## 3. What counts as progress and how to diagnose gaps

Progress in operationalizing a methodology is an increase in **actionability** and **methodological reach**: more target situations and open-ended problem classes come under reusable guidance that a named actor can apply. Turning guidance into rigid, single-task automation is not operationalization progress if it locks the method to one narrow workflow and forces maintainers to invent new guidance for every adjacent problem.

Diagnosing operationalization means checking where the four-element relation breaks down and applying the matching move:

- **Non-discriminating mapping**: guidance explains a domain but supplies no condition-to-intervention mapping. *Move*: add explicit prescriptions, exclusions, rankings, or evaluation criteria.
- **Observability gap**: the actor cannot determine which represented conditions hold in the target system. *Move*: provide inspection operations or structured state representations.
- **Operations or authority gap**: the actor can select an intervention but lacks the access, tools, or authority to perform it. *Move*: provision operations, permissions, or a capable interpreter.
- **Scope gap**: the setup works only for one local artifact type or workflow. *Move*: abstract preconditions and operations so the methodology transfers across problem classes without brittle one-task scripts.
