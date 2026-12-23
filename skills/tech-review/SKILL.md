---
name: tech-review
description: "Use for a requested review of software architecture, design, code changes or tests, for re-review after fixes, or to adjudicate disputed engineering review findings."
---

# Technical Review

Review read-only unless changes are requested. Check the original request, accepted decisions, revision and comparison base. Include relevant staged, unstaged and new files for work in progress.

Cover the requested scope. Before calling a behavior a defect, show how it can occur. Identify the requirement or agreed intent it violates, or the concrete harm it causes. Check related cases independently. If cancellation restores a balance twice on retry, check whether a retry also restores inventory twice. Each claim needs its own evidence.

**Every code review, including tests and re-reviews, must follow [Code and project standards](references/code.md).** Read and apply the rules governing the reviewed paths. Assess requirements separately.

- **Design or architecture** → [Review a design](references/design.md) for consequential gaps, lost rationale and repetition.
- **Code** → Follow the [blast radius](references/blast-radius.md) when changed assumptions reach other consumers.
- **Tests** → Would the assertion still pass if production made the mistake? Do mocks erase the interaction at risk?
- **Re-review or final approval** → [Scoped re-review and final full review](references/re-review.md). Closing individual findings alone cannot establish overall readiness.

Match evidence to the claim. For a design correction, replay the disputed example against the revised text. For a repaired link, follow it to the intended section. Honor required checks.

When relying on reported tests for a fix, confirm the fix report names the covering tests and shows their output, and verify the claims against the diff. Reuse results only when the tested revision (including local edits), scope and relevant environment match the claim. If material doubt remains, run a focused check within scope or report the gap.

Use [Finding triage](references/triage.md) before grading or recommending fixes. Report all verified findings together, leading with blockers by impact. Give location, scenario or rule, evidence, consequence and minimal correction. Separate suggestions. No findings is a valid result. State readiness and coverage gaps even on clean reviews. Never claim independent review of your own work.
