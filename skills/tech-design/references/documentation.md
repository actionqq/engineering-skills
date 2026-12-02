# Design Documentation

Use when design work creates or revises a maintained design doc, ADR, or context artifact.

## Respect local conventions first

- Follow the user's file boundary and the repo's existing design/RFC/ADR/context templates, metadata, and naming conventions before any fallback.
- Edit the current design in place by default. Propose a split only when independent maintenance justifies it; get agreement outside existing authorization, keep the original entrypoint, and update links.

## Keep the document decision-complete (no empty ceremony)

Without a local template, include only sections carrying real decisions:
- **Context & scope:** problem, relevant current state, goals, non-goals;
- **Decisions:** chosen/proposed approach and consequential trade-offs;
- **Behavior & boundaries:** contracts, ownership, lifecycle, failure, compatibility, or migration semantics that matter;
- **Verification & open items:** verification path, risks, blockers, and unresolved questions.

Add architecture, data model, API, concurrency, security, perf, observability, or alternatives sections only when they hold real decisions. Keep detailed task breakdown in the plan.

## Carry prototype decisions without pasting demos

When a prototype settled a consequential detail precisely (state transition, type, schema, or brief pseudocode—e.g., retaining an editable draft after retry failure), copy that decision-bearing fragment into the design with its source, assumptions, and actual status (`proposed` / `accepted`). Mark simulated effects separately; leave the demo scaffolding behind.

## Match artifact role and keep truth separate

- **ADR:** compact `Context / Decision / Consequences` + visible decision status (add alternatives only when their rejection matters); durable rationale only, not task tracking.
- **`CONTEXT.md` / glossary:** honor the repo's defined role; link detailed designs/ADRs instead of duplicating them.
- Use exact project symbols, paths, and one term per concept. Never write planned behavior as implemented fact or implemented behavior as future intent. Replace vague phrases ("handle errors") with actor, condition, and observable recovery so the artifact stands on its own without the chat history.
