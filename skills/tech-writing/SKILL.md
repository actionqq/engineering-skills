---
name: tech-writing
description: Use when creating, editing, or restructuring developer-facing technical documents (READMEs, guides, references, settled design docs, ADRs, context/glossary files, PR/release writeups, or formatting existing review/research reports) where the technical substance is already established or verifiable from repo evidence.
---

# Technical Writing

Turn established technical substance into clear, skimmable, accurate documentation. Match the target repo's language and terminology (otherwise follow the user's language).

## Resolve format precedence first

Apply in order:
1. User's explicit format or file boundary;
2. Repo's existing template, style guide, neighboring docs, or generator;
3. All matching references below (combine when relevant, e.g., ADR + plain language; do not force a template onto a repo that already has one):

| Artifact or need | Read |
|---|---|
| General style, README, guide, tutorial, reference, explanation, or prose edit | [Writing and document structure](references/style.md) |
| Plain language for non-native/cross-functional readers, localization, or requested controlled English | [Plain technical language](references/plain-language.md) |
| Settled technical design, proposal, spec, or RFC | [Technical design documents](references/design-doc.md) |
| Architecture decision record (ADR) | [Architecture decision records](references/adr.md) |
| `CONTEXT.md`, glossary, or project orientation doc | [Context and glossary documents](references/context.md) |
| Formatting or editing already-established review findings | [Review reports](references/review-report.md) |

## Core rules

- **Verify material claims against the closest authority.** Check source/config for current behavior, accepted ADRs for durable rationale, active designs for intended behavior, and real command output for runnable examples. Mark non-runnable snippets as fragments; never fabricate versions, status, metrics, owners, or test results.
- **Use exact project language.** Keep literal symbols, paths, flags, commands, and domain terms—never rotate synonyms for variety.
- **Keep history and current truth separate.** Never rewrite an accepted ADR to look retroactively updated or treat obsolete details as current behavior.
- **Preserve task ownership and read-only scope.** Write directly when substance is settled or verifiable from repo evidence. Keep writing-review or feedback-only requests read-only unless edits are requested. Surface unresolved engineering decisions, missing research facts, or unverified defects instead of inventing answers or forcing unnecessary ceremonies.
- **Write for the cold reader.** Cut empty ceremonial headings, link to single maintained owners instead of duplicating changing facts, and avoid spawning multi-file doc sets when one artifact suffices. Reread once as a cold reader to verify terminology, links, status honesty, and findability.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Artifacts:** files created or edited (or review feedback when read-only)
- **Verification & limits:** links/commands/claims checked, unverified claims marked as limits, and any reversible choices made
