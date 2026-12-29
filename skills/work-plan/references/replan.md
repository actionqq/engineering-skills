# Resume and replan

## Reconstruct the current state

Compare the plan with accepted decisions and actual work, including local edits. Check which results still apply to the changed inputs. A checked box alone cannot establish completion. Keep partial work and unverified checks visible.

**Interrupted external operation.** A timed-out import may already be running. Make [checking prior effects and replay safety](../../seven-mode/principles/safe-replay.md) a dependency of resubmission.

- **Read-only request** → return proposed changes in the response.
- **Plan maintenance authorized** → update existing entries with results, decisive evidence and the next action or blocker. Preserve identifiers.

For shared work, workers report through the agreed channel. Only the authorized owner updates the plan and shared summaries. Individual checks leave integration open. Give one action a different agent can take safely.

## Change only the affected work

Trace changes through acceptance examples, producers and consumers. Identify who can reverse an accepted decision.

- **Completed.** Preserve what was accepted and why. Name any follow-up or rollback and the evidence it needs.
- **In progress.** Identify which assumptions changed, what still holds and what must pause or be rechecked. Solo work and read-only planning require no outreach. Notify an assigned collaborator only when the request authorizes contact through the agreed channel.
- **Unstarted.** Revise unstarted entries to match the changed requirements and acceptance criteria. Drop obsolete entries and clear stale dependencies. If a remaining task still needs a dropped prerequisite's output, identify its replacement and keep the task blocked until that output is accepted.

For example, the previous CSV contract treated null and an empty string alike. A new requirement distinguishes them. Keep the original encoder result as history, add the encoding change and revisit the preview fixture and combined check. An unrelated download permission check can stand if its inputs and path are unchanged.

Explain what can proceed, what remains blocked and why. Revisit overall acceptance.
