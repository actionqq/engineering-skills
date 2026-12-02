# Frontend Review

Use only when the review target includes user-facing frontend behavior or UI.

## Establish precedence and scope

- Judge in priority order: explicit product requirements → accepted design/prototype decisions → project design system and conventions → general UI standards. Never override an intentional local design with generic taste.
- Match checks to scope (visual tweak → rendered hierarchy/consistency; interactive feature → flows & states; shared component/data boundary → wider consumer checks).

## Inspect flows, states, accessibility, and boundaries

- **Hierarchy & clarity:** check whether the main task and control states read immediately; flag accidental density, redundant containers, inconsistent spacing, or decoration obscuring the task.
- **Interactive flows & edge states:** trace real user flows beyond static screenshots—check reachable loading, empty, error, validation, disabled, progress, long-content, and destructive-action states.
- **Accessibility & responsiveness:** verify semantic controls, labels, error recovery, practical touch targets, meaningful responsive widths, keyboard access, visible focus, modal containment/dismissal/return, contrast, non-color status cues, and `prefers-reduced-motion`.
- **Concurrency & bundle boundaries:** trace overlapping clicks (watch shared pending flags dropping independent commands, out-of-order responses overwriting newer views, rejected optimistic updates) and inspect client/server imports for privileged code leaking into browser bundles.
- **Design system fit:** flag divergence from project components/tokens only when it causes inconsistency, duplication, accessibility regression, or maintenance cost.

## Keep web-quality evidence and taste grounded

- Separate evidence types—never collapse them into one aggregate score:
  - **Field / RUM:** real-user metrics within their measured cohort/window.
  - **Lab / browser run:** controlled trace or live inspection showing observed behavior and causes.
  - **Static source review:** plausible risks/paths; does not prove rendered failure alone.
- When a page is runnable, grab a quick live baseline before broad code scanning. A Lighthouse score alone never proves usability, accessibility, perf, or SEO.
- **Keep anti-slop feedback evidence-based:** AI-template tells (gratuitous gradients, card nesting, excessive rounding, oversized decorative headings, gratuitous motion) are leads—report them as findings only when they violate product register, design language, hierarchy, usability, or explicit requirements.
- Use a browser/UI runner when available; clearly separate observed UI defects, static-code concerns, and unverified flows/viewports. After an authorized UI fix, rerun affected automated checks and manual flows while keeping unavailable checks `Not verified`.
