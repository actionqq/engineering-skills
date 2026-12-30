---
name: project-context
description: "Define, review or maintain project principles, rules, terminology, decisions and agent instructions."
---

# Project context

Use this workflow when the rules themselves are in scope. For routine implementation or review, apply existing rules directly.

Start with a decision a contributor might get wrong. Keep reviews, validation and proposals read-only unless changes are requested.

## Which guidance is in scope?

- **Specific rule** → stay with the requested rule and its necessary references.
- **Broad audit** → identify standards by project conventions and the decisions they govern, regardless of filename.

Use code, configuration and related documents as evidence. Flag material issues outside the scope separately without extending the audit to those sources.

## What could go wrong?

- **Recurring tradeoff** → [recover the project's design principle](references/design-principles.md). Distinguish accepted decisions from proposals. If the question is how to judge project or subsystem success, [define the outcome](../project-goals/SKILL.md).
- **Rule quality** → [review the standard](references/standards.md). Define requirements and exceptions, weigh trade-offs, validate with real scenarios, or revise and retire rules.
- **Testing requirements** → [identify which failures they expose](../principle-test-behavior/SKILL.md).
- **Rule discovery** → [check project instructions](references/instructions.md), reading triggers and required checks. Ordinary coding sessions should find them before editing without invoking this Skill.
- **Ambiguous term** → give an example and the nearest concept it excludes. Preserve intentional differences between contexts.
- **Decision history** → distinguish intent, practice and proposals. [Preserve the decision](../principle-preserve-decisions/SKILL.md) and the consequences that change future work.
- **Recurring mistake** → [trace the cause](references/retro.md) to guidance, tools or workflow.

For audits, lead with the verdict and group findings by the decision at risk. Cite the governing passage and the case that changes the answer. Omit recaps of unchanged rules unless requested.

For authorized updates, follow local conventions and edit the source that owns the rule. Exclude private data and transient status. Report material changes, unresolved conflicts and verification gaps.
