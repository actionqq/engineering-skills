# Durable project decisions

Look for a choice contributors will face again. What did this project decide to protect, and what cost did it accept? Trace the answer to an accepted design, binding contract or explicit owner decision. Repeated code or one successful fix can suggest a candidate. Label it as proposed until its authority is clear.

## Where would the answer change?

State the condition, preferred outcome and reason together. Find a nearby case where the same action would be wrong. Keep a narrow decision local when the evidence only covers one subsystem.

For example, a service lets the user decide when to start a new analysis conversation. A specific missing-conversation response clears the stale identifier and waits for a new submission. A missing workflow can also return 404 and must keep the identifier. An expired upload may have its own one-repair allowance. Generalizing this to “retry all failures” or “never retry” loses the deciding distinction.

The general [replay check](../../principle-safe-replay/SKILL.md) asks what already happened and whether repeating is safe. The project's separate decision is who may start a new conversation. Technical feasibility cannot grant that permission.

## Keep it usable

Try the rule on an earlier incident and a valid neighboring case. If both actions still fit the wording, add the missing condition. If a reliable check already enforces it, preserve the rationale and the route to that check.

When asked to update guidance, [retain the decisive exception](../../principle-preserve-decisions/SKILL.md) in the existing standard or decision record. Link it where a contributor needs it. Leave project facts in the project. A new counterexample can justify reopening a decision, subject to the owner's authority.
