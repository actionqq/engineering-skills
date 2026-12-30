# Keep decisions clear

Write for someone implementing or verifying the design without the review thread. Retain the example that distinguishes the accepted decision from a plausible alternative.

## Amend the decision in place

Update the owning passage, retaining existing decision IDs and links. Replace obsolete wording and reconcile dependent contracts, examples and acceptance criteria. Merge duplicated statements into one authoritative account. Link to the relevant section or existing schema when another reader needs the detail. Respect the project's history and supersession conventions for formal records.

A claim is **load-bearing** if any consumer (downstream skill, implementing agent, verification pass) would change a decision without it.

Keep surprising constraints and decisive evidence or a stable source beside the decision so readers can tell when the tradeoff changes. If only a review comment explains why, move its rationale into the decision.

## How much rationale to keep

A short paragraph on context, choice and reason often suffices. Use the same judgment for an inline decision as for an architecture decision record (ADR). This does not require creating a separate file.

- **Considered Options**: only when the rejected alternatives are worth remembering
- **Consequences**: only when non-obvious downstream effects need to be called out

For example, “Retry with the original key” loses the boundary that makes retries safe. A useful decision might read “Reuse the payment key on retries within the provider's 24-hour deduplication window. After that, reconcile the earlier charge before retrying because the provider may treat the key as new.” Keep the source for the window. Omit the sequence of review comments that produced the rule.

## Check the affected text against its sources

1. Mark the details that must survive the edit: names, numbers and units, commands, paths, links, conditions, trade-offs, and uncertainty. Check them against the available code and decision context; flag anything you cannot substantiate.
2. Do not replace an unsupported claim with an invented example or a stronger guarantee. Keep necessary technical repetition and the project's established terminology.
3. Compare the edited document with the original and its sources. Restore any lost qualifier or caveat, verify command and code examples still work as documented, and explain any unresolved factual question rather than polishing it away.

Preserve agreed changes. Flag what missing versions or sources prevent you from verifying.
