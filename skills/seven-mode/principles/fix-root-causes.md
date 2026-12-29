# Fix root causes

The root cause is the first place the system did something it should not do, or failed to handle a state it should handle.

**Ask whether the state that triggered the symptom is legitimate.** If it is, handle it where the code broke. If it should never exist, a check there hides the bug, so find what produced it. Guards, retries, swallowed errors, clamped values, and discarded state are the usual ways to hide a bug.

- Optional lookup returns no record → handle the empty result at the caller.
- A completed report lacks its required file → trace creation and the decision to mark it complete.
- Missing tenant ID after mandatory resolution → trace where it was lost.

Preserve required validation at trust boundaries.
