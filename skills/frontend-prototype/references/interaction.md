# Interaction Sketches

Use to demonstrate the smallest interactive sequence needed to judge a flow or control design.

## Keep the decisive interaction real

- Wire only the sequence under judgment (e.g., opening/closing a drawer against surrounding content, or navigating key steps of a multi-step form). Prefer native buttons, links, and labeled inputs over custom control machinery.
- Keep sample data in memory by default; use `localStorage` only when reload/return recovery is the behavior being judged. Add a simple reset control when comparisons need repeated tries.

## Show only states that change the decision

- Treat loading, empty, error, disabled, and partial-progress views as optional—include a state only when it alters the judged interaction (a preset or demo toggle is enough to display an error without implementing real failure paths).
- *Example:* judging inline validation needs an editable input + representative error; judging drawer spacing over a list needs no form validation at all.
- Keep focus choreography, gestures, or motion timing minimal unless they directly affect the question. Label simulated effects clearly so the user knows what is real vs mocked.
