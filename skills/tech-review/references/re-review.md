# Scoped re-review and final full review

Honor explicit scope. A request for a full review always covers the whole target, even after earlier reviews. For a request limited to named findings, check those and their effects, then report only that scope. Say if a full review is still pending.

## Verify a revision

By default, start with previous blockers and the changes since the last review. Include every finding the user requests, including nonblocking ones. “Recheck the previous report” includes all its findings. Being requested does not raise severity.

Match each item to the actual revision. Replay its example and report resolved, still open, rejected or unverified with evidence or reasons. Accept equivalent remedies. If the baseline or report is missing, state what the current evidence establishes and leave the delta unverified.

Treat the implementer's report as unverified claims about the code. Verify the claims against the diff. Design rationales in the report are claims too.

When a finding is disputed or a fix expands scope, [recheck the original finding](triage.md) against the requirements that applied before the fix. Even after implementation, a disproved premise warrants rejecting the finding. Distinguish that from an authorized decision to accept the risk. Leave inconclusive claims unverified.

Inspect the fix diff for new problems the fix itself introduced. Follow changed assumptions into dependent decisions and callers, even when their text or code is unchanged. Before recommending reversal, check for later decisions, published promises and caller dependencies. Report unrelated observations separately without extending this fix round.

For example, after changing the definition of "shipped", check the disputed cancellation example and the consumers of that definition. An untouched refund path that now issues two payments is in scope. An unrelated formatting issue in that file is not.

## Perform the final full review

Once the revisions are in place, complete a full review before giving overall approval. A clean first full review suffices. For a self-contained fix, one pass can cover both verification and full review.

Return to the original requirements and accepted decisions. Read the complete revised design or review the entire integrated change from the original base, including relevant uncommitted work. Check each requirement against the current result. Trace the combined acceptance paths for conflicting contracts, missing interactions, scope growth and accumulated complexity. Reassess deferred observations in that context.

## Close the review

Consolidate remaining corrections in one report. Apply [finding triage](triage.md) before deciding what needs another fix. Minor findings never enter the loop.

After fixes to final-review findings, verify the corrections, affected paths and any invalidated evidence. Repeat the full review if changes or new evidence undermine its overall conclusions, or the user requests it.

If disagreement persists on unchanged evidence, identify the observation or decision that would settle it. Keep blockers and missing required checks visible. When the approval criteria are met, state readiness and stop.

For handoffs, return the snapshot, findings, evidence and open decisions through the agreed channel.
