# Project standards in a handoff

## Coordinator

Send shared constraints to every affected worker, even without a written plan.

```markdown
## Global Constraints

[The spec's project-wide requirements — version floors, dependency limits,
naming and copy rules, platform requirements — one line each, with exact
values copied verbatim from the spec. Every task's requirements implicitly
include this section.]
```

Give project-relative paths and sections for instructions, standards, exceptions and design at the agreed revision. Say what required checks must demonstrate. Supply authorized excerpts for inaccessible inputs or flag the gap.

## Worker

Before editing, read and follow the project, directory and referenced rules in the actual checkout. Recheck scope and rules when crossing paths. Compare local examples with the relevant tests and interfaces. Examples may be stale. Report missing or conflicting requirements to the coordinator and continue unaffected work.

Verify the diff against the assigned scope and constraints. Run the required checks without weakening them. Return the artifact, sources, observed results, deviations and gaps.

## Integration

Recheck evidence invalidated by changed rules or assignments. An encoder and preview can each pass their own tests while disagreeing on how an empty field is represented.
