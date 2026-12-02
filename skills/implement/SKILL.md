---
name: implement
description: Use when building features, applying bounded fixes, refactoring without changing behavior, implementing frontend UI, designing test plans, or writing tests.
---

# Implementation and Tests

Deliver the requested behavior with fresh execution proof—or a concrete test plan without editing product or test code when only a test plan is requested (read-only unless a plan document edit is authorized).

## Load only what the change needs

| Condition | Read |
|---|---|
| User-facing frontend code | [Frontend implementation](references/frontend.md) |
| Dedicated test work, unclear seam, or unprotected behavior | [Behavior and test design](references/testing.md) |
| Mocks, fakes, clocks, or external integration boundaries | [Dependency fidelity](references/fidelity.md) |
| Behavior-preserving restructuring or module moves | [Safe refactoring](references/refactoring.md) |
| Data/schema migration, version coexistence, or retiring published interfaces | [Migration and recovery](references/evolution.md) |
| Claiming a build, regression fix, end-to-end flow, acceptance readiness, or delegated integration is verified | [Verification before completion](references/verification.md) |
| Change updates maintained project facts or exposes a design mismatch | [Maintaining project documents](references/documents.md) |

## Core rules

- **Reuse existing owners first.** Read project instructions, active designs, callers, and tests. Search with project domain terms before adding a new path; connect missing actions to the existing owner while honoring its permissions and state rules.
- **Keep scope proportional.** Apply a direct edit for bounded work—do not create specs, frameworks, or pass-through wrappers. For planned units, verify prerequisite artifacts against actual files and reconcile stale briefs before editing.
- **Validate at trust boundaries.** Apply project validation where untrusted input enters the contract boundary; let downstream code trust that guarantee unless another reachable path or distinct rule needs a guard. For security-sensitive work (auth, tenant isolation, untrusted I/O, secrets), apply stack-appropriate secure defaults with negative-path checks and state limits if authoritative guidance or verification is unavailable.
- **Use vertical slices with a tight feedback loop.** Pick the narrowest check that fails for the intended reason, implement minimal behavior, never weaken a valid assertion to get green output, and expand to the next uncovered contract.
- **Isolate baseline and unrelated work.** Stay strictly inside authorized files; never revert, format, or stash unrelated dirty changes. Use an isolated copy for baseline comparisons, and separate new regressions, pre-existing failures, and environment errors.
- **Do not stall on reversible details.** Resolve ordinary implementation details within scope and log the ruling. Pause only for destructive actions, security/secret boundaries, external side effects (deploy/publish/push), unresolvable ambiguity, or a real contradiction with a governing design.
- **Verify freshly after the final edit and close multi-unit work cleanly.** Run proportionate checks post-edit, inspect full output/exit status, verify delegated diffs and checks independently, and inspect callers, failure paths, compatibility, and scope creep. Unavailable or blocked checks never count as passing or `DONE`. For authorized multi-unit plans, update the plan after each unit, continue ready authorized units, run shared integration checks before claiming the full request `DONE`, and record current unit, remaining work, and next action if stopped early. Commit, push, or deploy only when authorized.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Changes:** modified/added files and key behavior implemented (plus updated plan/docs if in scope)
- **Verification:** exact commands run and observed results (separate baseline/skipped checks)
- **Limits / rulings:** unverified paths, remaining risks, and any reversible choices made autonomously
