# Architecture Decision Records

Use the repo's existing ADR directory, numbering, status terms, and template first. An ADR records durable rationale for a consequential, costly-to-reverse, or non-obvious choice—never routine implementation details or delivery tracking.

## Default format (Nygard core)

```markdown
# <Decision-oriented title>

**Status:** <proposed | accepted | rejected | deprecated | superseded>
**Date:** <YYYY-MM-DD>

## Context

<Forces, constraints, and problem requiring a decision.>

## Decision

<Chosen approach and decisive reason.>

## Consequences

<Key benefits, costs, constraints, and follow-on effects.>
```

- Keep titles as direct statements or noun phrases, not questions.
- Scale structure to stakes: one paragraph is fine for a tiny durable choice; add MADR-style drivers and considered options only when serious alternatives would otherwise be reopened (represent rejected options fairly).

## Preserve history and boundaries

- One coherent decision per ADR; link active designs, plans, or verification records instead of copying task lists or test matrices into the ADR.
- Preserve original rationale; date later addenda. On replacement, follow local supersession rules and cross-link old ↔ new (`superseded` when replaced; `deprecated` when retired with no replacement).
- Keep **decision status**, **implementation progress**, and **verification evidence** separate (code existing ≠ accepted; test failing ≠ rejected). Define project-specific terms or link the owning glossary.
