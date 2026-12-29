# Test behavior

Judge a test against two imagined edits.

- **Break the behavior.** Would the assertion catch a plausible violation of this specific promise?
- **Change the internals.** Would a private refactor that preserves the promise leave it green?

Derive the expected result independently. What another service receives can be observable behavior even when a private helper call is incidental.

**Errors.** Assert the distinction the caller relies on. Suppose a client clears a saved conversation only for a 404 containing `Conversation Not Exists`. A missing workflow can also return 404. Check that the client keeps the conversation in that case. Match message text only when the contract depends on it.

## Which failure escapes existing coverage?

**Masking.** If a keyword already excludes every row of the wrong type, deleting the type filter still passes. Give a wrong-type row the same keyword and retain a matching row. Strengthening that fixture may close the gap without another test.

**Coverage across layers.** Suppose a dispatcher distinguishes the two 404s in tests and the receiver handles both values of the clear flag in separate tests. What could still go wrong? If an adapter can silently drop the flag, check that boundary. If the existing path already exercises it, another end-to-end scenario may add nothing.

**Negative assertions.** Could an implementation that always refuses, ignores or skips the operation pass? Ignoring a stale response proves little if the current response never updates the view. Look for existing proof that the current result appears. One sequence can often demonstrate both outcomes.

## What should stay?

- **Required or requested tests** → honor them.
- **Optional coverage** → reuse or strengthen an existing check first. Add a case for a distinct risk worth protecting over time. A temporary replay may answer a one-off question.
- **Replacement** → compare what the old tests still catch. Preserve unique boundaries, fast feedback and useful fault localization. A checkout integration test need not replace a table of rounding boundaries. Consolidate within scope only when protection is redundant and upkeep has a real cost.
