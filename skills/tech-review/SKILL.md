---
name: tech-review
description: Use when auditing software architecture, reviewing design docs or plans, reviewing existing code, PRs, branches, commits, or worktrees, reviewing frontend UI quality or security controls, or performing complete re-reviews.
---

# Engineering Review

Find evidence-backed defects and actionable improvements matched to the actual review target. Default to read-only; apply fixes only when authorized. Auditing an Agent Skill belongs to Skill development, not this workflow.

## Load only the lenses the target needs

| Target | Read |
|---|---|
| Responsibilities, dependencies, or architecture investment | [Architecture audit](references/architecture.md) |
| Design doc, proposal, spec, or implementation plan | [Design review](references/design.md) |
| Existing code, PR, branch, commit, worktree, or diff | [Code review](references/code.md) |
| User-facing frontend UI, flows, responsiveness, or web quality | [Frontend review](references/frontend.md) |
| Security controls, sensitive data, or trust boundaries | [Security review](references/security.md) |
| Independent / multi-axis / multi-reviewer synthesis | [Independence and synthesis](references/independence.md) |
| Formal standalone or multi-axis report when no repo review format exists | [Review reporting](references/reporting.md) |

Combine lenses when work spans domains (e.g., frontend PR = code + frontend) without running unrelated full audits.

## Core rules

- **Fix target and scope first.** Identify exact revision/snapshot, governing requirements, and available checks from context instead of asking redundant questions. Broaden scope only when evidence exposes a linked defect, and state that addition.
- **Test suspicions against counterevidence.** Trace callers, state, UI flows, or surrounding sections before reporting. Prior findings and author explanations are hypotheses, not proof.
- **Keep findings high-bar and actionable.** Every reportable issue must state: location, concrete trigger/scenario, evidence or violated requirement, impact, and correction direction. Separate confirmed defects, required-standard deviations, open questions, and optional improvements; never report personal preference as a defect.
- **Check truth against governing docs without forcing churn.** Flag inconsistencies with active designs, accepted ADRs, or context that would mislead implementers or invalidate prior checks; distinguish superseded history from stale current guidance.
- **Classify material checks strictly by evidence state:**
  - **Verified:** applicable check has fresh, verifiable output on this exact snapshot (reused from CI/prior run or newly run) strong enough for the claim; do not re-run unchanged test suites merely to duplicate fresh green results.
  - **Not verified:** applicable check lacks usable/fresh evidence (state why; never count as passing).
  - **Not applicable:** genuinely outside the target or scope (never use merely because evidence was unavailable).
  Never claim all checks passed or unconditional readiness when material applicable checks are `Not verified` or blocked.
- **Respect read-only, posting, re-review, and post-fix boundaries.** Stay read-only unless fixes are authorized, and never post review comments externally without explicit authorization. When fixes are authorized, verify, repair within scope, and re-verify the changed behavior and affected checks without re-asking (prior checks become stale after edits); never silently rewrite governing requirements. A complete re-review rereads the full current target and reconciles prior findings rather than inspecting only the fix diff. Static review ≠ runtime acceptance ≠ stakeholder sign-off.

## Output

Use the repo's review format when one exists (keep distinct axes separate when merging obscures meaning). Otherwise include:
- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Scope & validation:** exact target/revision reviewed, lenses applied, checks verified (reused vs run), and material `Not verified` areas
- **Findings:** ranked by consequence, deduplicated (say "No findings in the checks performed" when none meet the bar)
- **Verdict:** readiness conclusion matched to actual evidence limits (plus actual independence level—author self-check, single-context, or independent—when independence was requested or multiple contexts were used)
