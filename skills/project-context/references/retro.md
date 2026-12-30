# Retrospective

Compare actual incidents, review corrections or failed checks. Identify the first decision that went wrong in each and what evidence was available at that time. Similar symptoms can have different causes. A single report can justify a fix without establishing a recurring pattern.

- Guidance hard to find → trace [project instructions](instructions.md) to the point of use.
- Rule missing or misleading → review the [standard](standards.md).
- Rule known but missed → investigate the API, defaults and feedback loop before adding a reminder.

Check the repository's own commands and CI first. A check that exists but never runs needs wiring or repair.

## Choose where to prevent a recurring error

Choose the least costly effective intervention. A corrected example, default or pointer may be enough. Treat these as alternatives. An audit yields recommendations, and a documentation change grants no permission to edit code, CI or tests.

- **Ownership.** If several callers must reconstruct the same invariant, consider one owner or a type that prevents invalid combinations. Account for existing consumers before retiring a path.
- **Mechanical checks.** Consider lint or CI when the mistake recurs or is costly, the violation is reliably detectable and false positives are tolerable. Point to the correct API in the diagnostic. Limit enforcement to new violations only when the project permits phased cleanup.
- **Behavior.** If the failure depends on how the parts interact, exercise that path. Prove each new check fails on a real past mistake. Preserve other behavior the existing tests protect.

**Document what contributors still need even after automation.** A check can reject an import without telling a contributor which public API to use. Put that route in the diagnostic or where the choice is made. Keep the reason and legitimate exceptions accessible.

If a recurring consequential decision needs judgment and contributors missed the relevant guidance, make the instruction more prominent and add an example of the failure mode. Explain why the example fails and which nearby case is legitimate. Keep the instruction until the replacement is actually effective.

For example, several clients might forget to scope a cache key by tenant. Trace how they construct it. If every caller reassembles the fields, a key constructor with an explicit tenant input can remove the repeated decision. If only an import path lacks tenant context, investigate that boundary first.

## Would the change have prevented the mistake?

Replay a real failure and a neighboring valid case against the proposed change. Describe the expected prevention, false positives and cost. Apply only the changes within scope. When the evidence does not justify a project-wide rule, keep the lesson local.
