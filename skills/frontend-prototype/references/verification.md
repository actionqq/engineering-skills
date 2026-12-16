# Prototype Walkthrough

Use to confirm the demo is usable for the decision and hand it over cleanly—never create automated tests, fixtures, coverage reports, or CI.

## Inspect the real demo

- Open the prototype and walk through the target flow from its starting state (browser tools may assist without turning into a test suite). Fix broken controls, missing content, or layout defects that block judgment.
- For competing options, test with the same task and sample content; inspect extra states or viewports only when in scope. Avoid turning walkthroughs into full product audits or cosmetic polish loops.

## Test findability without giving away the answer

- When judging whether a user can *discover* or *understand* an action, give a goal from a realistic starting point ("Continue the draft you left unfinished yesterday") rather than naming the control ("Click Drafts"). Keep launch instructions separate from the task.
- Record where the reviewer looked, whether they succeeded, and any hint needed. Account for learning effects across consecutive variants (guided demos remain fine for pure visual preference).

## Hand over honestly

- If the environment cannot render the prototype, give exact launch instructions and state plainly that it was not visually inspected—never claim an unobserved interaction works.
- State clearly: simulated saving ≠ persistence, author walkthrough ≠ user validation. Stop once blockers are cleared and the user can make the call.
