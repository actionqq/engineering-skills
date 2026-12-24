# Project instructions

## Find the actual entry point

Trace each target host from its usual working directories through project instructions (`AGENTS.md`, `CLAUDE.md`), overrides, imports and path rules. Follow local conventions. Confirm which entry point each host loads.

Read applicable standards, decisions and user policies. Verify claims against code, tests, scripts and CI. Separate observed practice from requirements. Check precedence, scope and exceptions. Flag conflicts and inaccessible rules.

## Decide what earns space

Not *could an agent derive this* but *what does it cost when it doesn't*: how much exploration finding it takes, how likely the agent is to search the right place in time rather than guess, whether it is available at the point of use or only after the mistake, what a retrieval failure costs — a wasted search, or corrupt data — and whether it is a rule that must hold or a detail the code already shows.

A line that stops the same rediscovery every session earns its place, derivable or not. A stored copy of what the agent reads more accurately first-hand does not — it rots, and it is charged every session.

- **Policy the code cannot express** — branch rules, frozen and protected paths, generated files, secrets, security and compliance. Stated by a human or read off an enforcing config, never inferred.
- **Conventions that differ from ecosystem defaults.** An agent follows the norm unless told otherwise, so only the divergences earn a line. Command invocations count: when the obvious command is wrong here — a bare-repo prefix, a required wrapper — the exact working invocation earns a line, and no observed mistake is needed to admit it.

Include hidden cross-component invariants. Pair prohibitions with consequences and permitted alternatives. For example, route writes through the dispatcher because direct store mutation skips the transaction.

## Write the instructions an ordinary coding session will see

An index the agent must choose to fetch gets skipped; one already in context does not. Keep everything load-bearing in the block. A pointer out of it names a trigger the agent can observe — a path, a file type, a named task — never one it must judge ("when the task is complex") or track about itself ("before your first edit").

Use a nested file only when the relevant hosts reliably load it for that work. Even with verified loading, keep a rule at the root when it must apply before a session enters that directory or when breaking it can affect work outside the child. Check, never assume: several harnesses build the instruction chain once at session start, root down to the working directory, so a nested file is invisible to the session that later edits into that subtree. Unverified means path-qualified lines at root instead — "in `src/importer/`: ..." — cheaper than a file nobody loads.

Require reading and following applicable standards **before coding** and when crossing paths. Name the source, section and verification. Use only verified project facts in examples like these.

```markdown
- Read CONSTRAINTS.md before writing code. Do not weaken it to make a change pass.
- Never hand-edit `src/generated/` — run `pnpm codegen`.
- Writing a migration? Read `docs/db-rules.md` first — ordering, transaction boundaries, pool limits.
- Money is integer cents (`amountCents`), never floats — `src/lib/money.ts`
- For changes under `src/billing/`, read the transaction rules in `docs/billing.md` and run the billing contract tests.
```

Load the relevant spec section when starting a feature. Don't load the entire spec if only one section applies.

## Audit and refresh

Trace a change from the starting directory to the required section and check command. Test a nearby exempt path. Check links, commands, exceptions and duplication. Distinguish file inspection from observed host loading.

Classify each individual claim, not just whole files, into *restates code or types*, *mechanically enforceable*, or *irreducible judgment call*.

- **Restatement.** Trim copies of readily available facts unless discovery cost or risk justifies a shortcut.
- **Enforceable rule.** Check what types, APIs and tests actually prevent. For tool enforcement, confirm a hook, linter, formatter, or CI check already fails the violation named by the instruction. A tool that only covers the same files or topic does not enforce the instruction. Verify each new check fails on a real violation. Documentation work alone authorizes no code or CI changes.
- **Judgment call.** Preserve reasons, exceptions and a case that changes the decision. Move details only when each affected host or independent bot can reach them in time.

CI may reject edits to `src/generated/` without telling contributors how to regenerate it. Keep the verified `pnpm codegen` command where they need it before editing.

Never delete an operational, runtime, or security rule based on a speculative sketch for code you did not inspect or edit. Keep operational, risk, and policy guardrails until real enforcing code exists and passes verification.

Explain where moved instructions went and what a deletion loses. Remove a redundant reminder only after verifying the remaining guidance or enforcement covers its job. For a stale or conflicting instruction, show the evidence and which rule now governs. A quiet period may mean a rule is working. If the obligation itself changes, follow [Standards](standards.md). For repeated errors, use the [retrospective](retro.md).

If a consequential instruction's value remains disputed, consider a controlled comparison when authorized. Vary only that instruction, verify what each session saw and judge outcomes blind against the same criteria. A small sample that misses a rare failure cannot justify removing its safeguard.
