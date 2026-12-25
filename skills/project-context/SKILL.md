---
name: project-context
description: "Define, review, validate or maintain project standards and agent instructions. Cover coding and UI rules, rule discovery, terminology, decisions and recurring mistakes. Skip routine coding and checking a design or patch against existing rules."
---

# Project Context

Start with a decision a contributor might get wrong. Keep reviews, validation and proposals read-only unless changes are requested. For authorized updates, follow local conventions and edit the source that owns the rule. Exclude private data and transient status.

## Project standards

Keep the review focused on the requested rules and instructions. For broad reviews, use project conventions and the decisions a document governs to identify standards, regardless of filename. Consult related code, configuration and documents as evidence. Report material issues outside that scope separately without extending the audit to those sources.

- **Will the rules lead to the intended outcome?** Use [Standards](references/standards.md) to define requirements and exceptions, review trade-offs and gaps, validate with real scenarios, or revise and retire rules.
- **Will contributors find the rules in time?** Use [Project instructions](references/instructions.md) to set up, audit or refresh entry points, reading triggers and required checks. Ordinary coding sessions should find the applicable rules and checks before editing without invoking this Skill.

## Project knowledge

- **Domain language.** Define a term through a concrete example and the nearest concept it excludes. Preserve intentional differences between contexts.
- **Decision.** Distinguish intent, practice and proposals. Preserve the choice and why it was made. Record constraints, alternatives, consequences and reopening conditions that would change a future decision. Follow the project's decision history conventions and keep superseded reasoning traceable.
- **Recurring contributor mistake.** Use [Retrospective](references/retro.md) to distinguish missing guidance from a problem with the tools or workflow.

Report material changes or findings, unresolved conflicts and what remains unverified.
