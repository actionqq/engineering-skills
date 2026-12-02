---
name: repo-hardening
description: Use when stopping agents or contributors from repeating a recurring repository mistake, turning repeated review corrections or reverts into enforceable guardrails, or hardening a codebase against a recurring engineering failure class.
---

# Repository Hardening

Turn recurring engineering mistakes into durable prevention at the strongest owning layer—not another prose reminder by default. This is engineering-process hardening, not security auditing.

## Load when an active failure class is confirmed

Read [Enforcement and proof](references/enforcement.md) to calibrate the class search, trace CI/tool wiring, select the strongest proportionate mechanism, and prove it against a real past mistake.

## Core rules

- **Start from recurrence evidence.** Require concrete history (repeated reverts, review comments, CI failures, incidents, transcripts, or duplicated workarounds) and confirm the contract violation still applies to the current repo. Do not manufacture a pattern from an isolated one-off bug unless one severe event exposes a missing hard contract. No recurrence evidence or an already-closed contract is a valid no-change `DONE` result.
- **Cluster by violated contract, not wording.** Name the exact bad behavior that should be impossible or reliably rejected and its owning surface.
- **Do not restate ignored prose.** If existing guidance already stated the rule, investigate trigger visibility, context bloat, CI/tool wiring, or a stronger owning layer before adding more instructions.
- **Pick the highest proportionate layer:** choose the strongest layer whose cost and blast radius fit the recurrence (architecture/API visibility → types/domain model → lint/static check/CI → canonical helper/generator → behavior test → instructions last, only for true judgment calls).
- **Keep changes bounded and remove obsolete prose.** Read-only requests deliver findings and proposed enforcement. When edits are authorized, change only what recurrence evidence supports—avoid building frameworks for a two-line rule, delete obsolete duplicate paths when safe, and shorten or remove old compensating prose once a structural mechanism owns the rule.
- **Prove it on a real past mistake.** Never claim a mistake is impossible because docs warn against it. If editing an Agent Skill is the owning fix, apply the repository's Skill-authoring rules (or installed Skill-development workflow). Pause only for destructive actions, security boundaries, external side effects, or unresolvable ambiguity (e.g., breaking compatibility vs weaker enforcement); otherwise make reversible calls and log rulings.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Failure classes:** recurrence evidence, violated contract, and owning surface per class (or why no active failure class warrants change)
- **Enforcement & rationale (when confirmed):** chosen level, why a stronger layer was or was not viable, and what remains judgment-based
- **Verification & limits:** replay results against the historical mistake + valid boundary paths (or verification plan for read-only proposals) and any rulings/limits
