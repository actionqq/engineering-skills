# Review and fix

**Start from the current revision.** Distinguish what may be changed from what must be reviewed afterward. If a verdict already covers the authorized fixes, proceed directly unless the user asks to reassess them before editing.

1. **Resolve open questions.** For a new software verdict or incoming findings, [review the requested scope](../../tech-review/SKILL.md). For an independent opinion, use [fresh context without earlier verdicts](../references/model-selection.md). For proposed design revisions, [evaluate the feedback](../../tech-design/references/feedback.md). **Review only → return the verdict and stop.**
2. **Apply authorized fixes.** Check new restrictions before applying them. Preserve legitimate callers and settled decisions.
3. **Verify the affected paths.** Replace invalidated evidence. For a requested full review or overall approval, follow the [final review and stopping criteria](../../tech-review/references/re-review.md#perform-the-final-full-review). Otherwise, stop once the repair and any requested recheck are complete.

For example, “fix only these three findings, then review all uncommitted changes” limits edits to the three fixes. Review the entire change afterward and report additional findings without fixing them.
