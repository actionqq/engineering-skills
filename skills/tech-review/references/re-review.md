# Scoped re-review and final full review

## What did the user ask to revisit?

- **Review limited to named findings** → check those and their effects. Report only that scope.
- **Previous report** → cover every finding, including nonblocking ones. Inclusion does not raise severity.
- **Full review** → cover the entire target even after earlier reviews. Recheck known blockers in that context. For an independent opinion, form the initial verdict before consulting earlier findings.
- **No scope specified** → start with previous blockers and the changes since the last review.

Mention a pending full review only if required or relevant to an overall approval request.

## Verify a revision

Match each item to the actual revision. Use the surface at issue. Replay a disputed example against the design, follow a repaired link to its intended section or trace the changed execution path. Give the verdict and evidence for each item. Distinguish resolved, partly resolved, still open, rejected and unverified claims. Accept equivalent remedies. If the baseline or report is missing, state what the current evidence establishes and leave the delta unverified.

Treat the implementer's report as unverified claims about the code. Verify the claims against the diff. Design rationales in the report are claims too.

**Disputed premise or expanded fix** → [recheck the original finding](triage.md) against the requirements that applied before the fix. Even after implementation, a disproved premise warrants rejecting the finding. Distinguish that from an authorized decision to accept the risk. Leave inconclusive claims unverified.

Inspect the fix diff for new problems the fix itself introduced. Follow changed assumptions into dependent decisions and callers, even when their text or code is unchanged.

Before recommending reversal, check for later decisions, published promises and caller dependencies. Leave unrelated observations out of a scoped recheck.

For example, after changing the definition of "shipped", check the disputed cancellation example and the consumers of that definition. An untouched refund path that now issues two payments is in scope. An unrelated formatting issue in that file is not.

## Perform the final full review

Once the revisions are in place, complete a full review before giving overall approval. A clean first full review suffices. For a self-contained fix, one pass can cover both verification and full review.

Return to the original requirements and accepted decisions. Read the complete revised design or review the entire integrated change from the original base, including relevant uncommitted work. Check each requirement against the current result. Trace the combined acceptance paths for conflicting contracts, missing interactions, scope growth and accumulated complexity. Reassess deferred observations in that context.

## Close the review

Apply [finding triage](triage.md) against the same acceptance criteria unless an authorized decision changed them. Reopen a settled tradeoff only when a changed constraint or concrete counterexample undermines it. Report a newly proven defect in scope even if earlier passes missed it.

After fixes to final-review findings, verify the corrections, affected paths and any invalidated evidence. Repeat the full review if changes or new evidence undermine its overall conclusions, or the user requests it.

If disagreement persists on unchanged evidence, identify the observation or decision that would settle it. Keep blockers and missing required checks visible. When the approval criteria are met, state readiness and stop.

For handoffs, return the snapshot, findings, evidence and open decisions through the agreed channel.
