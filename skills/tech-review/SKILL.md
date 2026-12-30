---
name: tech-review
description: "Review software designs, architecture, code and tests. Assess disputed findings or recheck fixes."
---

# Technical review

Keep the review read-only unless changes are requested. Follow mandatory project instructions. Pin the target and any comparison base. Judge readiness against the original goal, accepted decisions and applicable requirements.

## Which verdict did the user request?

- **Full code review** → [choose the comparison](references/code.md#choose-the-comparison) and cover the entire change. Assess [requirements and project standards](references/code.md) separately.
- **Focused question** → follow only rules, callers and evidence that can change the answer. Stop once settled.
- **Standards only** → [check applicable provisions and exceptions](references/code.md). Trace behavior where it affects applicability.
- **Correctness** → compare reachable behavior with the original request and accepted decisions. New restriction → [check its authority](../principle-respect-the-contract/SKILL.md). Changed assumption → [trace affected consumers](../principle-trace-consumers/SKILL.md).
- **Tests** → apply relevant testing rules. [Which failure can escape?](../principle-test-behavior/SKILL.md) If a mock, expected value or interaction decides the verdict, [check its basis](../principle-test-behavior/references/test-design.md). Separate coverage gaps from product defects.
- **Design or architecture** → [check feasibility and rationale](references/design.md). New abstraction, disputed or duplicated responsibility, or growing caller burden → [compare boundaries](../codebase-design/SKILL.md).
- **Re-review or final approval** → [verify the revision at the requested scope](references/re-review.md). Closing individual findings alone cannot establish overall readiness.

**Where to stop.** For a translation placeholder, compare the call with the requested locales. Check interpolation settings only if they can change the answer. For a cancellation retry that restores a balance twice, check independently whether inventory also gets restored twice when both effects are in scope.

## What establishes the verdict?

Show how the defect can occur and identify the violated requirement or concrete harm. Missing original intent → report supported findings and leave requirement completeness open.

- **Prior run** → inspect [matching evidence](../principle-match-evidence/SKILL.md). Otherwise, execution is unknown.
- **Failing check** → [compare with the baseline](../principle-match-evidence/SKILL.md#did-this-change-introduce-the-failure) when the verdict depends on what changed.
- **Reachable defect** → a control-flow trace may suffice.
- **Runtime-dependent timing** → use a focused authorized probe or leave the question open.

Honor mandatory checks and explicit reruns. A fresh review forms its own verdict. Reuse matching execution evidence without automatically rerunning the suite. Distinguish reused results from your own runs. Share the deciding output at handoff.

## Report the decision

Lead with the verdict for the requested scope. Keep a relevant principle beside the finding or verification choice it affected. Even in a full review, skip the walkthrough, resolved history and repeated summaries unless requested.

- **Findings** → [triage](references/triage.md) before grading or recommending fixes. Report all confirmed issues together, blockers first. Give each cause once with location, decisive evidence, impact and minimal correction. Expand a scenario or tradeoff only when it explains the verdict. Distinguish unconfirmed risks and optional suggestions.
- **Recheck** → give a brief disposition and evidence for each requested item, including partial, disproved and unverified claims.
- **No findings** → say so directly.

For a full review or when requested, state readiness and any material verification gaps. Once the agreed criteria are met, say so and stop. Optional improvements do not start another repair round. Identify review of your own work as self-review.
