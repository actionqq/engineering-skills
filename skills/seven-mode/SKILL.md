---
name: seven-mode
description: "Guide an engineering change from the next open decision through implementation, verification or handoff. Resume interrupted work."
---

# Seven mode

Follow the latest authorized goal, project rules and agreed decisions. Reuse the design and plan. [Check inherited evidence](principles/match-evidence.md) before relying on it. Start at the first unresolved dependency.

- **Clear local edit** → implement and check the affected behavior directly.
- **Advice, diagnosis, design, plan or review only** → deliver that result and stop.

## What would move the work forward?

Read only the files needed for the next decision. Resolve relative links from the file containing them. For one judgment, read the relevant principle or reference. For a stage that needs a specialist, follow the linked entry for that stage only. Reading a file grants no extra authority and requires no second invocation.

- Disputed fact → [research](../research/SKILL.md). A runnable experiment would settle it → [prototype](../prototype/SKILL.md).
- Unexplained failure → [diagnose](../diagnose/SKILL.md). A question already answered by the error or trace needs only the explanation.
- Unsettled contract or architecture → [tech-design](../tech-design/SKILL.md). Requested breakdown or revision of the plan → [work-plan](../work-plan/SKILL.md).
- Software design, code or test verdict → [tech-review](../tech-review/SKILL.md). Independent opinion → [choose a fresh context](references/model-selection.md).
- Project rules themselves → [project-context](../project-context/SKILL.md). Authoring or auditing Agent Skills, including this collection → [skill-dev](../skill-dev/SKILL.md).
- Requested coordination or handoff → [collaborate](../collaborate/SKILL.md). Dispatch only where authorized.

Carry the result, supporting evidence and open questions into the next authorized step. Skip completed stages. For example, a confirmed finding can guide a repair without a second review.

## Does the order matter?

Read only the playbook that resolves the next dependency.

- New behavior → [Feature](playbooks/feature.md). Contradictory flags → [model the state](principles/model-the-domain.md).
- Fault → [Bug fix](playbooks/bug-fix.md). [Locate the first wrong decision](principles/fix-root-causes.md). Repeated failure → [challenge the premise](principles/challenge-the-premise.md).
- Same behavior, simpler structure → [Refactoring](playbooks/refactoring.md). [Weigh the added complexity](principles/justify-complexity.md).
- Old and new forms → [Migration](playbooks/migration.md). [Trace remaining consumers](principles/trace-consumers.md).
- Software review and repair, or feedback on a design or patch → [Review and fix](playbooks/review-and-fix.md). [Check new restrictions](principles/respect-the-contract.md) and [preserve settled decisions](principles/preserve-decisions.md).
- Interrupted work or inherited results → [Resume](playbooks/resume.md).

**Agreed plan.** Honor its [acceptance dependencies](principles/sequence-verifiable-units.md). A failed or unverified gate blocks dependent work. Continue authorized independent tasks. Update the existing plan when responsible for it.

## What could change the next decision?

- Architectural change or review with disputed ownership, duplicated responsibility or growing caller burden → [compare designs on the same caller task](../tech-design/references/codebase-design.md).
- Adding or replacing tests → [identify protection gained or lost](principles/test-behavior.md). Test-only work leaves production untouched.
- Requested TDD with evolving behavior → [let one failing example guide a minimal implementation](../diagnose/references/tdd.md#prove-the-regression) before choosing the next case.
- Uncertain mock, event order, numerical result or interaction → [choose the deciding check](references/test-design.md).
- Role advice or authorized coordination → [choose models and context](references/model-selection.md). Assigned a slice → [work within its scope and return evidence](references/worker.md). This mode grants no extra permissions for delegation, data transfer, commits or deployment.

**Completion or handoff.** [Check and share the evidence](principles/match-evidence.md). Report the outcome and material gaps through the requested channel.
