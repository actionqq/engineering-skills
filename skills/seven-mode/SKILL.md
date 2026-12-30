---
name: seven-mode
description: "Guide an engineering change from the next open decision through implementation, verification or handoff. Resume interrupted work."
---

# Seven mode

Follow the latest authorized goal, project rules and agreed decisions. Reuse the design and plan. Check inherited evidence before relying on it. Start at the first unresolved dependency.

- **Clear local edit** → implement and check the affected behavior directly.
- **Advice, diagnosis, design, plan or review only** → deliver that result and stop.

## What would move the work forward?

Read only the files needed for the next decision. Resolve relative links from the file containing them. For one judgment, read the relevant principle or reference. For a stage that needs a specialist, follow the linked entry for that stage only. Reading a file grants no extra authority and requires no second invocation.

- Unclear project or subsystem success → [project goals](../project-goals/SKILL.md). A recurring project tradeoff → [recover its basis](../project-context/references/design-principles.md).
- Disputed fact or benefit of a proposal → [research](../research/SKILL.md). A runnable experiment would settle it → [prototype](../prototype/SKILL.md).
- Unexplained failure → [diagnose](../diagnose/SKILL.md). A question already answered by the error or trace needs only the explanation.
- Unsettled contract or architecture → [tech-design](../tech-design/SKILL.md). Requested breakdown or revision of the plan → [work-plan](../work-plan/SKILL.md).
- Software design, code or test verdict → [tech-review](../tech-review/SKILL.md). Independent opinion → [choose a fresh context](../model-selection/SKILL.md).
- Project rules themselves → [project-context](../project-context/SKILL.md). Authoring or auditing Agent Skills, including this collection → [skill-dev](../skill-dev/SKILL.md).
- Requested coordination or handoff → [collaborate](../collaborate/SKILL.md). Dispatch only where authorized.
- Role advice or authorized coordination → [choose models and context](../model-selection/SKILL.md). Assigned a slice → [work within its scope and return evidence](../collaborate/references/worker.md). This mode grants no extra permissions for delegation, data transfer, commits or deployment.

Carry the result, supporting evidence and open questions into the next authorized step. Skip completed stages. For example, a confirmed finding can guide a repair without a second review.

## Does the order matter?

Read only the playbook that resolves the next dependency.

- New behavior → [Feature](playbooks/feature.md).
- Fault → [Bug fix](playbooks/bug-fix.md).
- Same behavior, simpler structure → [Refactoring](playbooks/refactoring.md).
- Old and new forms → [Migration](playbooks/migration.md).
- Software review and repair, or feedback on a design or patch → [Review and fix](playbooks/review-and-fix.md).
- Interrupted work or inherited results → [Resume](playbooks/resume.md).

**Agreed plan.** A failed or unverified gate blocks dependent work. Continue authorized independent tasks. Update the existing plan when responsible for it.

## Principles

Read the relevant principle in full before applying it. When the user names one mid-task, reassess that choice within the current scope. If it does not apply, explain which condition is missing.

- Repeated failures with a shared assumption → [Challenge the Premise](../principle-challenge-the-premise/SKILL.md).
- Symptom or proposed workaround → [Fix Root Causes](../principle-fix-root-causes/SKILL.md).
- New abstraction, fallback or compatibility path → [Justify Complexity](../principle-justify-complexity/SKILL.md).
- Inherited result, completion claim or disputed check → [Match Evidence](../principle-match-evidence/SKILL.md).
- Contradictory flags or scattered state transitions → [Model the Domain](../principle-model-the-domain/SKILL.md).
- Revising a settled choice → [Preserve Decisions](../principle-preserve-decisions/SKILL.md).
- New restriction or promise → [Respect the Contract](../principle-respect-the-contract/SKILL.md).
- Retry or dispatch after an uncertain result → [Safe Replay](../principle-safe-replay/SKILL.md).
- Ordering work around acceptance dependencies → [Sequence Verifiable Units](../principle-sequence-verifiable-units/SKILL.md).
- Adding, keeping or replacing a test → [Test Behavior](../principle-test-behavior/SKILL.md). Test-only work leaves production untouched.
- Changed shared assumption or retiring an old form → [Trace Consumers](../principle-trace-consumers/SKILL.md).

## When is a deeper comparison useful?

- Architectural change or review with disputed ownership, duplicated responsibility or growing caller burden → [compare designs on the same caller task](../codebase-design/SKILL.md).
- Requested TDD with evolving behavior → [let one failing example guide a minimal implementation](../diagnose/references/tdd.md#prove-the-regression) before choosing the next case.
- Uncertain mock, event order, numerical result or interaction → [choose the deciding check](../principle-test-behavior/references/test-design.md).

**Completion or handoff.** Report the outcome, deciding evidence and material gaps through the requested channel. In your reply, name each principle that shaped a decision and the specific choice it changed. Cite only principles whose leaf SKILL.md you read this session. Give the reason beside the choice once, within the requested format.
