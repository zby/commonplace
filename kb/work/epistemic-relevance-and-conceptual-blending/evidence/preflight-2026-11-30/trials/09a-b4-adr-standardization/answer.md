# Reviewing whether an ADR is well-justified

A well-justified ADR lets a later team reconstruct why the recorded choice fit the problem, what would make it worth revisiting, and how to act on it. Progress is not simply producing more ADRs or declaring a platform default. It is reducing repeated design work: teams can find a relevant decision, recognize whether its conditions apply, adopt the shared component, and follow a supported migration path. An exception can be sound progress when the ADR explains a real local constraint and makes its limits clear.

Review the record against these questions:

- **Is the problem specific?** Does Context name the recurring pressure, constraints, and affected consumers? Is the claimed need supported by evidence where evidence would distinguish the options?
- **Does the choice follow from the reasons?** Does Decision state the choice plainly? Does Considered alternatives explain why plausible options lost, including the platform default, bespoke approaches, and deliberate free choices? “None developed” is honest, but signals that the decision may not have compared viable paths.
- **Can teams tell whether it applies?** Do Consequences state benefits, costs, risks, and the conditions beyond which the decision is untested? Does the record distinguish a company-wide requirement from a default or a local exception?
- **Can teams find and use it?** Is the ADR reachable from the relevant platform documentation or decision index, with a discriminating title and links? Does it name what consumes the decision and how strongly? If adoption requires a change, is there an implementation or migration guide that identifies prerequisites, steps, ownership, and a route for blocked teams?
- **Can the decision be checked later?** Are success signals and review triggers concrete enough to tell whether reuse is improving or the rationale has failed? Are implementation details and migration steps kept in maintained guidance, while the ADR retains the reasons needed to reconsider the choice?

A strong ADR connects a real constraint to a justified choice, exposes its trade-offs and scope, and gives teams a findable path from decision to adoption. Ask for revision when a reviewer must infer any of those links.
