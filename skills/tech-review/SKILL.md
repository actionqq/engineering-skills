---
name: tech-review
description: "Use for a requested review of software architecture, design, code changes or tests, for re-review after fixes, or to adjudicate disputed engineering review findings."
---

# Technical Review

Review read-only unless changes are requested. Check the original request, accepted decisions, revision and comparison base. Include relevant staged, unstaged and new files for work in progress.

**Every code review, including tests and re-reviews, must follow [Code and project standards](references/code.md).** Read and apply the rules governing the reviewed paths. Assess requirements separately.

- **Design or architecture** → [Review a design](references/design.md) for consequential gaps, lost rationale and repetition.
- **Code** → Follow the [blast radius](references/blast-radius.md) when changed assumptions reach other consumers.
- **Tests** → Would the assertion still pass if production made the mistake? Do mocks erase the interaction at risk?
- **After revisions** → [Scoped and final review](references/re-review.md).

Reuse test results only when the tested revision (including local edits), scope and relevant environment match the claim. For a reported fix, confirm the fix report names the covering tests and shows their output, and verify the claims against the diff. Honor required checks. For remaining material doubts that no existing run answers, run a focused check within scope or report the gap.

Use [Finding triage](references/triage.md) for findings, disputes or multiple reports. Lead with blockers by impact. Give location, scenario or rule, evidence, consequence and minimal correction. Separate suggestions. State readiness and gaps even on clean reviews. Never claim independent review of your own work.
