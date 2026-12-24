# Retrospective

Compare actual incidents, review corrections or failed checks. Identify the first decision that went wrong in each and what evidence was available at that time. Similar symptoms can have different causes. A single report can justify a fix without establishing a recurring pattern.

If the guidance was hard to find, trace the [project instructions](instructions.md) to the point of use. If a rule was missing or following it produced the wrong result, review the [standard](standards.md). If the agent knew the rule and missed it, investigate the API, defaults and feedback loop before adding a reminder. Check the repository's own commands and CI first. A check that exists but never runs needs wiring or repair.

## Choose where to prevent a recurring error

Use the first effective, proportionate option within the project's compatibility and enforcement requirements. Retire an old path only after accounting for its consumers. In an audit these are recommendations only. A documentation task does not authorize code changes, CI edits or removal of tests.

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more. This incremental check applies only when the project permits phased cleanup. Where full compliance is required, include existing violations.
3. **Test the behavior.** Prove each new check fails on a real past mistake. Preserve other behavior the existing tests protect.

**Document what contributors still need even after automation.** A check can reject an import without telling a contributor which public API to use. Put that route in the diagnostic or where the choice is made. Keep the reason and legitimate exceptions accessible.

If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode. Explain why the example fails and which nearby case is legitimate. Keep the instruction until the replacement is actually effective.

For example, several clients might forget to scope a cache key by tenant. Trace how they construct it. If every caller reassembles the fields, a key constructor with an explicit tenant input can remove the repeated decision. If only an import path lacks tenant context, investigate that boundary first.

Replay a real failure and a neighboring valid case against the proposed change. Describe the expected prevention, false positives and cost. Apply only the changes within scope. When the evidence does not justify a project-wide rule, keep the lesson local.
