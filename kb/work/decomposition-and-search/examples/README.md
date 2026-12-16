# Mathematical relationships between learning processes

These are worked investigations for [System space, decomposition and learning](../system-space-decomposition-and-learning.md). Read them independently. They need not all use the same mathematics. A comparison can succeed by finding the precise point where an analogy fails.

| Comparison | What carries across? | Where does it stop? |
|---|---|---|
| [Mutation, crossover and a gradient](./mutation-and-the-multilinear-extension.md) | The gradient of the multilinear extension at a vertex gives every one-bit gain exactly. | Simultaneous changes introduce interactions. Changing coordinates can change which candidates get sampled together. |
| [Dependency tracing and backpropagation](./shared-parameters-and-paths.md) | Both combine contributions along paths in a computation, including paths from a shared parameter. | A possible influence, a local direction and a feasible repair are different conclusions. |
| [Local comparison and optimization](./direction-without-a-global-score.md) | A change can have a preferred direction without a global score. Some local scores even construct the next move. | Fitting a score to past transitions need neither reproduce open comparisons nor tell us what to try next. |

## Open comparisons

- **Recombination and search geometry.** Which offspring are available from two parents, and what is lost if we replace parentage by ordinary adjacency? Contrast independent crossover with inheriting linked blocks.
- **Diagnosis and constraint solving.** In the [quotation case](../what-does-a-diagnosis-change-about-search.md#a-case-where-the-distinction-matters), compare excluding faulty designs with deriving alternative upstream guarantees. Which consequences require a model of the interaction rather than a list of rejected combinations?
- **Concept formation and changes of coordinates.** When does a newly named distinction merely separate cases, and when does it also supply a way to vary one property while preserving another?

These are leads, not assignments or a list to complete before closing the workshop. Keep the examples as intellectual products; put any later experimental records under the applicable workflow, not here.
