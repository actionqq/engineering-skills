# Retrospective

Compare actual incidents, review corrections or failed checks. Identify the first decision that went wrong in each and what evidence was available at that time. Similar symptoms can have different causes. A single report can justify a fix without establishing a recurring pattern.

If the rule was missing or hard to find, trace the [project instructions](instructions.md) to the point of use. If the agent saw the rule and still missed it, investigate the API, defaults and feedback loop before adding a reminder. Check the repository's own commands and CI first. A check that exists but never runs needs wiring or repair.

## Choose where to prevent a recurring error

Use the first effective, proportionate option. In an audit these are recommendations only. A documentation task does not authorize code changes, CI edits or removal of tests.

1. **Eliminate it with architecture.** Give each piece of state one owner and each task one supported way. Hide internals so the wrong import fails. Replace hand-synced lists with one source of truth. Delete old ways and dead code an agent would copy.
2. **Enforce it with types so the bad state can't be written.** If bad code still compiles, add a lint or CI check whose error names the file, type, or function to use instead. If the pattern is already common, fail only when a change adds more.
3. **Test the behavior.** Fix or delete any test that still passes when the behavior it checks breaks, or that fails when only the internals change.
4. **Write docs or agent rules last, only for judgment calls.** Nothing fails when an agent skips them.

If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode. Put it where the decision is made. Explain why the example fails and which nearby case is legitimate.

Narrow the rule to preserve legitimate exceptions. Keep the instruction until the replacement is actually effective. Preserve the behavior covered by any check being replaced.

For example, several clients might forget to scope a cache key by tenant. Trace how they construct it. If every caller reassembles the fields, a key constructor with an explicit tenant input can remove the repeated decision. If only an import path lacks tenant context, investigate that boundary first.

Replay a real failure and a neighboring valid case against the proposed change. Describe the expected prevention, false positives and cost. Apply only the changes within scope. When the evidence does not justify a project-wide rule, keep the lesson local.
