# Review Reporting

Use after establishing findings and evidence. Reporting reflects actual scope, validation, and uncertainty—never soften or upgrade partial checks.

## Follow local format and preserve evidence states

- Use the repo's review format when one exists; keep distinct axes separate when merging would obscure meaning.
- Always record: reviewed target + exact snapshot/revision, governing requirements/standards, checks verified (reused vs newly run), findings, evidence limits, and readiness conclusion.
- Keep **Verified**, **Not verified**, and **Not applicable** intact; surface skipped, blocked, stale, or partial checks directly in the conclusion.

## Keep findings self-contained and concrete

- Each finding carries enough detail to act without the review chat: exact location, trigger/scenario, evidence or violated requirement, concrete impact, and correction direction.
- Prefer compact entries grouped by root cause; keep confirmed defects, required-standard deviations, open questions, and optional improvements distinct. Use concrete project terms instead of vague filler ("could cause issues").
- When no finding meets the bar, state it plainly (e.g., "No findings in the checks performed" when applicable areas remain `Not verified`) and state the actual independence level for multi-review work.
