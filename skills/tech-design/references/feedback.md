# Evaluate design feedback

Separate the reported problem, the consequence of leaving it alone, and the proposed change. A correct diagnosis can come with an expensive or incorrect remedy. A request to assess a suggestion gives no permission to apply it.

## Establish the premise

**Revision.** Match the comment to the design revision, the original outcome and the affected contract. Check changed assumptions against today's sources, including any relevant unpublished work. For stale feedback, show what has already changed. A suggestion to add behavior outside the agreed scope is a proposed requirement. Identify who can authorize it.

**Reported scenario.** Reconstruct the reviewer's example. Check actual callers, supported versions, published commitments and the reason for the current design. An empty repository search cannot rule out external clients. If reviewers disagree, compare their assumptions on the same input. Agreement between reviewers can also hide a shared mistaken premise.

When a disputed fact can be settled cheaply, predict what each explanation would produce and use a focused example, trace or disposable probe within scope. If the evidence is unavailable, name the missing observation. Continue unaffected decisions.

## Decide what to change

Push back when:
- Suggestion breaks existing functionality
- Reviewer lacks full context
- Violates YAGNI (unused feature)
- Technically incorrect for this stack
- Legacy/compatibility reasons exist
- Conflicts with your human partner's architectural decisions

Check that the objection actually applies. Missing reviewer context may explain a suggestion without invalidating the underlying issue. Consider doing nothing, correcting the cause, or accepting only the part of the proposal that earns its cost. Explain material disagreements with evidence. If a choice changes business policy or reverses a user decision, present the consequences and recommendation for the user to decide.

For example, a reviewer proposes a distributed lock to prevent duplicate charges. Check whether two requests can reach the charge operation and whether the provider already enforces the same idempotency key. If retries generate a fresh key, fixing key ownership may solve the problem. If distinct workers can still charge independently, evaluate coordination at the boundary that can guarantee the invariant.

## Integrate the result

When exceptions accumulate, ask how the design would look if this constraint had been known at the start. For authorized document revisions, [integrate the accepted decisions](decisions.md). Keep the discussion in the response or existing review thread.

Replay the original outcome against the revised design as a whole. Lead with the decisions. Give brief reasons for each requested ruling and expand only tradeoffs that affect the design. For a handoff, use the existing shared project material to identify the revision, consequential rulings, evidence and any remaining decision. A solo exchange needs no separate record.
