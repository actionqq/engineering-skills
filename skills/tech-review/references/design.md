# Review a design

## Match the question to the maturity of the design

For an early proposal, test the premise and the allocation of responsibilities against the user's outcome. Show a scenario where the proposed boundary changes who can guarantee a required invariant. A small experiment can distinguish two factual claims. Leave choices about product intent with the user.

For an implementation-ready design, walk a representative example from input to observable outcome. If a failure, retry or mixed-version deployment is credible in this system, check how the design handles it. Point to the actual constraint that makes the question relevant.

## Builder check

For a design intended for implementation, imagine having to plan the work without access to the author. Apply the following filter only to missing decisions, independently of correctness findings.

Report only the questions you'd still need answered before you could plan
this well: places where you'd have to guess and a wrong guess would
matter. For each, give the question and why the answer changes the plan.
Rank them by importance.

Skip anything the document explicitly leaves to the builder, and anything
you could reasonably decide yourself. Skip nitpicks about wording.

Check the project and conversation for an existing answer first. A fully specified design can still contradict itself or violate the goal.

For example, two teams implementing "cancel before shipping" could choose label creation and carrier pickup respectively. A labeled parcel still on the dock exposes the incompatible outcomes. Settle which event is binding. If the contract already specifies pickup, the choice of an internal helper or lookup table can stay with the implementer.

## Check what a revision keeps and what it can lose

Check for omissions and excess detail. In read-only reviews, propose edits only.

In a [scoped re-review](re-review.md), assess every finding in scope even if the text is unchanged or the proposed remedy was rejected. For claimed fixes, check the original failure case and any effects on dependent decisions. "Attempted" is not addressed: the specific defect must no longer exist.

Every section must justify its existence — cut anything that delays understanding. True redundancy is failure — but comprehension sets the floor: optimize for the minimum words that maintain understanding. Front-load value: critical information comes first; nice-to-know comes last (or goes).

A claim is **load-bearing** if any consumer (downstream skill, implementing agent, verification pass) would change a decision without it.

Compare the current text with the accepted changes, earlier design and cited evidence where available. Watch for a missing reason, a changed unit, a dropped condition or an assumption quietly promoted to a guarantee. Identify the exact decision an implementer or reviewer might now get wrong. Keep deliberate changes distinct from accidental loss.

- **CUT** obsolete commentary. **MERGE** competing restatements of one rule after resolving any conflict.
- **MOVE** misplaced detail to the section that owns it. **CONDENSE** repeated arguments to the deciding evidence.
- **QUESTION** an unsupported assertion. **PRESERVE** a necessary qualification, rationale or example even if it resembles repetition.

For example, trim a repeated cancellation rule but keep the table row showing that a labeled parcel still on the dock can be cancelled. It distinguishes two interpretations.

Treat editorial preferences as optional. Report a substantive problem when inconsistency or loss of meaning would change the implementation or acceptance decision. Document length alone is no reason to reopen a settled design.

## Overall verdict

For architecture reviews, replay an actual change across the affected modules. Compare how many places own the same rule, what callers must know and where a mistake would surface. If a new layer simplifies callers, check what state or coordination it adds elsewhere. Identify any specific burden that outweighs the gain.

Reconsider an accepted tradeoff when evidence undermines its rationale. Name what changed. Check that the proposed responsibilities, examples and acceptance conditions agree, including the cumulative effect of any revisions. If the remaining choices are local and reversible and the intended result can be built and checked, report readiness to implement. Keep possible enhancements separate.
