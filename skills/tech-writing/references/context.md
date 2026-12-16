# Context and Glossary Documents

Never guess a file's role from the filename `CONTEXT.md`—inspect existing contents, references, and repo instructions before editing or creating it.

## Domain glossary shape

When the file owns canonical domain language, keep it compact:

```markdown
# <Context or domain name>

<1–2 sentences defining scope.>

## Language

**<Canonical term>**
<1–2 sentences defining the concept and boundary.>
_Avoid_: <ambiguous or deprecated aliases, when useful>
```

Include only product/domain-specific terms (not general programming vocabulary). Keep distinct bounded-context meanings explicit with translations rather than forcing one global term.

## Project context map shape

When the file serves as a current-truth orientation map for humans/agents, include only relevant pointers: purpose/scope, core domain entities, modules/responsibilities, key control/data flows, external stores/integrations, ownership boundaries, and evidenced repo conventions. Use real paths and symbols; link detailed designs, API docs, and READMEs rather than copying them.

## Preserve role, name, and single authority

- Keep current truth (`CONTEXT.md`) distinct from durable rationale (ADRs), intended changes (designs), and temporary progress (work plans).
- When context conflicts with code or an accepted decision, determine authority before editing (code shows implementation, not automatic business meaning); mark unresolved contradictions explicitly.
- Never rename `CONTEXT.md` ↔ `GLOSSARY.md` or change an existing file's role without authorization. Create a new file only when an existing README, design, or domain doc does not already own it.
