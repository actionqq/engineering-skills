---
name: project-goals
description: "Define or assess project and subsystem outcomes, measures and tradeoffs. Separate established goals from proposals."
---

# Project goals

What should improve for whom, and what must still hold? Define or assess success for the requested project or subsystem. An agreed goal can be used directly during implementation. Revisit it only when the task or new evidence calls it into question.

## Find the outcome

Start with the user's priorities, accepted decisions and actual path through the product. Separate an established commitment from a proposed goal. A dashboard, a test or the current implementation can reveal what gets measured without establishing what users value.

Trace the contribution of a subsystem to the whole. A build service produces an image. The operator needs to run the intended workload on the target host. A valid build and a failed launch can coexist. Keep the build result and identify the missing release evidence.

## What would count as success?

- **Observable behavior** → name the actor, conditions and result. A saved export should reopen with the same values in the consuming application. A download notification alone leaves that open.
- **Measured improvement** → identify the baseline, population, unit and observation window that make the comparison meaningful. Include failures and unfinished work. Ask how the number could improve while the user fares worse. Shorter queue time achieved by rejecting slow jobs is one such case.
- **Constraint** → name the behavior that must survive. A faster rollout that invalidates the last working environment may violate a recovery requirement. Test the proposed measure against that case.

Use an example or invariant where a number adds little. Never invent a target or silently turn a proposed metric into a release gate. When a [prior result](../principle-match-evidence/SKILL.md) is unavailable or incomparable, keep the baseline unknown.

## Resolve tradeoffs

Use the project's [accepted priorities](../project-context/references/design-principles.md) to decide which outcome wins. If two legitimate priorities conflict and no decision exists, show the case where they diverge and ask only for the choice that matters. Keep independent goals usable.

Return the outcome, how to tell, and any material limits or unresolved tradeoff. For an assessment, distinguish observed results from missing evidence. Stop at the requested recommendation. Only update the owning project record when authorized. No new goals file, experiment or implementation is required.
