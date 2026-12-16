# Review and Attribution

Use for Skill quality reviews, investigating real-use failures, and optional live comparisons.

## Method walkthrough (read-only unless edits are authorized)

Judge the work the instructions produce, not just clean metadata or formatting. Trace 1–2 realistic tasks and an edge or adverse case from input to completion across `SKILL.md` and behavior-bearing references. Complete re-reviews inspect the full current target and reconcile prior findings, not just the latest diff.

- **Decision quality:** Do the criteria separate plausible choices, or push the agent toward a bad shortcut?
- **Sufficiency:** Can an executor reach a usable result with available tools, prerequisites, and failure recovery?
- **Completion:** Does the done bar enforce Clarity + Demand, or allow premature success?
- **Signal-to-noise cost:** Does every section earn its tokens, or add ceremony, no-ops, nuance clauses, and rigid steps?

Check by capability type:

| Capability | Verify through the task |
|---|---|
| Procedure / technique | Handles realistic variations, prerequisites, and failure recovery |
| Judgment / model | Separates trade-offs and states when not to apply |
| Reference / tool use | Reachable via clear pointer; inputs/dependencies are accurate; bundled scripts audited as executable code for bugs and unsafe side effects |
| Discipline / constraint | Observable condition; holds under competing pressure |
| Artifact production | Substantive correctness and usability, not just matching headings |

*Example gap:* a code-review Skill that treats green local callers as proof a field rename is safe misses cross-process serialized consumers. First check whether the rule already exists behind a weak loading pointer before adding a new rule.

## Attribute real-use failures first

When real sessions, review corrections, or outputs exist, inspect actual artifacts and command results rather than agent summaries. Confirm which Skill revision was loaded, then fix the actual owner:

1. **Following the Skill still fails** → fix the wrong, missing, or underspecified decision rule.
2. **Good guidance exists but was not loaded** → sharpen the `description` (without summarizing workflow) or reference pointer.
3. **Clear guidance was loaded and ignored** → check phrasing form mismatch (see [Authoring](authoring.md#match-the-form-to-the-failure)), context bloat, competing rules, model variance, or stronger repo enforcement (types/lint/CI) before adding another prose reminder.
4. **Failure comes from tools or missing repo context** → fix or report that owner instead of bloating the Skill.

Prefer replacing the responsible passage over appending incident-specific bans.

## Optional live comparison (only when real tasks and a harness are at hand)

Do not build synthetic toy suites or test harnesses just to check a Skill edit. When you have a real task and can run it in clean contexts and isolated working copies:

- **Use real discriminating work** where the baseline model actually struggles; keep answer expectations out of the executor's context.
- **Compare like with like** (new vs prior version, or Skill vs native baseline) using the same task, model, and tools, and inspect actual diffs, artifacts, and whether the Skill actually loaded.
- **Check generalization and consistency.** If a wording change produces wildly different interpretations across runs, tighten the form rather than adding words; ensure the fix helps beyond one prompt.
- **Label limits plainly.** Separate static walkthrough findings from observed live behavior, note untested hosts or routing paths, and if an explicitly requested live comparison cannot run, report `BLOCKED`/unavailable instead of substituting a synthetic plan.

## Deliver findings at evidence strength

Lead with substantive method or outcome failures (location, scenario/evidence, impact, smallest fix), then discovery or packaging issues. No findings is a valid outcome.
