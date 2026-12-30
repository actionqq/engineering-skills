# Project standards

Identify the outcome that should hold across future work and what may legitimately vary. Use the sections relevant to the request.

When adding a rule or changing its scope or location, trace the [reading path](instructions.md) from an affected task. Verify that contributors can find the rule before making the decision. If the entry point is missing, add it when authorized or report the gap.

## Define a rule

Start with a case where two plausible choices produce materially different results. What decision would a new rule change? Check existing standards and accepted decisions first. An agreed product decision, security requirement or data integrity constraint can govern the first implementation.

Before adding a precaution, show how the failure can occur. When existing guidance leaves the decision open, a recurring or costly mistake earns a line. Clarify an ambiguous rule in place.

Verify claims about current behavior against configuration, tests or representative implementations. For a surprising constraint, link the governing decision, framework contract or enforcing configuration and explain why it matters. If intent and practice differ, identify which is meant to change. Label proposals until accepted.

**Define the shared behavior.** State when the rule applies, what to do and how to recognize success. Make a requirement binding where deviation breaks an agreed constraint. For a default, show what justifies a different choice. Test subtle boundaries with a trigger and an observable result. If the last row of an atomic import fails validation, no earlier row may be committed. An importer that allows partial success needs a different rule.

**Extract conventions from examples.** Look for patterns that recur in real work. Name what to reuse and where the example stops applying. A reference page can establish table density and button styling while an explicit product decision changes the toolbar order. Keep page-specific actions local.

**For measurable limits**, distinguish the target, the observed baseline and what blocks delivery today. State the number and the reason together. A threshold without a rationale gets deleted by the next person who hits it.

### What does the measure reward?

When a testing rule rewards new files, case counts or extracting helpers, try to satisfy it while missing the actual failure. A test of an extracted parser may miss a race at the call site. Allow equivalent evidence where the project permits it. Keep mandatory gates visible when proposing a rule change.

For example, imposing 80% project coverage on a codebase at 62% can leave every build red until the team ignores failures. To prevent regression, propose holding the measured baseline. To improve new work, consider a target for changed lines. Preserve any binding target and flag the gap. Name the check, its scope, when it runs and whether it reports, warns or blocks. A check that needs a running application belongs after startup.

## Review the rules

**Full review.** Reread the complete standards in scope against the original goal and accepted revisions. Trace each consequential choice through the applicable definitions, decisions, examples and checks. Verify facts that could change the verdict against their sources. For revisions, also check [what the change removes](#maintain-the-standard).

**Behavior in dispute.** Use the smallest check that settles it. Parsing a sample query with the project's installed library can establish whether the syntax is valid. [Validate the outcome](#validate-the-outcome) when requested or when the rules and available evidence leave a consequential question unresolved.

- **Consequences.** Assume perfect compliance. What problem does the rule prevent, and what does following it cost? Resetting to page one on a new search avoids landing beyond the last result. Doing it on every refresh loses the operator's place. Challenge a settled trade-off only with evidence that changes the decision.
- **Conflict.** Show a case where two applicable rules demand incompatible results after accounting for scope, precedence and exceptions. Surface unresolved policy choices.
- **Coverage.** Trace the promised outcome through the relevant states, including failure paths. A retry rule that leaves a timed-out write unspecified can lead to duplicate orders. Check what makes a retry safe.
- **Overreach.** Identify a valid case the rule excludes, a dependency it assumes or a requirement the available tools cannot meet. Would a narrower rule still protect the intended outcome?

**For shared UI standards**, check both appearance and behavior. To prevent copies from drifting, record only deltas and references when inheriting a brand package or UI system. Resolve component references to the actual tokens. Check that the rules cover applicable states for the interactions in scope (cold load, empty, loading, focus, error, offline, permission-denied). Connect the states to a user flow, including recovery.

If keyboard access is already required and a menu opens only on hover, flag the implementation gap. Repeating the requirement for every widget adds upkeep without fixing the menu.

Ignoring corner cases for simplicity may be intentional. Leave harmless variation open. Drop minor, rarely visible findings when the fix would complicate routine work. Tie remaining findings to a passage, consequence and minimal correction. Separate suggestions. If the rules hold, say which cases support that conclusion.

## Validate the outcome

Use the scenario in question or choose a fresh task. State what would count as success from the agreed goal. Derive the result using only resources available to a future contributor. Compare the two. If you relied on conversation history or familiarity with the original for a consequential choice, check whether the guidance is missing, ambiguous or [hard to find](instructions.md).

One successful example shows the outcome is possible. Try to violate the intended outcome while following every written rule. For example, a table groups the last two of four actions under More. A row permits only the fourth. Does it stay under More or move inline? If grouping must be stable, specify that grouping precedes permission filtering. Also try a row with no visible menu items.

Match evidence to the claim. A walkthrough can expose ambiguity. For visual consistency, compare rendered views in equivalent states at the same viewport and theme. For automated enforcement, verify a violation fails for the expected reason and a valid case passes, including any relevant exception. Distinguish a checker failure from a clean run. Report what ran and what remains unverified.

## Maintain the standard

Compare the revision with the last accepted rule. If a rewrite weakens, narrows, or drops part of a rule, treat the lost part as a deletion and list it separately. Look for relaxed limits, wider exemptions, skipped checks or lost assertions that let a previously rejected case pass. Check for an authorized change of intent before calling it a defect. Preserve the reason for deliberate changes and state whether they apply to existing work.

- **Exception.** Distinguish a permanent scope boundary from a temporary waiver. For a waiver, specify the affected cases, reason, owner and expiry or review trigger. Leave unknowns explicit. A legacy directory awaiting migration can justify a scoped waiver while new code still has to pass.
- **Merge or move.** Keep one authoritative rule and preserve distinct qualifications and scenarios. Update examples and links in both directions.
- **Retire or replace.** Show why the rule no longer applies, what supersedes it or who withdrew it. Explain the transition for existing work. For example, retiring a legacy export requires telling callers where to migrate, such as `/api/v2/export`. Automation may replace a reminder while the underlying obligation remains in force.

Clearer wording must not change the decision or its limits. Replay the motivating case and a previously valid case that should still work. Identify dependent code or checks that need attention. A standards edit alone does not authorize changing them.
