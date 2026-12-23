# Writing an executable plan

Write implementation plans for an engineer who has not seen this codebase or this spec. Assume they write idiomatic code in the project's language once they know the exact interface and the exact test, and that they will make a reasonable choice wherever the plan leaves one open. What they cannot know is what you decided: which files, which names and signatures, which values from the spec, which tests prove each task. Document those.

## Keep common decisions in one place

Link authoritative design and project rules by section. Preserve exact constraints and exceptions shared across tasks.

```markdown
## Global Constraints

[The spec's project-wide requirements — version floors, dependency limits,
naming and copy rules, platform requirements — one line each, with exact
values copied verbatim from the spec. Every task's requirements implicitly
include this section.]
```

Use stable contract references for a backlog. For immediate work, verify paths, tests and shared write targets against the checkout. Identify the revision if inputs can differ.

## Cross-task interfaces

An earlier position in a list creates no dependency. Where tasks share a boundary, use the agreed names and types.

```markdown
**Interfaces:**
- Consumes: [what this task uses from earlier tasks — exact signatures]
- Produces: [what later tasks rely on — exact function names, parameter
  and return types. A task's implementer sees only their own task; this
  block is how they learn the names and types neighboring tasks use.]
```

If guessing would invalidate downstream work, name the decision or probe needed first.

A plan is the set of decisions the implementer cannot make alone. A plan
longer than the code it describes has written the code instead. Lines that
decide nothing ("TBD", "handle edge cases", "add appropriate validation",
"write tests for the above", a type or function no task defines) are the
opposite failure, and the self-review catches both.

Give known check commands, prerequisites and expected signals. Use the actual surface for interaction checks and a baseline and threshold for performance requirements.

## Example of a shared contract

The CSV export and preview must distinguish null from an empty string. In this example the agreed fixture in `docs/export.md` uses `a,,b` for a null middle field and `a,"",b` for an empty string. Both tasks use that fixture.

- **Encoder** under `src/csv/`. Follow the encoding section in `docs/backend.md`. Check the exact bytes for both values and preserve UTF-8 without a BOM.
- **Preview** under `src/preview/`. Follow the empty-value rules in `docs/ui.md`. Feed the fixture into the component and check that only the null field shows the agreed placeholder.
- **Integration** requires both results. Feed actual encoder bytes into preview and compare both rendered cases with the agreed example. A parser that discards quoting can pass an encoder-only check and still collapse both values.

Encoder and preview can proceed in parallel once the fixture and contract are settled. If the fixture changes, settle it first.

## Check task boundaries

Match signatures, types and property names across tasks. A function called `clearLayers()` in Task 3 but `clearFullLayers()` in Task 7 is a bug.

For each input class or failure mode the spec implies, is there a task whose tests exercise it? Attach gaps to the owning task.

If code blocks are most of the document, replace bodies with signatures, test names and assertions, and check that each step is still unambiguous.

Can someone start and verify a task using only its references?
