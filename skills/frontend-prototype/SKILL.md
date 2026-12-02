---
name: frontend-prototype
description: Use when building a quick, low-cost interactive UI mockup or comparing layout, user-flow, interaction, or visual-direction options before production implementation.
---

# Frontend Prototype

Answer a concrete UI or interaction question with the least code needed. Deliver a runnable demo and crisp observations—not production architecture.

## Load only what affects the question

| Condition | Read |
|---|---|
| Layout, content hierarchy, or visual direction | [Layout and visual sketches](references/design-foundation.md) |
| User flow, controls, or specific UI states | [Interaction sketches](references/interaction.md) |
| Structured walkthrough, findability check, or formal handover | [Prototype walkthrough](references/verification.md) |

## Core rules

- **Pin the decision first.** State what the user must judge, what must be real vs simulated/omitted, and preserve settled business rules. Build one direction by default; create alternatives only when comparing them is the question, keeping task and sample data identical across options.
- **Pick the cheapest runnable form.** For standalone demos, use plain HTML, CSS, and minimal JS in 1–3 simple files—never scaffold a full app just to show a mockup. Reuse an existing product's stack/components only when cheaper or when surrounding chrome affects judgment, isolated behind a demo route/switch without altering production behavior.
- **Keep state local and simulated.** Use local sample data and in-memory state (use `localStorage` only when judging reload/return recovery). Simulate backend calls clearly; never add backends, databases, auth, global stores, or future-proof abstractions.
- **Build only what changes the verdict.** Make the target interaction work with real controls; use static placeholders elsewhere. Skip full state matrices, extra breakpoints, and production polish unless omitting them flips the decision.
- **Walk through manually—zero test machinery.** Open the prototype, exercise the target flow, and fix blockers that prevent judging it; if no renderer/browser is available, provide exact launch instructions and mark visual/interactive inspection unverified (never claim an unobserved flow works). Do not write automated tests, test frameworks, coverage targets, CI, or perf suites.
- **Stop as soon as the question is judgeable.** Resolve ordinary reversible demo details autonomously and log rulings; pause only for external side effects or unresolved product rules that change the judged behavior. Do not edit existing design/decision docs unless explicitly in scope.

## Output

- **Status:** `DONE`, `DONE_WITH_CONCERNS`, `BLOCKED`, or `NEEDS_CONTEXT`
- **Artifact & how to run:** exact file/URL to open, plus 2–3 things to try (for findability tests, separate launch instructions from a realistic user goal without naming the target control)
- **Observed vs simulated:** what was visually/interactively checked, what is simulated or omitted, and what needs user feedback
- **Rulings:** reversible choices made in the demo
