# Finding triage

## Verify a claim before grading it

Apply [Code and project standards](code.md) to rule violations, even without runtime failure. For behavioral claims, check reachability.

Is a finding real? If a finding alleges (or implies) some unwanted code behavior, can that behavior actually occur at the cited file and line? Can the program ever reach the state that makes this behavior occur? Is the alleged behavior actually unwanted?

Read beyond the changed lines -- follow callers, guards upstream, etc -- try to get a definite yes or no answer.

A finding that says "this throws / crashes when X" is only real if you can show that X happens. An assert or throw on a state the program can never reach is defensive programming, not a defect. Ignoring corner cases for simplicity may be intentional.

Do not decide about finding B because it's similar to finding A you've already looked into. This shortcut only works when both findings cite the exact same behavior at the exact same file/line.

Do not bring into claim verification any notion of how severe, how rare, or how fixable the alleged outcome is - only whether it can happen or not.

A trace through contracts and control flow can establish reachability without a live failure. For designs, show conflicting outcomes permitted by the text, or an example that violates a requirement. For a missing test, identify what defect could pass undetected and whether the agreed acceptance evidence actually depends on that check.

When evidence is inconclusive, state what would settle it and the consequence if confirmed. Missing access to a client leaves a compatibility question. A published promise can establish a compatibility obligation even when that client is absent.

## Separate consequence from remedy

What would a single occurrence of the bad outcome do to an end user or a developer? How tolerable is it?

For developer-only problems (inconsistent design, eroded invariants, duplicated sources of truth etc): a vague "this is messy" is not a severity; name where it will cause trouble -- e.g., which caller will diverge, which rule will break, or how will it hurt code readability/comprehension. If you can't, think whether this is still a real finding, and consider the severity as "low".

- `high` -- data loss or corruption, a security exposure, a silently wrong result, or a path broken with no workaround.
- `medium` -- broken or wrong, but noticed and worked around, or limited in reach.
- `low` -- cosmetic or a minor inconvenience.

A rare data-loss path still has high impact. Assess the cost and side effects of a proposed remedy separately. An expensive fix does not make the outcome less severe.

For discretionary improvements, apply this filter after checking for explicit requirements.

Reject a `low` finding if it would be rarely visible to a user or developer, and the fix creates extra complexity - anything more than a direct correction or deletion.

For example, a one-frame alignment jump during a rare resize may not justify a second layout engine. A direct style correction could still be worthwhile. If the jump hides the only confirmation button, reassess the impact.

## Decide whether the work can proceed

- **Block** for a verified material defect, a missed requirement, or a concrete regression that makes the result unsafe to rely on. A required acceptance check that cannot be verified leaves readiness unresolved. Explain the evidence gap without claiming a product defect.
- **Escalate a decision** when different legitimate outcomes depend on user intent. Recommend one and state which part depends on it. A review suggestion alone cannot expand the contract.
- **Keep optional** minor improvements and preferences. Drop disproved claims. Separate unrelated pre-existing issues from regressions. A change that newly exposes an old defect still needs review.

Across reports, verify each claim on the same revision before grouping by cause. Preserve distinct consequences and the highest supported impact. Resolve disagreement by evidence regardless of votes. Judge fixes separately.

Apply this standard once requirements and material risks are addressed. Approval grants no merge authority.

**The approval standard:** Approve a change when it definitely improves overall code health, even if it isn't perfect. Perfect code doesn't exist — the goal is continuous improvement. Don't block a change because it isn't exactly how you would have written it. If it improves the codebase and follows the project's conventions, approve it.
