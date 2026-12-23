# Scoped and final review

## Verify a revision

Cover previous blockers and every finding the user requests, including nonblocking ones. “Recheck the previous report” includes all its findings. If asked to verify only named items, limit the review to those and their effects. Being requested does not raise severity.

Match each item to the actual revision. Replay its example and report resolved, still open, rejected or unverified with evidence or reasons. Accept equivalent remedies. Rejection needs a disproved premise or an authorized tradeoff. If the baseline or report is missing, state what the current evidence establishes and leave the delta unverified.

Check for new breakage through affected callers. Keep unrelated discoveries separate.

For example, after changing the definition of "shipped", check the disputed cancellation example and the consumers of that definition. An untouched refund path that now issues two payments is in scope. An unrelated formatting issue in that file is not.

## Check the combined result

Honor full-review requests even after prior reviews. A targeted check alone leaves overall readiness open. Otherwise, after the last scoped fix, review the complete design or integrated change against its original goal and base, including relevant uncommitted work. One pass can suffice for a self-contained fix.

Follow the acceptance path for conflicting contracts, missing interactions, scope growth and accumulated complexity. Individual passes cannot establish integration. Revisit deferred findings if their impact changed.

Consolidate remaining corrections. After fixes, recheck their effects and invalidated overall evidence. Reopen the broader assessment when its basis changes. Repeated disagreement on unchanged evidence calls for a ruling or a discriminating observation. Keep unresolved blockers visible.

For handoffs, return the snapshot, findings, evidence and open decisions through the agreed channel.
