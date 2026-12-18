# Code Review

Use for code changes or scoped reviews of existing code. In change reviews, focus on defects introduced by the change and label pre-existing issues separately.

## Resolve exact comparison semantics

| Request | Comparison |
|---|---|
| Branch / PR since divergence | Target against merge-base (`git diff base...head`) |
| Exact diff between two snapshots | Direct tree diff (`git diff base head`) |
| Single ordinary commit | Commit against its parent |
| Merge commit | Relevant parent line or merged-result question |
| All uncommitted WIP | Staged, unstaged, and untracked files (`git status` + diffs) |

Record the exact revision and files covered. Never commit, reset, or stash someone else's work. If concurrent edits shift the worktree, reread affected files or state the limit.

## Trace blast radius beyond grep

- Start from the diff (or entrypoints for existing code) and inspect callers, dependencies, config, state, and tests for correctness, error propagation, resource lifecycle, input bounds, retries, concurrency, auth/identity, compatibility, and cost.
- **Compare failure paths in refactors.** A dropped catch, fallback, cleanup, or best-effort reconciliation is a regression even if happy paths match.
- **Look where symbol search stops.** Small diffs can break persistence schemas, serialized JSON/wire payloads, other languages/processes, feature flags, lifecycle hooks, or timing boundaries without sharing symbol names.
- **Prove the central safety fact.** For deceptively small risky diffs, identify the 1–2 facts safety hinges on and push each to the strongest cheap proof: source invariant → unreachable failure walk → running a focused script/test on real code → running app. Report an unproved safety fact as `Not verified` rather than writing a persuasive guess.
- **Trace requirements in both directions.** Verify every promised behavior (including untouched code paths), then check every consequential new side effect in the diff against intended scope (e.g., a read-only preview silently updating `published_at`). Without a formal spec, check explicit user intent and existing interface obligations, note the missing coverage, and never invent a spec from the diff to prove conformance.

## Keep findings discriminating

- Require a reachable scenario and real consequence. Before recommending fallbacks, abstractions, or compatibility shims, trace callers and what the existing boundary already guarantees—drop hypothetical future-use suggestions from defects.
- Cite the exact rule for required-standard deviations. For maintainability findings, name concrete change/reader cost and the responsibility/control-flow fix (treat repeated checks, deep nesting, or pass-through chains as leads to investigate, not auto-defects).
- **Steelman the existing code first.** Similar code can serve independently evolving rules; thin adapters often own auth, recovery, or compatibility. Compare total affected path burden before recommending consolidation—line counts or fewer files prove nothing.
- **Default to static review; never re-run already-verified suites.** When fresh, verifiable CI or prior-run output covers the exact reviewed snapshot, reuse it—audit test quality statically (weak assertions, over-mocking, missed paths) and treat warnings or stray noise in that output as findings. Truncated or unread evidence is not invalid evidence: re-read the artifact or report the gap instead of re-running a suite to regenerate logs you failed to read.
- **Keep any review execution narrow and read-only.** Run commands only when allowed (honor `static-only` requests), side-effect-free on trusted code, and needed to: (1) settle a concrete suspicion no existing run answers with one focused test/probe, (2) check a material risk on a snapshot lacking fresh test evidence, or (3) re-verify after an authorized fix. Never run package-wide suites, race detectors, or repeat/stress loops during review—recommend heavy validation in the report instead (or name the test when commands cannot run), and cite exact commands, results, and reused vs newly run sources.
- Group duplicate symptoms by root cause, cite real file/line or diff coordinates (for PR inline comments, anchor only to real lines in the reviewed diff and place out-of-diff issues in the overall summary), and read [Independence and synthesis](independence.md) when separate review contexts are needed.
